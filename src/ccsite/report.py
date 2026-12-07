"""Stakeholder-specific Markdown report."""
from __future__ import annotations

import math
from typing import Iterable, Sequence

import numpy as np
import pandas as pd


def _fmt(v, kind: str = "") -> str:
    if v is None or (isinstance(v, float) and (math.isnan(v))):
        return "n/a"
    if isinstance(v, (float, np.floating)) and math.isinf(v):
        return "never" if kind == "years" else "inf"
    if kind == "pct":
        return f"{v:.0%}"
    if kind == "money":
        return f"{v / 1e6:,.1f}M"
    if kind == "num":
        return f"{v:,.0f}"
    if kind == "years":
        return f"{v:.0f}"
    if kind == "ratio":
        return f"{v:.2f}"
    return str(v)


def table(df: pd.DataFrame, cols: Sequence[tuple]) -> str:
    """cols: (column, header, kind)."""
    if df is None or len(df) == 0:
        return "_none_\n"
    head = "| " + " | ".join(h for _, h, _ in cols) + " |"
    sep = "|" + "|".join("---" for _ in cols) + "|"
    rows = ["| " + " | ".join(_fmt(r[c], k) for c, _, k in cols) + " |" for _, r in df.iterrows()]
    return "\n".join([head, sep, *rows]) + "\n"


