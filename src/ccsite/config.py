"""Configuration schema.

Every number the model uses lives in a country YAML file validated here.
Nothing country-specific is hard-coded in the engine, so a new country is a
new YAML file plus data adapters.
"""
from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Literal, Optional

import yaml
from pydantic import BaseModel, Field, field_validator, model_validator

MONTHS = 12
DAYS_PER_MONTH = 365.0 / 12.0


class Commodity(BaseModel):
    """Parameters for one perishable value chain.

    All money values are in the country's local currency.
    """

    name: str
    marketed_share: float = Field(ge=0, le=1, description="Share of production sold off-farm")
    cold_responsive_share: float = Field(
        ge=0, le=1, description="Share of marketed volume that gains value from cooling"
    )
    adoption_share: float = Field(
        ge=0, le=1,
        description="Share of cold-responsive volume whose owners would pay for storage at all "
                    "(quantity side of willingness to pay; theta is the price side)",
    )
    seasonal_profile: List[float] = Field(description="12 monthly harvest weights; normalised on load")
    holding_days: float = Field(gt=0, description="Typical days a tonne stays in the hub")
    loss_without_cooling: float = Field(ge=0, le=1, description="Post-harvest loss share without cooling")
    loss_with_cooling: float = Field(ge=0, le=1, description="Post-harvest loss share with cooling")
    price_per_t: float = Field(gt=0, description="Wholesale price per tonne")
    capturable_spread_per_t: float = Field(
        ge=0, description="Expected temporal or spatial price gain per tonne from holding"
    )
    handling_cost_per_t: float = Field(ge=0, description="Extra handling and transport cost per tonne")
    tariff_per_t_day: float = Field(gt=0, description="Storage fee charged per tonne-day")
    tonnes_marketed_per_user_year: float = Field(gt=0, description="Typical marketed volume per user")
    women_user_share: float = Field(ge=0, le=1, description="Share of users who are women")
    food_loss_ef_tco2e_per_t: float = Field(
        default=0.0, ge=0, description="Emissions embodied in a tonne of lost food (optional account)"
    )

    @field_validator("seasonal_profile")
    @classmethod
    def _twelve(cls, v: List[float]) -> List[float]:
        if len(v) != MONTHS or min(v) < 0 or sum(v) <= 0:
            raise ValueError("seasonal_profile needs 12 non-negative values with a positive sum")
        s = float(sum(v))
        return [x / s for x in v]

    @model_validator(mode="after")
    def _loss_order(self) -> "Commodity":
        if self.loss_with_cooling > self.loss_without_cooling:
            raise ValueError(f"{self.name}: loss_with_cooling exceeds loss_without_cooling")
        return self

    @property
    def avoided_loss_share(self) -> float:
        return self.loss_without_cooling - self.loss_with_cooling

    @property
    def value_per_t(self) -> float:
        """Gross value a user gets from cooling one tonne (before paying the fee)."""
        return self.avoided_loss_share * self.price_per_t + self.capturable_spread_per_t - self.handling_cost_per_t


class Technology(BaseModel):
    name: str
    energy: Literal["grid", "solar", "hybrid", "diesel"]
    capacity_t: float = Field(gt=0, description="Usable storage capacity in tonnes")
    capex_usd: float = Field(gt=0)
    fixed_opex_per_year: float = Field(ge=0, description="Staff, maintenance, insurance (local currency)")
    energy_kwh_per_t_day: float = Field(ge=0)
    lifetime_years: int = Field(gt=0)
    refrigerant: str
    refrigerant_gwp: float = Field(ge=0)
    refrigerant_charge_kg: float = Field(ge=0)
    annual_leak_rate: float = Field(ge=0, le=1)
    holdover_hours: float = Field(ge=0, description="Hours the room holds temperature without power")
    design_solar_kwh_per_kwp_day: Optional[float] = Field(
        default=None, description="Solar yield the PV array was sized for; lower site yield derates capacity"
    )
    relocatable: bool = False
    commodities: Optional[List[str]] = Field(
        default=None, description="Commodities this technology can store; None means all"
    )
    max_fill: float = Field(default=0.9, gt=0, le=1, description="Maximum practical average fill")


class StakeholderProfile(BaseModel):
    name: str
    objective: Literal["return", "impact", "balanced"]
    discount_rate: float = Field(gt=-0.5, lt=1.0, description="Real or nominal rate used for NPV")
    horizon_years: int = Field(gt=0)
    grant_share_of_capex: float = Field(default=0.0, ge=0, le=1)
    usd_debt_share: float = Field(default=0.0, ge=0, le=1, description="Share of capex financed in USD")
    fx_depreciation_per_year: float = Field(default=0.0, ge=-0.5, le=1.0)
    require_anchor_offtaker: bool = False
    viability_buffer: float = Field(
        default=0.10, ge=0, le=1.0,
        description="Operating margin must exceed annualised fixed cost by this share before a site is allowed",
    )
    debt_share: float = Field(default=0.0, ge=0, le=1, description="Share of net capex financed by a loan (for DSCR)")
    debt_rate: float = Field(default=0.16, ge=0, lt=1)
    debt_tenor_years: int = Field(default=5, gt=0)
    budget_local: Optional[float] = Field(default=None, gt=0, description="Cap on net capex across all sites")
    max_sites: Optional[int] = Field(default=None, gt=0)
    min_sites_per_county_group: Dict[str, int] = Field(default_factory=dict)


