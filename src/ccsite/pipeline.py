"""End-to-end run: screen, estimate demand, optimise, evaluate, stress-test, report."""
from __future__ import annotations

import hashlib
import json
import platform
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

import numpy as np
import pandas as pd

from . import __version__
from .aggregate import county_rollup, ranking_stability, standalone_opportunity
from .config import CountryConfig, load_config
from .confidence import band, layer_scores, site_confidence
from .data import Inputs, load_inputs
from .demand import build_demand
from .economics import build_unit_economics
from .evaluate import evaluate_portfolio
from .health import run_health
from .mcda import correlation_audit, smaa, weight_shift_to_rank_first
from .optimize import pareto_frontier, solve_siting
from .screen import screen_sites
from .uncertainty import monte_carlo, selection_frequency, sobol_analysis


@dataclass
class RunOptions:
    profile: str
    mc_draws: Optional[int] = None
    sobol_base: int = 0
    reopt_scenarios: int = 0
    pareto_points: int = 0
    time_limit: float = 300.0
    commercial_profile: str = "investor"
    behavioural_repair: bool = True


@dataclass
class RunResult:
    cfg: CountryConfig
    inputs: Inputs
    outputs: Dict[str, pd.DataFrame] = field(default_factory=dict)
    warnings: List[str] = field(default_factory=list)
    manifest: Dict[str, object] = field(default_factory=dict)