def stakeholder_report(res) -> str:
    cfg, out, man = res.cfg, res.outputs, res.manifest
    prof = cfg.profiles[man["profile"]]
    cur = cfg.finance.currency
    L = []
    L.append(f"# Cold chain hub siting report: {cfg.country}\n")
    if cfg.demo:
        L.append("> **DEMO DATA.** Every figure below comes from synthetic inputs generated to exercise the "
                 "model. It says nothing about real sites. Replace the inputs listed in docs/data_requests.md "
                 "before using any result.\n")
    else:
        L.append("> **Evidence status.** Inputs combine sourced statistics with labelled priors where no Kenyan "
                 "figure exists (see the config comments and the data confidence table at the end). Treat "
                 "rankings and probabilities as screening results to be checked on the ground, and point "
                 "values (NPV, IRR) as optimistic until operator data replace the priors.\n")
    L.append(f"Profile: **{prof.name}** (objective: {prof.objective}, discount rate {prof.discount_rate:.0%}, "
             f"horizon {prof.horizon_years} years, grant share {prof.grant_share_of_capex:.0%}). "
             f"Money in {cur} millions. Run {man['run_utc']}, tool version {man['version']}, "
             f"config hash {man['config_sha256_16']}.\n")

    port = out.get("portfolio", pd.DataFrame())
    mc = out.get("mc_sites")
    L.append("## Recommended portfolio\n")
    if len(port) == 0:
        L.append("No site passes the viability test under this profile. That is a result, not a failure: "
                 "under these terms no candidate is expected to pay its way. Check the concessional profile "
                 "or the break-even utilisation table.\n")
    else:
        p = port.copy()
        if mc is not None:
            p = p.merge(mc[["site_id", "p_npv_positive", "p_utilisation_above_breakeven", "npv_p10", "npv_p90"]],
                        on="site_id", how="left")
        L.append(f"{len(p)} sites, net capex {_fmt(p.capex_net_local.sum(), 'money')}, "
                 f"base-case NPV {_fmt(p.npv_local.sum(), 'money')}, "
                 f"food loss avoided {p.food_loss_avoided_t.sum():,.0f} t/year.\n")
        cols = [("site_id", "Site", ""), ("county", "County", ""), ("technology", "Technology", ""),
                ("utilisation", "Utilisation", "pct"), ("breakeven_utilisation", "Break-even", "pct"),
                ("npv_local", "NPV", "money"), ("irr", "IRR", "pct"), ("payback_years", "Payback (y)", "years")]
        if mc is not None:
            cols += [("p_npv_positive", "P(NPV>0)", "pct"), ("p_utilisation_above_breakeven", "P(U>U*)", "pct")]
        cols += [("optimism_gap_share", "Optimism gap", "pct"), ("confidence", "Confidence", "ratio")]
        L.append(table(p, cols))
        L.append("\nUtilisation is computed by letting users choose among hubs by distance (Huff model), not by "
                 "the optimiser's flows. The optimism gap is how much throughput the optimiser assumed beyond "
                 "that. P(U>U*) is the probability that utilisation clears break-even, the single most "
                 "decision-relevant number.\n")

    if res.warnings:
        L.append("## Warnings\n")
        L.extend(f"- {w}" for w in res.warnings)
        L.append("")

    name = prof.name.lower()
    if len(port):
        if any(k in name for k in ("investor", "lender")):
            L.append("## For investors and lenders\n")
            mcp = out.get("mc_portfolio")
            if mcp is not None and len(mcp):
                q = mcp["npv_local"].quantile([0.1, 0.5, 0.9])
                irr = mcp["irr"].dropna()
                L.append(f"Portfolio NPV P10 / P50 / P90: {_fmt(q[0.1], 'money')} / {_fmt(q[0.5], 'money')} / "
                         f"{_fmt(q[0.9], 'money')}; P(NPV>0) {(mcp.npv_local > 0).mean():.0%}. "
                         + (f"Portfolio IRR P10 / P50 / P90: {irr.quantile(0.1):.0%} / {irr.quantile(0.5):.0%} / "
                            f"{irr.quantile(0.9):.0%}.\n" if len(irr) else "\n"))
            if prof.debt_share > 0:
                L.append(table(port, [("site_id", "Site", ""), ("technology", "Technology", ""),
                                      ("min_dscr", "Min DSCR", "ratio"),
                                      ("lcoc_per_t_day", f"LCOC ({cur}/t-day)", "num")]))
                low = port[port.min_dscr < 1.2]
                if len(low):
                    L.append("\nMinimum DSCR below 1.2, a common lender covenant, at: "
                             + ", ".join(low.site_id) + ". These need longer tenor, grace periods or more equity.\n")
        if any(k in name for k in ("startup", "operator")):
            L.append("## For start-ups and operators\n")
            mu = out.get("monthly_utilisation")
            L.append(table(port, [("site_id", "Site", ""), ("technology", "Technology", ""),
                                  ("throughput_t_year", "Throughput t/yr", "num"),
                                  ("min_month_utilisation", "Weakest month", "pct"),
                                  ("demand_turned_away_t", "Demand turned away t", "num"),
                                  ("lcoc_per_t_day", f"LCOC ({cur}/t-day)", "num"),
                                  ("anchor_offtaker", "Anchor buyer", "")]))
            L.append("\nA weak month below 20 percent means the business needs a second commodity with a "
                     "different harvest calendar, or a relocatable unit. Demand turned away means the site "
                     "could take a larger room.\n")
        if any(k in name for k in ("government", "county", "dfi", "donor")):
            L.append("## For government, DFIs and donors\n")
            cols = [("site_id", "Site", ""), ("county", "County", ""), ("technology", "Technology", ""),
                    ("food_loss_avoided_t", "Loss avoided t/yr", "num"),
                    ("user_equivalents", "Users", "num"), ("women_user_equivalents", "Women users", "num"),
                    ("energy_emissions_tco2e", "Energy tCO2e/yr", "ratio"),
                    ("refrigerant_emissions_tco2e", "Refrigerant tCO2e/yr", "ratio")]
            if "concession_needed_share_of_capex" in port:
                cols += [("npv_at_commercial_terms", "NPV at commercial terms", "money"),
                         ("concession_needed_share_of_capex", "Concession needed", "pct")]
            L.append(table(port, cols))
            L.append("\nImpact accounts are reported separately and never added together. A site whose NPV at "
                     "commercial terms is already positive does not need concessional money: funding it with "
                     "grants is not additional.\n")
            no_anchor = port[port.anchor_offtaker == 0]
            if len(no_anchor):
                L.append("**Do not build without first securing a buyer or operator:** "
                         + ", ".join(no_anchor.site_id) + ".\n")

    roll = out.get("county_rollup")
    if roll is not None and len(roll):
        L.append(f"## {cfg.admin_level_name.title()} view (top 15 by best site)\n")
        L.append(table(roll.head(15), [("county", cfg.admin_level_name.title(), ""),
                                       ("viable_sites", "Viable sites", "num"),
                                       ("best_site", "Best site", ""),
                                       ("best_site_npv_local", "Best site NPV", "money"),
                                       ("mean_site_npv_local", "Mean site NPV", "money"),
                                       ("share_surplus_within_reach_of_viable_site", "Surplus in reach", "pct"),
                                       ("hidden_hotspot", "Hidden hotspot", "")]))
        L.append("\nA hidden hotspot has a negative average but at least one viable site. Ranking by averages "
                 "would have missed it.\n")

    sob = out.get("sobol")
    if sob is not None and len(sob):
        L.append("## What drives the uncertainty (Sobol total-order indices)\n")
        L.append(table(sob, [("parameter", "Input", ""), ("ST", "Total effect", "ratio"), ("S1", "First order", "ratio")]))
    sel = out.get("selection_frequency")
    if sel is not None and len(sel):
        L.append("## Robustness: how often each site is chosen across scenarios\n")
        L.append(table(sel[sel.selection_frequency > 0].head(15),
                       [("site_id", "Site", ""), ("county", "County", ""), ("selection_frequency", "Chosen in", "pct")]))
    par = out.get("pareto")
    if par is not None and len(par) > 1:
        L.append("## Trade-off between return and impact\n")
        par = par.sort_values("food_loss_avoided_t")
        L.append(table(par, [("impact_weight_local_per_t", f"Weight on impact ({cur}/t)", "num"),
                             ("annual_profit_local", "Annual profit", "money"),
                             ("food_loss_avoided_t", "Loss avoided t/yr", "num"), ("sites", "Units", "num")]))
        d = par[["annual_profit_local", "food_loss_avoided_t"]].diff().iloc[1:]
        with np.errstate(divide="ignore", invalid="ignore"):
            price = (-d.annual_profit_local / d.food_loss_avoided_t).replace([np.inf, -np.inf], np.nan).dropna()
        if len(price):
            L.append(f"\nPrice of impact along the frontier: {cur} {price.min():,.0f} to {price.max():,.0f} of "
                     "annual profit given up per extra tonne of loss avoided.\n")
    hs = out.get("health_county_summary")
    if hs is not None and len(hs):
        L.append("## Vaccine cold chain gaps (top 10 by births at gap facilities)\n")
        L.append(table(hs.head(10), [("county", "County", ""), ("facilities_needing_cce", "Facilities needing CCE", "num"),
                                     ("births_at_gap_facilities", "Births affected", "num"),
                                     ("sdd_needed", "SDD", "num"), ("ilr_needed", "ILR", "num"),
                                     ("equipment_cost_usd", "Cost USD", "num")]))
        cov = man.get("health_births_within_service_reach")
        if cov is not None and not (isinstance(cov, float) and math.isnan(cov)):
            L.append(f"\nWith the selected technician service centres, {cov:.0%} of births are at facilities "
                     "within maintenance reach. Equipment outside reach is the documented failure mode.\n")
    dc = out.get("data_confidence")
    if dc is not None and len(dc):
        L.append("## Data used and confidence\n")
        L.append(table(dc, [("layer", "Layer", ""), ("source", "Source", ""), ("vintage_year", "Vintage", ""),
                            ("synthetic", "Synthetic", ""), ("score", "Score", "ratio")]))
    L.append("\n---\nThis report is decision support. It ranks options and states their uncertainty; it does not "
             "replace site visits, offtake agreements or due diligence. Methods: docs/methods.md. "
             "Limitations: docs/model_card.md.\n")
    return "\n".join(L)
