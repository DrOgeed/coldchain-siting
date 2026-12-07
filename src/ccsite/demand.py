"""Layer 2: from production to capturable cooling demand.

Chain of quantities, each with its own parameter so none is skipped:

    production -> marketed -> cold-responsive -> adopting (owners who would pay
    for storage at all) -> monthly (harvest calendar)
    -> left over after existing cold stores (capacity-capped Huff shares)
    -> capturable by a new hub (distance decay, outside option, offtaker)

Production is never used directly as demand.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional

import numpy as np
import pandas as pd

from .config import DAYS_PER_MONTH, MONTHS, CountryConfig
from .data import Inputs
from .geo import travel_minutes


@dataclass
class DemandModel:
    commodities: List[str]
    point_ids: List[str]
    site_ids: List[str]
    potential: np.ndarray            # [i, c, t] cold-responsive marketed surplus, t/month
    absorbed_existing: np.ndarray    # [i, c, t] taken by existing operational hubs
    residual: np.ndarray             # [i, c, t] available to new hubs
    travel_is: np.ndarray            # [i, j, t] minutes, supply point to candidate site
    in_catchment: np.ndarray         # [i, j, t] bool
    attraction: np.ndarray           # [i, j, t] exp(-beta * minutes), zero outside catchment
    capture_ceiling: np.ndarray      # [i, j, t] share of residual a single new hub could win
    anchor_multiplier: np.ndarray    # [j]

    def catchment_residual_t_year(self) -> np.ndarray:
        """Annual residual cold-responsive tonnes reachable from each site."""
        reach = self.in_catchment.any(axis=2)          # [i, j]
        tot = self.residual.sum(axis=(1, 2))           # [i]
        return reach.T.astype(float) @ tot


def monthly_potential(cfg: CountryConfig, inputs: Inputs, surplus_multiplier: float = 1.0) -> np.ndarray:
    comms = list(cfg.commodities)
    prod = inputs.production_matrix(comms)  # [i, c]
    share = np.array([cfg.commodities[c].marketed_share * cfg.commodities[c].cold_responsive_share
                      * cfg.commodities[c].adoption_share for c in comms])
    season = np.array([cfg.commodities[c].seasonal_profile for c in comms])  # [c, t]
    return surplus_multiplier * prod[:, :, None] * share[None, :, None] * season[None, :, :]


def existing_absorption(cfg: CountryConfig, inputs: Inputs, potential: np.ndarray,
                        beta_multiplier: float = 1.0) -> np.ndarray:
    """Volume already served by operational existing hubs.

    Each hub wins a Huff share of nearby demand, then is capped at its own
    monthly throughput capacity. Ignoring existing capacity is the classic
    way a siting tool recommends building next to an empty competitor.
    """
    hubs = inputs.existing_hubs
    if len(hubs):
        # p_operational (0 to 1) lets public assets with unknown status count in proportion to the
        # probability that they actually run; otherwise the binary operational flag is used.
        p_op = hubs["p_operational"].astype(float) if "p_operational" in hubs else hubs["operational"].astype(float)
        hubs = hubs.assign(p_op=p_op.clip(0, 1))
        hubs = hubs[hubs["p_op"] > 0]
    if len(hubs) == 0:
        return np.zeros_like(potential)
    comms = list(cfg.commodities)
    sp = cfg.spatial
    pts = inputs.supply_points
    t_ih = travel_minutes(pts.lat, pts.lon, pts.paved_share, hubs.lat, hubs.lon,
                          np.full(len(hubs), 0.7), sp)
    beta = sp.huff_beta_per_min * beta_multiplier
    ref_cap = float(np.median([t.capacity_t for t in cfg.technologies.values()]))
    eff_cap = hubs["capacity_t"].to_numpy() * hubs["p_op"].to_numpy()
    attract = (eff_cap / ref_cap)[None, :, None] * np.exp(-beta * t_ih)
    attract = np.where(t_ih <= sp.catchment_minutes, attract, 0.0)
    # which commodities each hub accepts
    serves = np.zeros((len(hubs), len(comms)))
    for h, spec in enumerate(hubs["commodities"].astype(str)):
        allowed = comms if spec.strip().lower() in ("all", "", "nan") else [s.strip() for s in spec.split(";")]
        for c, name in enumerate(comms):
            serves[h, c] = 1.0 if name in allowed else 0.0
    absorbed = np.zeros_like(potential)
    hold = np.array([cfg.commodities[c].holding_days for c in comms])
    cap_throughput = eff_cap * 0.9 * DAYS_PER_MONTH  # expected tonne-days per month
    for t in range(MONTHS):
        # share[i, h, c]
        a = attract[:, :, t][:, :, None] * serves[None, :, :]
        denom = a.sum(axis=1) + sp.outside_option_utility  # [i, c]
        share = a / denom[:, None, :]
        flow = share * potential[:, None, :, t]  # [i, h, c]
        tdays = (flow * hold[None, None, :]).sum(axis=(0, 2))  # [h]
        scale = np.where(tdays > cap_throughput, cap_throughput / np.maximum(tdays, 1e-12), 1.0)
        flow = flow * scale[None, :, None]
        absorbed[:, :, t] = flow.sum(axis=1)
    return np.minimum(absorbed, potential)


def build_demand(cfg: CountryConfig, inputs: Inputs, surplus_multiplier: float = 1.0,
                 beta_multiplier: float = 1.0, travel_override: Optional[np.ndarray] = None) -> DemandModel:
    sp = cfg.spatial
    pts = inputs.supply_points
    sites = inputs.sites
    potential = monthly_potential(cfg, inputs, surplus_multiplier)
    absorbed = existing_absorption(cfg, inputs, potential, beta_multiplier)
    residual = np.clip(potential - absorbed, 0.0, None)
    t_is = travel_minutes(pts.lat, pts.lon, pts.paved_share, sites.lat, sites.lon, sites.paved_share,
                          sp, override=travel_override)
    inside = t_is <= sp.catchment_minutes
    beta = sp.huff_beta_per_min * beta_multiplier
    attraction = np.where(inside, np.exp(-beta * t_is), 0.0)
    anchor = np.where(sites["anchor_offtaker"].to_numpy() == 1, 1.0, sp.no_anchor_capture_multiplier)
    ceiling = attraction / (attraction + sp.outside_option_utility) * anchor[None, :, None]
    return DemandModel(
        commodities=list(cfg.commodities),
        point_ids=pts["point_id"].tolist(),
        site_ids=sites["site_id"].tolist(),
        potential=potential,
        absorbed_existing=absorbed,
        residual=residual,
        travel_is=t_is,
        in_catchment=inside,
        attraction=attraction,
        capture_ceiling=ceiling,
        anchor_multiplier=anchor,
    )


def huff_allocation(dm: DemandModel, open_sites: np.ndarray, outside_utility: float) -> np.ndarray:
    """Behavioural allocation of residual demand among the opened hubs.

    Returns flows [i, j, c, t] in t/month entering each hub (before capacity caps).
    Users split between open hubs and the outside option by relative
    attractiveness. Unlike the optimiser, this does not assume users go
    wherever the operator would like them to.
    """
    mask = np.zeros(len(dm.site_ids))
    mask[open_sites] = 1.0
    a = dm.attraction * mask[None, :, None] * dm.anchor_multiplier[None, :, None]  # [i, j, t]
    denom = a.sum(axis=1, keepdims=True) + outside_utility
    share = a / denom  # [i, j, t]
    return share[:, :, None, :] * dm.residual[:, None, :, :]
