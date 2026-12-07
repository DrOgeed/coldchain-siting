"""Layer 4b: impact accounts, in physical units.

Accounts are reported side by side and never summed into one number. Food
saved is not also counted as income and again as emissions avoided and then
added up; each account answers a different question.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from .config import CountryConfig


def impact_accounts(cfg: CountryConfig, flows_jct: np.ndarray, tech_idx: np.ndarray) -> pd.DataFrame:
    """flows_jct: tonnes entering each opened site, [site, commodity, month].

    tech_idx: technology index per opened site.
    """
    comms = list(cfg.commodities.values())
    techs = list(cfg.technologies.values())
    annual = flows_jct.sum(axis=2)  # [j, c]
    avoided = np.array([c.avoided_loss_share for c in comms])
    price = np.array([c.price_per_t for c in comms])
    per_user = np.array([c.tonnes_marketed_per_user_year for c in comms])
    women = np.array([c.women_user_share for c in comms])
    hold = np.array([c.holding_days for c in comms])
    food_ef = np.array([c.food_loss_ef_tco2e_per_t for c in comms])

    loss_t = annual @ avoided
    value = annual @ (avoided * price)
    users = annual / per_user[None, :]
    women_users = users @ women
    tdays = annual @ hold
    e = cfg.energy
    energy_t = np.zeros(len(tech_idx))
    refrig_t = np.zeros(len(tech_idx))
    for j, k in enumerate(tech_idx):
        t = techs[int(k)]
        kwh = tdays[j] * t.energy_kwh_per_t_day
        if t.energy == "grid":
            ef = e.grid_ef_kgco2_per_kwh
        elif t.energy == "hybrid":
            ef = 0.5 * e.grid_ef_kgco2_per_kwh
        elif t.energy == "diesel":
            ef = e.diesel_ef_kgco2_per_kwh
        else:
            ef = 0.0
        energy_t[j] = kwh * ef / 1000.0
        refrig_t[j] = t.refrigerant_charge_kg * t.annual_leak_rate * t.refrigerant_gwp / 1000.0
    avoided_food_em = annual @ (avoided * food_ef)
    return pd.DataFrame({
        "food_loss_avoided_t": loss_t,
        "value_retained_local": value,
        "user_equivalents": users.sum(axis=1),
        "women_user_equivalents": women_users,
        "energy_emissions_tco2e": energy_t,
        "refrigerant_emissions_tco2e": refrig_t,
        "avoided_food_loss_emissions_tco2e": avoided_food_em,
    })