class Screening(BaseModel):
    max_travel_minutes_to_road: float = 120.0
    exclude_protected: bool = True
    exclude_flood_prone: bool = True
    max_security_index: float = Field(default=0.8, ge=0, le=1)
    min_surplus_in_catchment_t: float = 100.0


class Spatial(BaseModel):
    catchment_minutes: float = Field(default=120.0, gt=0, description="Max supplier travel time to a hub")
    huff_beta_per_min: float = Field(default=0.02, gt=0, description="Distance decay in the Huff model")
    outside_option_utility: float = Field(
        default=1.0, gt=0, description="Utility of not using any cold store (selling fresh, own storage)"
    )
    circuity: float = Field(default=1.35, ge=1.0)
    speed_kmh_paved: float = Field(default=50.0, gt=0)
    speed_kmh_unpaved: float = Field(default=25.0, gt=0)
    rainy_months: List[int] = Field(default_factory=lambda: [3, 4, 5, 10, 11, 12])
    rainy_unpaved_slowdown: float = Field(default=1.5, ge=1.0)
    no_anchor_capture_multiplier: float = Field(
        default=0.5, ge=0, le=1, description="Share of demand a hub can win without a committed buyer"
    )


class Energy(BaseModel):
    grid_tariff_per_kwh: float
    diesel_cost_per_kwh: float
    grid_ef_kgco2_per_kwh: float
    diesel_ef_kgco2_per_kwh: float
    spoilage_share_per_outage_hour_beyond_holdover: float = Field(default=0.002, ge=0)


class Finance(BaseModel):
    currency: str
    fx_per_usd: float = Field(gt=0)
    ramp_up: List[float] = Field(default_factory=lambda: [0.5, 0.75], description="Utilisation multipliers for the first years")
    tax_rate: float = Field(default=0.0, ge=0, le=1)


class UncertaintySpec(BaseModel):
    draws: int = Field(default=500, gt=10)
    seed: int = 42
    surplus_sigma: float = 0.30
    price_sigma: float = 0.20
    surplus_price_correlation: float = Field(default=-0.5, ge=-1, le=1)
    theta_alpha: float = 4.0
    theta_beta: float = 6.0
    beta_range: List[float] = Field(default_factory=lambda: [0.7, 1.3])
    capex_triangular: List[float] = Field(default_factory=lambda: [0.9, 1.0, 1.4])
    discount_rate_spread: float = 0.04
    outage_multiplier_range: List[float] = Field(default_factory=lambda: [0.5, 2.0])
    fx_depreciation_range: List[float] = Field(default_factory=lambda: [0.0, 0.10])


class HealthSpec(BaseModel):
    """Vaccine cold chain module. Public-sector gap filling, not an IRR problem."""

    ilr_min_power_hours: float = Field(default=8.0, description="Gavi guidance: ILR needs about 8 h/day of mains power")
    sdd_cost_usd: float = 6000.0
    ilr_cost_usd: float = 3000.0
    service_max_minutes: float = 240.0
    max_service_centres: int = 8
    zero_dose_weight: float = Field(default=1.0, ge=0, description="Extra priority per unit zero-dose share")


class DataLayer(BaseModel):
    name: str
    source: str
    license: str
    vintage_year: int
    quality: float = Field(ge=0, le=1, description="0 to 1 expert rating of reliability")
    synthetic: bool = False
    effective_resolution: str = ""


class CountryConfig(BaseModel):
    country: str
    iso3: str
    admin_level_name: str = "county"
    demo: bool = False
    capture_share_theta: float = Field(
        default=0.4, ge=0, le=1, description="Share of a user's gross cooling value they will pay as fees"
    )
    commodities: Dict[str, Commodity]
    technologies: Dict[str, Technology]
    profiles: Dict[str, StakeholderProfile]
    screening: Screening = Screening()
    spatial: Spatial = Spatial()
    energy: Energy
    finance: Finance
    uncertainty: UncertaintySpec = UncertaintySpec()
    health: HealthSpec = HealthSpec()
    county_groups: Dict[str, List[str]] = Field(default_factory=dict)
    soft_criteria_weights: Dict[str, float] = Field(
        default_factory=dict,
        description="Pre-registered weights for non-monetised criteria (equity, food security). Used only by SMAA.",
    )
    weights_registered_by: str = ""
    weights_registered_on: str = ""
    data_layers: List[DataLayer] = Field(default_factory=list)
    data_paths: Dict[str, str] = Field(default_factory=dict)
    confidence_decay_per_year: float = 0.05

    @field_validator("commodities", "technologies", "profiles", mode="before")
    @classmethod
    def _inject_names(cls, v):
        if isinstance(v, dict):
            for k, item in v.items():
                if isinstance(item, dict):
                    item.setdefault("name", k)
        return v

    def resolve_path(self, key: str, base: Path) -> Path:
        p = Path(self.data_paths[key])
        return p if p.is_absolute() else (base / p)


def load_config(path: str | Path) -> CountryConfig:
    path = Path(path)
    with open(path, "r", encoding="utf-8") as fh:
        raw = yaml.safe_load(fh)
    cfg = CountryConfig.model_validate(raw)
    return cfg
