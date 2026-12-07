"""Input tables and their schemas.

The engine reads plain CSV files with fixed columns so that any country,
any data provider and any upstream pipeline (MapSPAM rasters, KNBS tables,
KAMIS prices, member surveys) can feed it. Loaders validate columns, ranges
and keys and fail loudly rather than silently filling gaps.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional

import numpy as np
import pandas as pd

from .config import CountryConfig

SCHEMAS: Dict[str, Dict[str, str]] = {
    "supply": {
        "point_id": "str",
        "county": "str",
        "lon": "float",
        "lat": "float",
        "paved_share": "float",
        "commodity": "str",
        "production_t_year": "float",
    },
    "sites": {
        "site_id": "str",
        "name": "str",
        "county": "str",
        "lon": "float",
        "lat": "float",
        "paved_share": "float",
        "minutes_to_road": "float",
        "grid_access": "int",
        "outage_hours_per_day": "float",
        "solar_kwh_per_kwp_day": "float",
        "anchor_offtaker": "int",
        "security_index": "float",
        "flood_prone": "int",
        "protected": "int",
        "technician_hours": "float",
    },
    "existing_hubs": {
        "hub_id": "str",
        "county": "str",
        "lon": "float",
        "lat": "float",
        "capacity_t": "float",
        "operational": "int",
        "commodities": "str",
    },
    "facilities": {
        "facility_id": "str",
        "county": "str",
        "lon": "float",
        "lat": "float",
        "annual_births": "float",
        "has_functional_pqs_cce": "int",
        "power_hours_per_day": "float",
        "zero_dose_share": "float",
    },
    "facilities_aggregate": {
        "facility_id": "str",
        "county": "str",
        "lon": "float",
        "lat": "float",
        "annual_births": "float",
        "facilities_n": "float",
        "functional_share": "float",
        "power_hours_per_day": "float",
        "zero_dose_share": "float",
    },
    "service_centres": {
        "centre_id": "str",
        "county": "str",
        "lon": "float",
        "lat": "float",
    },
}

RANGES = {
    "paved_share": (0, 1),
    "security_index": (0, 1),
    "zero_dose_share": (0, 1),
    "functional_share": (0, 1),
    "outage_hours_per_day": (0, 24),
    "power_hours_per_day": (0, 24),
    "lat": (-35, 38),
    "lon": (-26, 60),
}


class InputError(ValueError):
    pass


def _validate(df: pd.DataFrame, schema: Dict[str, str], table: str) -> pd.DataFrame:
    missing = [c for c in schema if c not in df.columns]
    if missing:
        raise InputError(f"{table}: missing columns {missing}")
    df = df.copy()
    for col, kind in schema.items():
        if kind == "float":
            df[col] = pd.to_numeric(df[col], errors="raise").astype(float)
        elif kind == "int":
            df[col] = pd.to_numeric(df[col], errors="raise").astype(int)
        else:
            df[col] = df[col].astype(str)
        if df[col].isna().any():
            raise InputError(f"{table}: column {col} has missing values")
        if col in RANGES:
            lo, hi = RANGES[col]
            bad = df[(df[col] < lo) | (df[col] > hi)]
            if len(bad):
                raise InputError(f"{table}: {col} outside [{lo}, {hi}] in {len(bad)} rows")
    return df


@dataclass
class Inputs:
    supply: pd.DataFrame
    sites: pd.DataFrame
    existing_hubs: pd.DataFrame
    facilities: Optional[pd.DataFrame] = None
    service_centres: Optional[pd.DataFrame] = None
    soft_criteria: Optional[pd.DataFrame] = None

    @property
    def supply_points(self) -> pd.DataFrame:
        """One row per supply point with location attributes."""
        return (
            self.supply.groupby("point_id", as_index=False)
            .agg(county=("county", "first"), lon=("lon", "first"), lat=("lat", "first"),
                 paved_share=("paved_share", "first"))
            .sort_values("point_id")
            .reset_index(drop=True)
        )

    def production_matrix(self, commodities: List[str]) -> np.ndarray:
        """Array [point, commodity] of annual production in tonnes."""
        pts = self.supply_points["point_id"].tolist()
        piv = self.supply.pivot_table(index="point_id", columns="commodity",
                                      values="production_t_year", aggfunc="sum", fill_value=0.0)
        piv = piv.reindex(index=pts, columns=commodities, fill_value=0.0)
        return piv.to_numpy(dtype=float)


def load_inputs(cfg: CountryConfig, base: Path) -> Inputs:
    def read(key: str, required: bool = True) -> Optional[pd.DataFrame]:
        if key not in cfg.data_paths:
            if required:
                raise InputError(f"config.data_paths has no '{key}' entry")
            return None
        p = cfg.resolve_path(key, base)
        if not p.exists():
            if required:
                raise InputError(f"{key}: file not found at {p}")
            return None
        df = pd.read_csv(p)
        if key == "facilities" and "facilities_n" in df.columns:
            # aggregate mode: one row per area with facility counts and shares
            df = _validate(df, SCHEMAS["facilities_aggregate"], key)
        elif key in SCHEMAS:
            df = _validate(df, SCHEMAS[key], key)
        return df

    supply = read("supply")
    unknown = sorted(set(supply["commodity"]) - set(cfg.commodities))
    if unknown:
        raise InputError(f"supply: commodities not in config: {unknown}")
    if (supply["production_t_year"] < 0).any():
        raise InputError("supply: negative production")
    sites = read("sites")
    if sites["site_id"].duplicated().any():
        raise InputError("sites: duplicate site_id")
    hubs = read("existing_hubs", required=False)
    if hubs is None:
        hubs = pd.DataFrame(columns=list(SCHEMAS["existing_hubs"]))
    return Inputs(
        supply=supply,
        sites=sites.reset_index(drop=True),
        existing_hubs=hubs.reset_index(drop=True),
        facilities=read("facilities", required=False),
        service_centres=read("service_centres", required=False),
        soft_criteria=read("soft_criteria", required=False),
    )