def _hash_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def run(config_path: str | Path, opts: RunOptions, log=print) -> RunResult:
    t0 = time.time()
    config_path = Path(config_path)
    cfg = load_config(config_path)
    base = config_path.parent
    inputs = load_inputs(cfg, base)
    if opts.profile not in cfg.profiles:
        raise KeyError(f"profile '{opts.profile}' not in config; choose from {list(cfg.profiles)}")
    profile = cfg.profiles[opts.profile]
    res = RunResult(cfg, inputs)
    W = res.warnings
    if cfg.demo:
        W.append("DEMO DATA: every number in this run comes from synthetic inputs. Do not use it for decisions.")

    log("Layer 2: estimating cooling demand")
    dm = build_demand(cfg, inputs)
    ue = build_unit_economics(cfg, inputs.sites, profile)
    for c, flag in zip(cfg.commodities, ue.tariff_exceeds_wtp):
        if flag:
            W.append(f"Tariff for {c} exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.")

    log("Layer 1: screening candidate sites")
    scr = screen_sites(inputs.sites, cfg, profile, dm.catchment_residual_t_year())
    allowed = scr["passed"].to_numpy()
    res.outputs["screening"] = scr

    log("Standalone opportunity map and county roll-up")
    opp = standalone_opportunity(cfg, profile, inputs.sites, dm, ue, allowed)
    opp["confidence"] = site_confidence(cfg, inputs.sites).to_numpy()
    opp["confidence_band"] = [band(s) for s in opp["confidence"]]
    res.outputs["opportunities"] = opp

    log(f"Layer 3: optimising portfolio (objective: {profile.objective})")
    objective = "return" if profile.objective in ("return", "balanced") else "impact"
    sol = solve_siting(cfg, profile, inputs.sites, dm, ue, allowed, objective, time_limit=opts.time_limit)
    if sol.status == "Infeasible" and profile.min_sites_per_county_group:
        groups = ", ".join(f"{g} (at least {n})" for g, n in profile.min_sites_per_county_group.items())
        W.append(f"The coverage requirement {groups} cannot be met with sites that pay their way under this "
                 "profile. Solved again without it. Meeting it needs more subsidy, a different technology, or "
                 "an anchor buyer in those counties.")
        profile = profile.model_copy(update={"min_sites_per_county_group": {}})
        sol = solve_siting(cfg, profile, inputs.sites, dm, ue, allowed, objective, time_limit=opts.time_limit)
    if sol.open_idx.size == 0:
        W.append(f"Optimiser opened no sites (status: {sol.status}). No candidate pays its way under this profile.")
    log("Layer 4: behavioural evaluation of the chosen portfolio")
    open_idx, tech_idx, opt_thr = sol.open_idx.copy(), sol.tech_idx.copy(), sol.optimiser_throughput_t.copy()
    ev = evaluate_portfolio(cfg, profile, inputs.sites, dm, ue, open_idx, tech_idx)
    first = ev.sites.copy()
    if len(first):
        first["optimiser_throughput_t_year"] = opt_thr
        res.outputs["optimiser_selection"] = first
    # Behavioural repair: drop the unit furthest below break-even, re-evaluate (its neighbours gain users), repeat.
    dropped = []
    while len(open_idx) and opts.behavioural_repair:
        gap = (ev.sites["utilisation"] - ev.sites["breakeven_utilisation"]).to_numpy()
        if not (gap < 0).any():
            break
        w = int(np.argmin(gap))
        dropped.append(f"{ev.sites.site_id.iloc[w]} ({ev.sites.technology.iloc[w]})")
        keep = np.arange(len(open_idx)) != w
        open_idx, tech_idx, opt_thr = open_idx[keep], tech_idx[keep], opt_thr[keep]
        ev = evaluate_portfolio(cfg, profile, inputs.sites, dm, ue, open_idx, tech_idx)
    if dropped:
        W.append(f"{len(dropped)} of {len(sol.open_idx)} units chosen by the optimiser were dropped because they fall "
                 "below break-even utilisation once users choose hubs by distance: " + ", ".join(dropped)
                 + ". The original selection is in optimiser_selection.csv.")
    port = ev.sites
    if len(port):
        port["optimiser_throughput_t_year"] = opt_thr
        port["optimism_gap_share"] = 1 - port["throughput_t_year"] / np.maximum(port["optimiser_throughput_t_year"], 1e-9)
        port["confidence"] = opp.set_index("site_id").loc[port.site_id, "confidence"].to_numpy()
        # concessionality: grant share of capex needed for zero NPV at commercial terms
        if opts.commercial_profile in cfg.profiles and opts.commercial_profile != opts.profile:
            cprof = cfg.profiles[opts.commercial_profile]
            cue = build_unit_economics(cfg, inputs.sites, cprof)
            cev = evaluate_portfolio(cfg, cprof, inputs.sites, dm, cue, open_idx, tech_idx,
                                     compute_irr=False, with_impact=False)
            port["npv_at_commercial_terms"] = cev.sites["npv_local"].to_numpy()
            capex_gross = cue.capex_local_net[tech_idx]
            port["concession_needed_share_of_capex"] = np.clip(-cev.sites["npv_local"].to_numpy() / capex_gross, 0, None)
        weak = port[port["utilisation"] < port["breakeven_utilisation"]]
        if len(weak):
            W.append(f"{len(weak)} of {len(port)} selected units fall below break-even utilisation once users choose "
                     "hubs by distance rather than as the optimiser assumed: "
                     + ", ".join(f"{r.site_id} ({r.technology})" for _, r in weak.iterrows())
                     + ". Treat these as conditional on securing committed volumes.")
        mu = pd.DataFrame(ev.monthly_utilisation, columns=[f"m{m:02d}" for m in range(1, 13)])
        mu.insert(0, "site_id", port["site_id"].to_numpy())
        res.outputs["monthly_utilisation"] = mu
    res.outputs["portfolio"] = port
    res.outputs["county_rollup"] = county_rollup(cfg, opp, dm, inputs.sites, inputs.supply_points, port)
    stab = ranking_stability(res.outputs["county_rollup"])
    if stab["counties_moving_5_plus"]:
        W.append("County ranking changes by 5+ places between mean-site and best-site views for: "
                 + ", ".join(stab["counties_moving_5_plus"]) + ". Do not rank counties by averages.")

    if len(port) and (opts.mc_draws or 0) > 0:
        log(f"Layer 5: Monte Carlo with {opts.mc_draws} draws")
        mc = monte_carlo(cfg, profile, inputs, open_idx, tech_idx, n=opts.mc_draws)
        res.outputs["mc_sites"] = mc.site_summary
        res.outputs["mc_portfolio"] = mc.portfolio
        fragile = mc.site_summary[mc.site_summary.p_npv_positive < 0.5]
        if len(fragile):
            W.append("NPV is positive in fewer than half of scenarios for: "
                     + ", ".join(f"{r.site_id} {r.technology} ({r.p_npv_positive:.0%})" for _, r in fragile.iterrows()) + ".")
    if len(port) and opts.sobol_base > 0:
        log("Layer 5: Sobol sensitivity")
        res.outputs["sobol"] = sobol_analysis(cfg, profile, inputs, open_idx, tech_idx, n_base=opts.sobol_base)
    if opts.reopt_scenarios > 0:
        log(f"Layer 5: re-optimising under {opts.reopt_scenarios} scenarios")
        res.outputs["selection_frequency"] = selection_frequency(cfg, profile, inputs, allowed, objective,
                                                                 n=opts.reopt_scenarios,
                                                                 time_limit=min(opts.time_limit, 60))
    if opts.pareto_points > 1:
        log("Pareto frontier: profit versus food loss avoided")
        front = pareto_frontier(cfg, profile, inputs.sites, dm, ue, allowed, n_points=opts.pareto_points,
                                time_limit=min(opts.time_limit, 60))
        res.outputs["pareto"] = pd.DataFrame([{
            "impact_weight_local_per_t": f.impact_weight, "annual_profit_local": f.annual_profit, "food_loss_avoided_t": f.impact_t, "sites": len(f.open_idx),
            "site_ids": ";".join(inputs.sites.site_id.to_numpy()[f.open_idx]), "status": f.status} for f in front])

    if inputs.soft_criteria is not None and cfg.soft_criteria_weights:
        sc = inputs.soft_criteria[inputs.soft_criteria.site_id.isin(inputs.sites.site_id[allowed])]
        if len(sc) > 1:
            res.outputs["smaa"] = smaa(sc, cfg.soft_criteria_weights)
            ca = correlation_audit(sc, list(cfg.soft_criteria_weights))
            if len(ca):
                res.outputs["criteria_correlation"] = ca
                W.append("Some soft criteria are highly correlated and may be double counted; see criteria_correlation.")
            if len(port):
                diag = []
                for sid in port.site_id:
                    if sid in set(sc.site_id):
                        d = weight_shift_to_rank_first(sc, cfg.soft_criteria_weights, sid)
                        diag.append({"site_id": sid, "feasible": d["feasible"], "l1_weight_shift": d["l1_shift"]})
                res.outputs["weight_diagnostic"] = pd.DataFrame(diag)

    if inputs.facilities is not None:
        log("Vaccine cold chain module")
        hr = run_health(cfg, inputs.facilities, inputs.service_centres)
        res.outputs["health_facility_gaps"] = hr.facility_gaps
        res.outputs["health_county_summary"] = hr.county_summary
        res.outputs["health_service_centres"] = hr.service_centres
        res.manifest["health_births_within_service_reach"] = hr.coverage_share_births

    res.outputs["data_confidence"] = layer_scores(cfg)
    files = {k: _hash_file(cfg.resolve_path(k, base)) for k in cfg.data_paths if cfg.resolve_path(k, base).exists()}
    res.manifest.update({
        "tool": "ccsite", "version": __version__,
        "run_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "config": str(config_path), "config_sha256_16": _hash_file(config_path),
        "data_sha256_16": files, "profile": opts.profile, "objective": profile.objective,
        "demo_data": cfg.demo, "seed": cfg.uncertainty.seed, "mc_draws": opts.mc_draws or 0,
        "solver_status": sol.status, "solver_mip_gap": sol.mip_gap,
        "weights_registered_by": cfg.weights_registered_by, "weights_registered_on": cfg.weights_registered_on,
        "python": platform.python_version(), "runtime_seconds": round(time.time() - t0, 1),
        "county_rank_kendall_tau_mean_vs_best": stab["kendall_tau"],
    })
    return res


def write_outputs(res: RunResult, out_dir: str | Path) -> Path:
    from .report import stakeholder_report

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for name, df in res.outputs.items():
        if isinstance(df, pd.DataFrame):
            df.to_csv(out / f"{name}.csv", index=False)
    (out / "run_manifest.json").write_text(json.dumps({**res.manifest, "warnings": res.warnings}, indent=2,
                                                      default=str))
    (out / "report.md").write_text(stakeholder_report(res), encoding="utf-8")
    return out
