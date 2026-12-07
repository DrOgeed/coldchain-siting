"""Layer 4a: site cash flows.

Vectorised over sites so the Monte Carlo layer can call it thousands of times.
Money and impact are kept in separate modules on purpose.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import numpy_financial as npf

from .config import StakeholderProfile
from .economics import crf


@dataclass
class Financials:
    npv: np.ndarray
    irr: np.ndarray
    payback_years: np.ndarray
    min_dscr: np.ndarray
    lcoc_per_t_day: np.ndarray
    breakeven_utilisation: np.ndarray
    cash_flows: np.ndarray  # [site, year 0..H]


def _ramp(ramp, horizon):
    return np.array([ramp[y] if y < len(ramp) else 1.0 for y in range(horizon)])


def site_financials(
    capex_net: np.ndarray,
    fixed_opex: np.ndarray,
    annual_revenue: np.ndarray,
    annual_var_cost: np.ndarray,
    occupancy_t_days: np.ndarray,
    nominal_capacity_t: np.ndarray,
    lifetime_years: np.ndarray,
    profile: StakeholderProfile,
    ramp_up,
    tax_rate: float = 0.0,
    fallback_margin_per_t_day: np.ndarray | None = None,
    compute_irr: bool = True,
) -> Financials:
    capex_net = np.asarray(capex_net, float)
    n = capex_net.size
    H = profile.horizon_years
    r = profile.discount_rate
    years = np.arange(1, H + 1)
    disc = (1 + r) ** -years
    ramp = _ramp(ramp_up, H)
    life = np.asarray(lifetime_years, int)

    op_margin = annual_revenue - annual_var_cost                      # steady state
    cf = np.zeros((n, H + 1))
    cf[:, 0] = -capex_net
    fx = np.zeros((n, H))
    if profile.usd_debt_share > 0 and profile.fx_depreciation_per_year > 0:
        base = profile.usd_debt_share * capex_net * np.array([crf(r, int(L)) for L in life])
        fx = base[:, None] * ((1 + profile.fx_depreciation_per_year) ** years[None, :] - 1)
    dep = capex_net / life
    ebitda = ramp[None, :] * op_margin[:, None] - fixed_opex[:, None] - fx
    tax = tax_rate * np.clip(ebitda - dep[:, None], 0, None)
    cf[:, 1:] = ebitda - tax
    # replacements and salvage
    repl = np.zeros((n, H))
    for s in range(n):
        y = life[s]
        while y < H:
            repl[s, y - 1] += capex_net[s]
            y += life[s]
    cf[:, 1:] -= repl
    age_end = H % life
    remaining = np.where(age_end == 0, 0, life - age_end)
    salvage = capex_net * remaining / life
    cf[:, -1] += salvage

    npv = cf[:, 0] + (cf[:, 1:] * disc[None, :]).sum(axis=1)

    irr = np.full(n, np.nan)
    if compute_irr:
        for s in range(n):
            if cf[s, 1:].sum() + cf[s, 0] > -1e18 and (cf[s, 1:] > 0).any():
                try:
                    irr[s] = npf.irr(cf[s])
                except Exception:  # pragma: no cover - numerical edge cases
                    irr[s] = np.nan
    cum = np.cumsum(cf, axis=1)
    payback = np.full(n, np.inf)
    for s in range(n):
        idx = np.flatnonzero(cum[s] >= 0)
        if idx.size:
            payback[s] = idx[0]

    debt = profile.debt_share * capex_net
    min_dscr = np.full(n, np.nan)
    if profile.debt_share > 0:
        T = min(profile.debt_tenor_years, H)
        service = debt * crf(profile.debt_rate, profile.debt_tenor_years)
        with np.errstate(divide="ignore", invalid="ignore"):
            min_dscr = np.min(cf[:, 1:T + 1] / service[:, None], axis=1)

    ann_capex = capex_net * np.array([crf(r, int(L)) for L in life])
    with np.errstate(divide="ignore", invalid="ignore"):
        lcoc = (ann_capex + fixed_opex + annual_var_cost) / occupancy_t_days
        m_td = np.where(occupancy_t_days > 0, op_margin / occupancy_t_days, np.nan)
    if fallback_margin_per_t_day is not None:
        m_td = np.where(np.isnan(m_td), fallback_margin_per_t_day, m_td)
    full_margin = m_td * nominal_capacity_t * 365.0
    A = full_margin * (ramp * disc).sum()
    pv_repl = (repl * disc[None, :]).sum(axis=1)
    B = capex_net + ((fixed_opex[:, None] + fx) * disc[None, :]).sum(axis=1) + pv_repl - salvage * disc[-1]
    with np.errstate(divide="ignore", invalid="ignore"):
        u_star = np.where(A > 0, B / A, np.inf)
    return Financials(npv=npv, irr=irr, payback_years=payback, min_dscr=min_dscr,
                      lcoc_per_t_day=lcoc, breakeven_utilisation=u_star, cash_flows=cf)
