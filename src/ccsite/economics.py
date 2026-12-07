"""Unit economics shared by the optimiser and the evaluator.

All quantities are per site j, technology k, commodity c and month t.
Throughput x is tonnes entering the hub per month; occupancy is the average
tonnes in storage, x * holding_days / days_in_month. Utilisation is
occupancy divided by nominal capacity.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List

import numpy as np
import pandas as pd

from .config import DAYS_PER_MONTH, MONTHS, CountryConfig, StakeholderProfile

INCOMPATIBLE_MARGIN = -1e12  # margin used where a technology cannot store a commodity
MIN_SOLAR_YIELD = 3.0  # kWh/kWp/day below which solar-only cold rooms are not offered


def crf(rate: float, years: int) -> float:
    """Capital recovery factor."""
    if years <= 0:
        raise ValueError("years must be positive")
    if abs(rate) < 1e-12:
        return 1.0 / years
    return rate * (1 + rate) ** years / ((1 + rate) ** years - 1)


@dataclass
class UnitEconomics:
    tech_names: List[str]
    feasible: np.ndarray           # [j, k] bool
    eff_capacity_t: np.ndarray     # [j, k, t] usable average occupancy, tonnes
    nominal_capacity_t: np.ndarray  # [k]
    revenue_per_t: np.ndarray      # [c] fee actually collectable per tonne stored
    wtp_ceiling_per_t: np.ndarray  # [c] theta * gross value per tonne
    tariff_exceeds_wtp: np.ndarray  # [c] bool
    var_cost_per_t: np.ndarray     # [j, k, c] energy + spoilage liability per tonne
    margin_per_t: np.ndarray       # [j, k, c]
    compatible: np.ndarray         # [k, c] technology can store commodity
    capex_local_net: np.ndarray    # [k] after grant
    fixed_annual: np.ndarray       # [k] CRF capex + fixed opex + FX loss annuity
    fixed_opex: np.ndarray         # [k]
    ramp_factor: float             # PV-weighted average utilisation multiplier over the horizon
    hold: np.ndarray               # [c]
    avoided_loss: np.ndarray       # [c]
    price: np.ndarray              # [c]


def solar_month_factor(cfg: CountryConfig) -> np.ndarray:
    """Relative solar yield by month: rainy months lose about 15 percent."""
    f = np.array([0.85 if (m + 1) in cfg.spatial.rainy_months else 1.0 for m in range(MONTHS)])
    return f / f.mean()


def ramp_factor(profile: StakeholderProfile, ramp: List[float]) -> float:
    r = profile.discount_rate
    years = np.arange(1, profile.horizon_years + 1)
    mult = np.array([ramp[y - 1] if y - 1 < len(ramp) else 1.0 for y in years])
    disc = (1 + r) ** -years
    return float((mult * disc).sum() / disc.sum())


def fx_loss_annuity(cfg: CountryConfig, profile: StakeholderProfile, capex_local: float, years: int) -> float:
    """Average extra annual cost from servicing USD debt as the local currency weakens."""
    if profile.usd_debt_share <= 0 or profile.fx_depreciation_per_year <= 0:
        return 0.0
    base = profile.usd_debt_share * capex_local * crf(profile.discount_rate, years)
    t = np.arange(1, years + 1)
    disc = (1 + profile.discount_rate) ** -t
    loss = base * ((1 + profile.fx_depreciation_per_year) ** t - 1)
    return float((loss * disc).sum() / disc.sum())


def build_unit_economics(cfg: CountryConfig, sites: pd.DataFrame, profile: StakeholderProfile,
                         theta: float | None = None, price_multiplier: float = 1.0,
                         capex_multiplier: float = 1.0, outage_multiplier: float = 1.0,
                         discount_rate: float | None = None) -> UnitEconomics:
    if discount_rate is not None:
        profile = profile.model_copy(update={"discount_rate": discount_rate})
    theta = cfg.capture_share_theta if theta is None else theta
    comms = list(cfg.commodities.values())
    techs = list(cfg.technologies.values())
    nj, nk, nc = len(sites), len(techs), len(comms)

    hold = np.array([c.holding_days for c in comms])
    price = np.array([c.price_per_t for c in comms]) * price_multiplier
    avoided = np.array([c.avoided_loss_share for c in comms])
    gross_value = avoided * price + np.array([c.capturable_spread_per_t for c in comms]) * price_multiplier \
        - np.array([c.handling_cost_per_t for c in comms])
    wtp = theta * np.clip(gross_value, 0, None)
    tariff = np.array([c.tariff_per_t_day for c in comms]) * hold
    revenue = np.minimum(tariff, wtp)

    grid = sites["grid_access"].to_numpy() == 1
    solar = sites["solar_kwh_per_kwp_day"].to_numpy()
    outage = np.clip(sites["outage_hours_per_day"].to_numpy() * outage_multiplier, 0, 24)
    sfac = solar_month_factor(cfg)

    feasible = np.zeros((nj, nk), dtype=bool)
    effcap = np.zeros((nj, nk, MONTHS))
    var_cost = np.zeros((nj, nk, nc))
    e = cfg.energy
    for k, t in enumerate(techs):
        base_cap = t.capacity_t * t.max_fill
        if t.energy == "grid":
            feasible[:, k] = grid
            effcap[:, k, :] = base_cap
            excess = np.clip(outage - t.holdover_hours, 0, None)  # hours/day
            spoil_share = np.clip(excess * e.spoilage_share_per_outage_hour_beyond_holdover, 0, 1)
            energy_cost = t.energy_kwh_per_t_day * hold[None, :] * e.grid_tariff_per_kwh
            spoil_cost = spoil_share[:, None] * hold[None, :] * price[None, :]
            var_cost[:, k, :] = energy_cost + spoil_cost
        elif t.energy == "hybrid":
            feasible[:, k] = grid & (solar >= MIN_SOLAR_YIELD)
            effcap[:, k, :] = base_cap
            share_grid = 0.5
            var_cost[:, k, :] = t.energy_kwh_per_t_day * hold[None, :] * e.grid_tariff_per_kwh * share_grid
        elif t.energy == "solar":
            feasible[:, k] = solar >= MIN_SOLAR_YIELD
            design = t.design_solar_kwh_per_kwp_day or 5.0
            derate = np.clip(solar[:, None] * sfac[None, :] / design, 0, 1)
            effcap[:, k, :] = base_cap * derate
            var_cost[:, k, :] = 0.0
        elif t.energy == "diesel":
            feasible[:, k] = True
            effcap[:, k, :] = base_cap
            var_cost[:, k, :] = t.energy_kwh_per_t_day * hold[None, :] * e.diesel_cost_per_kwh
    capex_local = np.array([t.capex_usd for t in techs]) * cfg.finance.fx_per_usd * capex_multiplier
    capex_net = capex_local * (1 - profile.grant_share_of_capex)
    fixed_opex = np.array([t.fixed_opex_per_year for t in techs])
    fixed_annual = np.array([
        capex_net[k] * crf(profile.discount_rate, techs[k].lifetime_years)
        + fixed_opex[k]
        + fx_loss_annuity(cfg, profile, capex_net[k], techs[k].lifetime_years)
        for k in range(nk)
    ])
    compatible = np.ones((nk, nc), dtype=bool)
    names = [c.name for c in comms]
    for k, t in enumerate(techs):
        if t.commodities is not None:
            unknown = set(t.commodities) - set(names)
            if unknown:
                raise ValueError(f"technology {t.name} lists unknown commodities {sorted(unknown)}")
            compatible[k] = [n in t.commodities for n in names]
    margin = revenue[None, None, :] - var_cost
    margin = np.where(compatible[None, :, :], margin, INCOMPATIBLE_MARGIN)
    return UnitEconomics(
        tech_names=[t.name for t in techs],
        feasible=feasible,
        eff_capacity_t=effcap,
        nominal_capacity_t=np.array([t.capacity_t for t in techs]),
        revenue_per_t=revenue,
        wtp_ceiling_per_t=wtp,
        tariff_exceeds_wtp=tariff > wtp,
        var_cost_per_t=var_cost,
        margin_per_t=margin,
        compatible=compatible,
        capex_local_net=capex_net,
        fixed_annual=fixed_annual,
        fixed_opex=fixed_opex,
        ramp_factor=ramp_factor(profile, cfg.finance.ramp_up),
        hold=hold,
        avoided_loss=avoided,
        price=price,
    )
