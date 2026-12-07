"""Vaccine and pharmaceutical cold chain module.

Public immunisation cold chain is a gap-filling and maintenance problem, not
an investment-return problem, so it gets its own logic:

1. Gap analysis: immunising facilities without functional WHO PQS equipment,
   prioritised by births and zero-dose share.
2. Technology rule: ice-lined refrigerator (ILR) where mains power is available
   for at least ``ilr_min_power_hours`` a day, otherwise solar direct drive (SDD).
3. Maintenance network: a maximal covering location model that places a limited
   number of technician service centres to cover the most births within a
   travel-time limit. Equipment without maintenance is the documented failure.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from .config import CountryConfig
from .geo import travel_minutes
from .milp import SparseMILP


@dataclass
class HealthResult:
    facility_gaps: pd.DataFrame
    county_summary: pd.DataFrame
    service_centres: pd.DataFrame
    coverage_share_births: float


def facility_gaps(cfg: CountryConfig, fac: pd.DataFrame) -> pd.DataFrame:
    h = cfg.health
    out = fac.copy()
    out["needs_equipment"] = out["has_functional_pqs_cce"] == 0
    out["recommended_technology"] = np.where(out["power_hours_per_day"] >= h.ilr_min_power_hours, "ILR", "SDD")
    out["equipment_cost_usd"] = np.where(out["recommended_technology"] == "ILR", h.ilr_cost_usd, h.sdd_cost_usd)
    out.loc[~out["needs_equipment"], "equipment_cost_usd"] = 0.0
    out["priority_weight"] = out["annual_births"] * (1 + h.zero_dose_weight * out["zero_dose_share"])
    out["priority_rank"] = out["priority_weight"].where(out["needs_equipment"], -1).rank(ascending=False,
                                                                                       method="first")
    return out.sort_values("priority_rank")


def maintenance_mclp(cfg: CountryConfig, fac: pd.DataFrame, centres: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    """Choose service centres to maximise births covered within the travel limit."""
    h = cfg.health
    t = travel_minutes(fac.lat, fac.lon, np.full(len(fac), 0.5), centres.lat, centres.lon,
                       np.full(len(centres), 0.8), cfg.spatial).max(axis=2)  # worst month
    cover = t <= h.service_max_minutes  # [facility, centre]
    w = fac["annual_births"].to_numpy(float)
    m = SparseMILP()
    y = m.add_cols(len(centres), 0.0, 0, 1, integer=True)
    z = m.add_cols(len(fac), w, 0, 1)
    r = m.add_rows(len(fac), -np.inf, 0.0)   # z_i - sum_j a_ij y_j <= 0
    m.add_terms(r, z, 1.0)
    fi, cj = np.nonzero(cover)
    m.add_terms(r[fi], y[cj], -1.0)
    rp = m.add_rows(1, -np.inf, h.max_service_centres)
    m.add_terms(np.full(len(y), rp[0]), y, 1.0)
    sol = m.solve(maximize=True, time_limit=60)
    chosen = np.flatnonzero(sol.x[y] > 0.5)
    covered = cover[:, chosen].any(axis=1) if chosen.size else np.zeros(len(fac), bool)
    return chosen, covered


def aggregate_gaps(cfg: CountryConfig, fac: pd.DataFrame) -> pd.DataFrame:
    """Aggregate mode: one row per area with facility counts and a functional-equipment share.

    Expected facilities needing equipment = facilities_n x (1 - functional_share); births at those
    facilities are assumed proportional. The technology rule uses the area's typical power hours.
    """
    h = cfg.health
    out = fac.copy()
    out["facilities_needing_cce"] = out["facilities_n"] * (1 - out["functional_share"])
    out["births_at_gap_facilities"] = out["annual_births"] * (1 - out["functional_share"])
    out["recommended_technology"] = np.where(out["power_hours_per_day"] >= h.ilr_min_power_hours, "ILR", "SDD")
    unit = np.where(out["recommended_technology"] == "ILR", h.ilr_cost_usd, h.sdd_cost_usd)
    out["equipment_cost_usd"] = out["facilities_needing_cce"] * unit
    out["priority_weight"] = out["births_at_gap_facilities"] * (1 + h.zero_dose_weight * out["zero_dose_share"])
    out["priority_rank"] = out["priority_weight"].rank(ascending=False, method="first")
    return out.sort_values("priority_rank")


def run_health(cfg: CountryConfig, fac: pd.DataFrame, centres: pd.DataFrame | None) -> HealthResult:
    if "facilities_n" in fac.columns:
        gaps = aggregate_gaps(cfg, fac)
        if centres is not None and len(centres):
            chosen, covered = maintenance_mclp(cfg, fac.reset_index(drop=True), centres.reset_index(drop=True))
            sc = centres.iloc[chosen].copy()
            cov = float(fac["annual_births"].to_numpy()[covered].sum() / fac["annual_births"].sum())
            gaps = gaps.merge(pd.DataFrame({"facility_id": fac["facility_id"].to_numpy(),
                                            "within_service_reach": covered}), on="facility_id")
        else:
            sc, cov = pd.DataFrame(), np.nan
        summ = gaps.groupby("county").agg(
            facilities=("facilities_n", "sum"),
            facilities_needing_cce=("facilities_needing_cce", "sum"),
            births_at_gap_facilities=("births_at_gap_facilities", "sum"),
            sdd_needed=("facilities_needing_cce", lambda s: float(s[gaps.loc[s.index, "recommended_technology"] == "SDD"].sum())),
            ilr_needed=("facilities_needing_cce", lambda s: float(s[gaps.loc[s.index, "recommended_technology"] == "ILR"].sum())),
            equipment_cost_usd=("equipment_cost_usd", "sum"),
            zero_dose_share=("zero_dose_share", "mean"),
        ).reset_index().sort_values("births_at_gap_facilities", ascending=False)
        return HealthResult(gaps, summ, sc, cov)
    gaps = facility_gaps(cfg, fac)
    if centres is not None and len(centres):
        chosen, covered = maintenance_mclp(cfg, fac.reset_index(drop=True), centres.reset_index(drop=True))
        sc = centres.iloc[chosen].copy()
        cov = float(fac["annual_births"].to_numpy()[covered].sum() / fac["annual_births"].sum())
        gaps = gaps.merge(pd.DataFrame({"facility_id": fac["facility_id"].to_numpy(), "within_service_reach": covered}),
                          on="facility_id")
    else:
        sc, cov = pd.DataFrame(), np.nan
    summ = gaps.groupby("county").agg(
        facilities=("facility_id", "count"),
        facilities_needing_cce=("needs_equipment", "sum"),
        births_at_gap_facilities=("annual_births", lambda s: float(s[gaps.loc[s.index, "needs_equipment"]].sum())),
        sdd_needed=("recommended_technology", lambda s: int(((s == "SDD") & gaps.loc[s.index, "needs_equipment"]).sum())),
        ilr_needed=("recommended_technology", lambda s: int(((s == "ILR") & gaps.loc[s.index, "needs_equipment"]).sum())),
        equipment_cost_usd=("equipment_cost_usd", "sum"),
    ).reset_index().sort_values("births_at_gap_facilities", ascending=False)
    return HealthResult(gaps, summ, sc, cov)
