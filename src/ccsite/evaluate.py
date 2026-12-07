"""Behavioural evaluation of a chosen portfolio.

The optimiser assumes flows go wherever they maximise the objective. Real
users choose by distance and habit. This evaluator re-allocates demand with
Huff shares among the opened hubs, caps each hub at its capacity, and only
then computes money and impact. The gap between the two views is reported as
the optimiser's optimism.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Sequence

import numpy as np
import pandas as pd

from .config import DAYS_PER_MONTH, CountryConfig, StakeholderProfile
from .capacity import fill_by_priority
from .demand import DemandModel, huff_allocation
from .economics import UnitEconomics
from .finance import site_financials
from .impact import impact_accounts


@dataclass
class PortfolioResult:
    sites: pd.DataFrame          # one row per opened site
    monthly_utilisation: np.ndarray  # [opened site, month]
    flows_jct: np.ndarray        # [opened site, commodity, month]
    cash_flows: np.ndarray = None  # [opened site, year 0..H]


def evaluate_portfolio(cfg: CountryConfig, profile: StakeholderProfile, sites_df: pd.DataFrame,
                       dm: DemandModel, ue: UnitEconomics, open_idx: Sequence[int], tech_idx: Sequence[int],
                       compute_irr: bool = True, with_impact: bool = True) -> PortfolioResult:
    open_idx = np.asarray(open_idx, dtype=int)
    tech_idx = np.asarray(tech_idx, dtype=int)
    if open_idx.size == 0:
        return PortfolioResult(pd.DataFrame(), np.zeros((0, 12)), np.zeros((0, len(dm.commodities), 12)),
                               np.zeros((0, profile.horizon_years + 1)))
    flows = huff_allocation(dm, open_idx, cfg.spatial.outside_option_utility)  # [i, j, c, t]
    offered = flows.sum(axis=0)[open_idx]  # [n, c, t]
    cap = ue.eff_capacity_t[open_idx, tech_idx, :]  # [n, t]
    site_flows = fill_by_priority(offered, ue.hold, ue.margin_per_t[open_idx, tech_idx, :], cap)
    occ = (site_flows * ue.hold[None, :, None]).sum(axis=1) / DAYS_PER_MONTH  # [n, t]
    turned_away = (offered - site_flows).sum(axis=(1, 2))

    rev_c = ue.revenue_per_t
    var_c = ue.var_cost_per_t[open_idx, tech_idx, :]  # [n, c]
    annual_t = site_flows.sum(axis=2)  # [n, c]
    revenue = annual_t @ rev_c
    var_cost = (annual_t * var_c).sum(axis=1)
    occ_td = (annual_t * ue.hold[None, :]).sum(axis=1)
    nominal = ue.nominal_capacity_t[tech_idx]
    techs = list(cfg.technologies.values())
    life = np.array([techs[k].lifetime_years for k in tech_idx])

    # margin per tonne-day from the catchment mix, used when a site gets no flow
    resid_mix = dm.residual.sum(axis=(0, 2))
    resid_mix = resid_mix / max(resid_mix.sum(), 1e-12)
    comp = ue.compatible[tech_idx]                                   # [n, c]
    m_c = np.where(comp, ue.margin_per_t[open_idx, tech_idx, :], 0.0) / ue.hold[None, :]
    w = comp * resid_mix[None, :]
    fallback = (m_c * w).sum(axis=1) / np.maximum(w.sum(axis=1), 1e-12)

    fin = site_financials(ue.capex_local_net[tech_idx], ue.fixed_opex[tech_idx], revenue, var_cost, occ_td,
                          nominal, life, profile, cfg.finance.ramp_up, cfg.finance.tax_rate,
                          fallback_margin_per_t_day=fallback, compute_irr=compute_irr)
    util_month = occ / nominal[:, None]
    util = util_month.mean(axis=1)
    df = pd.DataFrame({
        "site_id": sites_df["site_id"].to_numpy()[open_idx],
        "name": sites_df["name"].to_numpy()[open_idx],
        "county": sites_df["county"].to_numpy()[open_idx],
        "technology": [ue.tech_names[k] for k in tech_idx],
        "throughput_t_year": annual_t.sum(axis=1),
        "utilisation": util,
        "min_month_utilisation": util_month.min(axis=1),
        "breakeven_utilisation": fin.breakeven_utilisation,
        "revenue_local": revenue,
        "var_cost_local": var_cost,
        "capex_net_local": ue.capex_local_net[tech_idx],
        "npv_local": fin.npv,
        "irr": fin.irr,
        "payback_years": fin.payback_years,
        "min_dscr": fin.min_dscr,
        "lcoc_per_t_day": fin.lcoc_per_t_day,
        "demand_turned_away_t": turned_away,
        "anchor_offtaker": sites_df["anchor_offtaker"].to_numpy()[open_idx],
    })
    if with_impact:
        imp = impact_accounts(cfg, site_flows, tech_idx)
        df = pd.concat([df, imp], axis=1)
    return PortfolioResult(sites=df, monthly_utilisation=util_month, flows_jct=site_flows,
                           cash_flows=fin.cash_flows)
