"""Layer 1: hard exclusions.

These are non-compensatory rules. A site that fails any of them is removed,
whatever its other merits, and the reason is recorded. Weighting these
criteria instead would let a good score on one criterion buy back a fatal flaw.
"""
from __future__ import annotations

from typing import Optional

import numpy as np
import pandas as pd

from .config import CountryConfig, StakeholderProfile


def screen_sites(
    sites: pd.DataFrame,
    cfg: CountryConfig,
    profile: Optional[StakeholderProfile] = None,
    catchment_surplus_t: Optional[np.ndarray] = None,
) -> pd.DataFrame:
    s = cfg.screening
    reasons = [[] for _ in range(len(sites))]

    def flag(mask, text):
        for i in np.flatnonzero(np.asarray(mask)):
            reasons[i].append(text)

    flag(sites["minutes_to_road"] > s.max_travel_minutes_to_road, "too far from an all-weather road")
    if s.exclude_protected:
        flag(sites["protected"] == 1, "inside a protected area")
    if s.exclude_flood_prone:
        flag(sites["flood_prone"] == 1, "flood-prone")
    flag(sites["security_index"] > s.max_security_index, "security risk above threshold")
    if catchment_surplus_t is not None:
        flag(np.asarray(catchment_surplus_t) < s.min_surplus_in_catchment_t,
             "cold-responsive surplus in catchment below minimum")
    if profile is not None and profile.require_anchor_offtaker:
        flag(sites["anchor_offtaker"] == 0, "no committed offtaker (required by this profile)")

    out = sites[["site_id", "name", "county"]].copy()
    out["passed"] = [len(r) == 0 for r in reasons]
    out["exclusion_reasons"] = ["; ".join(r) for r in reasons]
    return out
