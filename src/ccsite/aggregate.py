"""Standalone site opportunities and county roll-ups that keep hotspots visible.

County averages hide the one good site in a large, mixed county. Roll-ups
here report the best site, the number of viable sites, the share of surplus
within reach of a viable site, and the 90th percentile, alongside the mean,
and flag counties where the mean and the best site disagree.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from .config import DAYS_PER_MONTH, CountryConfig, StakeholderProfile
from .capacity import fill_by_priority
from .demand import DemandModel
from .economics import UnitEconomics
from .finance import site_financials


def standalone_opportunity(cfg: CountryConfig, profile: StakeholderProfile, sites: pd.DataFrame,
                           dm: DemandModel, ue: UnitEconomics, allowed: np.ndarray) -> pd.DataFrame:
    """Evaluate every candidate as if it were the only new hub, with its best technology."""
    nJ = len(sites)
    share = dm.attraction * dm.anchor_multiplier[None, :, None]
    share = share / (share + cfg.spatial.outside_option_utility)          # [i, j, t]
    flows = np.einsum("ijt,ict->jct", share, dm.residual)                 # [j, c, t]
    techs = list(cfg.technologies.values())
    best = None
    for k, t in enumerate(techs):
        f = fill_by_priority(flows, ue.hold, ue.margin_per_t[:, k, :], ue.eff_capacity_t[:, k, :])
        occ = (f * ue.hold[None, :, None]).sum(axis=1) / DAYS_PER_MONTH
        annual = f.sum(axis=2)
        rev = annual @ ue.revenue_per_t
        var = (annual * ue.var_cost_per_t[:, k, :]).sum(axis=1)
        occ_td = annual @ ue.hold
        fin = site_financials(np.full(nJ, ue.capex_local_net[k]), np.full(nJ, ue.fixed_opex[k]), rev, var, occ_td,
                              np.full(nJ, t.capacity_t), np.full(nJ, t.lifetime_years), profile,
                              cfg.finance.ramp_up, cfg.finance.tax_rate, compute_irr=False)
        util = occ.mean(axis=1) / t.capacity_t
        npv = np.where(ue.feasible[:, k], fin.npv, -np.inf)
        cand = pd.DataFrame({"tech_k": k, "technology": t.name, "standalone_npv_local": npv,
                             "utilisation": util, "breakeven_utilisation": fin.breakeven_utilisation,
                             "throughput_t_year": annual.sum(axis=1),
                             "food_loss_avoided_t": annual @ ue.avoided_loss})
        if best is None:
            best = cand
        else:
            better = cand["standalone_npv_local"] > best["standalone_npv_local"]
            best = best.where(~better, cand)
    out = sites[["site_id", "name", "county", "lon", "lat", "anchor_offtaker"]].copy().reset_index(drop=True)
    out = pd.concat([out, best.reset_index(drop=True)], axis=1)
    out["allowed"] = allowed
    out["viable"] = allowed & (out["standalone_npv_local"] > 0) & (out["utilisation"] > out["breakeven_utilisation"])
    out.loc[~np.isfinite(out["standalone_npv_local"]), "standalone_npv_local"] = np.nan
    return out


def county_rollup(cfg: CountryConfig, opp: pd.DataFrame, dm: DemandModel, sites: pd.DataFrame,
                  supply_points: pd.DataFrame, portfolio: pd.DataFrame | None = None) -> pd.DataFrame:
    viable_idx = np.flatnonzero(opp["viable"].to_numpy())
    reach = dm.in_catchment.any(axis=2)                       # [i, j]
    covered = reach[:, viable_idx].any(axis=1) if viable_idx.size else np.zeros(reach.shape[0], bool)
    resid_i = dm.residual.sum(axis=(1, 2))
    sp = supply_points.assign(residual_t=resid_i, covered=covered)
    rows = []
    for county, g in opp.groupby("county"):
        npv = g["standalone_npv_local"]
        spc = sp[sp.county == county]
        tot = spc.residual_t.sum()
        best = g.loc[npv.idxmax()] if npv.notna().any() else None
        rows.append({
            "county": county,
            "candidates": len(g),
            "passed_screening": int(g["allowed"].sum()),
            "viable_sites": int(g["viable"].sum()),
            "best_site": best["site_id"] if best is not None else "",
            "best_site_npv_local": float(npv.max()) if npv.notna().any() else np.nan,
            "mean_site_npv_local": float(npv.mean()) if npv.notna().any() else np.nan,
            "p90_site_npv_local": float(np.nanpercentile(npv, 90)) if npv.notna().any() else np.nan,
            "residual_surplus_t_year": tot,
            "share_surplus_within_reach_of_viable_site": float(spc.loc[spc.covered, "residual_t"].sum() / tot)
            if tot > 0 else 0.0,
        })
    df = pd.DataFrame(rows)
    df["hidden_hotspot"] = (df["mean_site_npv_local"] < 0) & (df["best_site_npv_local"] > 0)
    if portfolio is not None and len(portfolio):
        agg = portfolio.groupby("county").agg(portfolio_sites=("site_id", "count"),
                                              portfolio_npv_local=("npv_local", "sum"))
        df = df.merge(agg, on="county", how="left").fillna({"portfolio_sites": 0, "portfolio_npv_local": 0.0})
    return df.sort_values("best_site_npv_local", ascending=False).reset_index(drop=True)


def ranking_stability(rollup: pd.DataFrame) -> dict:
    """How differently counties rank by mean site value versus best site value (a MAUP symptom)."""
    d = rollup.dropna(subset=["mean_site_npv_local", "best_site_npv_local"])
    if len(d) < 3:
        return {"kendall_tau": np.nan, "counties_moving_5_plus": []}
    r_mean = d["mean_site_npv_local"].rank(ascending=False)
    r_best = d["best_site_npv_local"].rank(ascending=False)
    tau = stats.kendalltau(r_mean, r_best).statistic
    moved = d.loc[(r_mean - r_best).abs() >= 5, "county"].tolist()
    return {"kendall_tau": float(tau), "counties_moving_5_plus": moved}
