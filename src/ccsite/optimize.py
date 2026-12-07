"""Layer 3: capacitated, multi-period facility location with technology choice.

Decision variables
    y[j,k]     build technology k at candidate site j (binary)
    x[i,j,c,t] tonnes of commodity c moved from supply point i to site j in month t
    z[j,k,c,t] tonnes of commodity c handled by technology k at site j in month t

Constraints
    sum_k y[j,k] <= 1 per family                       one technology per site and family
    sum_j x[i,j,c,t] <= residual[i,c,t]                no tonne counted twice
    x[i,j,c,t] <= ceiling[i,j,t] * residual[i,c,t]     distance decay, outside option, offtaker
    sum_i x[i,j,c,t] = sum_k z[j,k,c,t]                flow balance
    sum_c z[j,k,c,t] * hold_c / days <= cap[j,k,t] * y[j,k]   monthly capacity (solar derated)
    ramp * sum margin * z >= (1 + buffer) * fixed * y  every built unit must pay its way
    optional: budget, maximum number of sites, minimum sites per county group, minimum impact

Objectives
    return   annualised operating margin minus annualised fixed cost
    impact   tonnes of food loss avoided per year (profit as a tie-breaker)
    Pareto   maximise return + w * impact for a grid of weights w (weighted sums)
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional

import numpy as np
import pandas as pd

from .config import DAYS_PER_MONTH, MONTHS, CountryConfig, StakeholderProfile
from .demand import DemandModel
from .economics import UnitEconomics
from .milp import SparseMILP

EPS_T = 0.05  # ignore flows below 50 kg per month


def tech_families(ue: UnitEconomics) -> List[int]:
    """Group technologies by the commodity set they store. Sets must be identical or disjoint."""
    sets = [tuple(np.flatnonzero(row)) for row in ue.compatible]
    uniq = []
    for s_ in sets:
        if s_ not in uniq:
            uniq.append(s_)
    for a in range(len(uniq)):
        for b in range(a + 1, len(uniq)):
            if set(uniq[a]) & set(uniq[b]):
                raise ValueError("technology commodity lists must be identical or disjoint "
                                 "to avoid counting the same tonnes twice at one site")
    return [uniq.index(s_) for s_ in sets]


@dataclass
class SitingSolution:
    status: str
    open_idx: np.ndarray
    tech_idx: np.ndarray
    objective: float
    annual_profit: float
    impact_t: float
    optimiser_throughput_t: np.ndarray  # per opened site, what the optimiser assumed
    mip_gap: float
    raw_x: Optional[np.ndarray] = None  # full solution vector, usable as a warm start
    impact_weight: float = 0.0


def solve_siting(cfg: CountryConfig, profile: StakeholderProfile, sites: pd.DataFrame, dm: DemandModel,
                 ue: UnitEconomics, allowed: np.ndarray, objective: str = "return",
                 min_impact_t: Optional[float] = None, time_limit: float = 300.0, mip_gap: float = 0.005,
                 verbose: bool = False, start: Optional[np.ndarray] = None,
                 impact_weight: float = 0.0) -> SitingSolution:
    nI, nJ, nC = dm.residual.shape[0], len(dm.site_ids), len(dm.commodities)
    nK = len(ue.tech_names)
    m = SparseMILP()

    # ---- y columns
    jk = np.argwhere(allowed[:, None] & ue.feasible)  # rows of (j, k)
    nY = len(jk)
    if nY == 0:
        return SitingSolution("No candidate sites", np.array([], int), np.array([], int), 0.0, 0.0, 0.0,
                              np.array([]), np.nan)
    y_fixed = ue.fixed_annual[jk[:, 1]]
    if objective == "return":
        y_cost = -y_fixed
    else:
        y_cost = -1e-9 * y_fixed
    y_col = m.add_cols(nY, y_cost, 0, 1, integer=True)
    y_index = {(int(j), int(k)): int(c) for (j, k), c in zip(jk, y_col)}

    # ---- x columns: allowed sites, in catchment, positive residual
    open_sites = np.unique(jk[:, 0])
    site_ok = np.zeros(nJ, bool)
    site_ok[open_sites] = True
    ceil = dm.capture_ceiling * site_ok[None, :, None]                  # [i, j, t]
    mask = (ceil[:, :, None, :] > 0) & (dm.residual[:, None, :, :] > EPS_T)  # [i, j, c, t]
    xi, xj, xc, xt = np.nonzero(mask)
    nX = xi.size
    x_ub = ceil[xi, xj, xt] * dm.residual[xi, xc, xt]
    x_col = m.add_cols(nX, 0.0, 0.0, x_ub)

    # ---- z columns for each (j,k) built, compatible c, t
    zj = np.repeat(jk[:, 0], nC * MONTHS)
    zk = np.repeat(jk[:, 1], nC * MONTHS)
    zc = np.tile(np.repeat(np.arange(nC), MONTHS), nY)
    zt = np.tile(np.arange(MONTHS), nY * nC)
    keep = ue.compatible[zk, zc]
    zj, zk, zc, zt = zj[keep], zk[keep], zc[keep], zt[keep]
    margin = ue.margin_per_t[zj, zk, zc]
    impact_coef = ue.avoided_loss[zc]
    if objective == "return":
        z_cost = ue.ramp_factor * margin + impact_weight * impact_coef
    else:
        z_cost = impact_coef + 1e-9 * ue.ramp_factor * margin
    z_col = m.add_cols(len(zj), z_cost, 0.0)

    # R1 one technology per site and technology family (families store disjoint commodity sets,
    # so a site can host, say, one cold room and one milk cooler without double counting)
    fam = tech_families(ue)
    keys = sorted({(int(j), fam[int(k)]) for j, k in jk})
    r1 = {key: r for key, r in zip(keys, m.add_rows(len(keys), -np.inf, 1.0))}
    m.add_terms([r1[(int(j), fam[int(k)])] for j, k in jk], y_col, 1.0)

    # R2 no double counting of supply
    ict = np.ravel_multi_index((xi, xc, xt), (nI, nC, MONTHS))
    uniq_ict, inv = np.unique(ict, return_inverse=True)
    ii, cc, tt = np.unravel_index(uniq_ict, (nI, nC, MONTHS))
    r2 = m.add_rows(len(uniq_ict), -np.inf, dm.residual[ii, cc, tt])
    m.add_terms(r2[inv], x_col, 1.0)

    # R3 flow balance per (j, c, t)
    jct_x = np.ravel_multi_index((xj, xc, xt), (nJ, nC, MONTHS))
    jct_z = np.ravel_multi_index((zj, zc, zt), (nJ, nC, MONTHS))
    uniq_jct = np.unique(np.concatenate([jct_x, jct_z]))
    r3 = m.add_rows(len(uniq_jct), 0.0, 0.0)
    pos = {int(v): r for v, r in zip(uniq_jct, r3)}
    m.add_terms([pos[int(v)] for v in jct_x], x_col, 1.0)
    m.add_terms([pos[int(v)] for v in jct_z], z_col, -1.0)

    # R4 capacity per (j, k, t)
    jkt_z = np.ravel_multi_index((zj, zk, zt), (nJ, nK, MONTHS))
    uniq_jkt, inv4 = np.unique(jkt_z, return_inverse=True)
    r4 = m.add_rows(len(uniq_jkt), -np.inf, 0.0)
    m.add_terms(r4[inv4], z_col, ue.hold[zc] / DAYS_PER_MONTH)
    j4, k4, t4 = np.unravel_index(uniq_jkt, (nJ, nK, MONTHS))
    m.add_terms(r4, [y_index[(int(a), int(b))] for a, b in zip(j4, k4)], -ue.eff_capacity_t[j4, k4, t4])

    # R5 viability per built unit (no cross-subsidy between units at the same site)
    r5 = m.add_rows(nY, 0.0, np.inf)
    unit_row = {(int(j), int(k)): r for (j, k), r in zip(jk, r5)}
    m.add_terms([unit_row[(int(a), int(b))] for a, b in zip(zj, zk)], z_col, ue.ramp_factor * margin)
    m.add_terms(r5, y_col, -(1 + profile.viability_buffer) * y_fixed)

    # Optional portfolio constraints
    if profile.budget_local is not None:
        r = m.add_rows(1, -np.inf, profile.budget_local)
        m.add_terms(np.full(nY, r[0]), y_col, ue.capex_local_net[jk[:, 1]])
    if profile.max_sites is not None:
        r = m.add_rows(1, -np.inf, profile.max_sites)
        m.add_terms(np.full(nY, r[0]), y_col, 1.0)
    county = sites["county"].to_numpy()
    for group, n_min in profile.min_sites_per_county_group.items():
        members = set(cfg.county_groups.get(group, []))
        sel = np.array([county[j] in members for j in jk[:, 0]])
        r = m.add_rows(1, n_min, np.inf)
        if sel.any():
            m.add_terms(np.full(sel.sum(), r[0]), y_col[sel], 1.0)
    if min_impact_t is not None:
        r = m.add_rows(1, min_impact_t, np.inf)
        m.add_terms(np.full(len(z_col), r[0]), z_col, impact_coef)

    sol = m.solve(maximize=True, time_limit=time_limit, mip_gap=mip_gap, verbose=verbose, start=start)
    if not sol.ok:
        return SitingSolution(sol.status, np.array([], int), np.array([], int), np.nan, np.nan, np.nan,
                              np.array([]), sol.mip_gap)
    yv = sol.x[y_col] > 0.5
    built = jk[yv]
    zv = sol.x[z_col]
    profit = float((ue.ramp_factor * margin * zv).sum() - y_fixed[yv].sum())
    impact = float((impact_coef * zv).sum())
    thr = np.array([zv[(zj == j) & (zk == k)].sum() for j, k in built])
    order = np.argsort(built[:, 0])
    return SitingSolution(sol.status, built[order, 0], built[order, 1], sol.objective, profit, impact,
                          thr[order], sol.mip_gap, raw_x=sol.x)


def pareto_frontier(cfg: CountryConfig, profile: StakeholderProfile, sites: pd.DataFrame, dm: DemandModel,
                    ue: UnitEconomics, allowed: np.ndarray, n_points: int = 6, time_limit: float = 120.0,
                    mip_gap: float = 0.01) -> List[SitingSolution]:
    """Return-impact frontier by weighted sums.

    Each point maximises annual profit + w * tonnes of loss avoided for a value w (local currency per
    tonne) on a geometric grid, ending with the pure impact solve. Weighted sums find the supported
    points of the frontier; each solve is as easy as the base model, unlike epsilon-constraint solves,
    which can stall on budget-constrained instances. The weight is a direct reading of the "price of
    impact" a funder would have to accept to move along the frontier.
    """
    price_ref = float(np.max(ue.price)) if len(ue.price) else 1.0
    weights = [0.0] + list(np.geomspace(0.02 * price_ref, 2.0 * price_ref, max(n_points - 2, 1)))
    out = []
    for w in weights:
        sol = solve_siting(cfg, profile, sites, dm, ue, allowed, "return", time_limit=time_limit,
                           mip_gap=mip_gap, impact_weight=float(w))
        sol.impact_weight = float(w)
        out.append(sol)
    best_imp = solve_siting(cfg, profile, sites, dm, ue, allowed, "impact", time_limit=time_limit, mip_gap=mip_gap)
    best_imp.impact_weight = float("inf")
    out.append(best_imp)
    return out
