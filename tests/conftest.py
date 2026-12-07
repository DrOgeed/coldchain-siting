"""Tiny, hand-checkable fixture: four supply points, three candidate sites, two commodities."""
from pathlib import Path

import pandas as pd
import pytest
import yaml

FLAT = [1] * 12

CONFIG = {
    "country": "Testland",
    "iso3": "TST",
    "demo": True,
    "capture_share_theta": 0.5,
    "commodities": {
        "veg": {"marketed_share": 0.8, "cold_responsive_share": 0.5, "adoption_share": 0.5,
                "seasonal_profile": FLAT, "holding_days": 5, "loss_without_cooling": 0.3,
                "loss_with_cooling": 0.1, "price_per_t": 50000, "capturable_spread_per_t": 5000,
                "handling_cost_per_t": 1000, "tariff_per_t_day": 1000, "tonnes_marketed_per_user_year": 2,
                "women_user_share": 0.6},
        "milk": {"marketed_share": 0.9, "cold_responsive_share": 0.9, "adoption_share": 0.5,
                 "seasonal_profile": FLAT, "holding_days": 1, "loss_without_cooling": 0.15,
                 "loss_with_cooling": 0.03, "price_per_t": 50000, "capturable_spread_per_t": 0,
                 "handling_cost_per_t": 200, "tariff_per_t_day": 2000, "tonnes_marketed_per_user_year": 2,
                 "women_user_share": 0.5},
    },
    "technologies": {
        "room": {"energy": "grid", "capacity_t": 10, "capex_usd": 20000, "fixed_opex_per_year": 200000,
                 "energy_kwh_per_t_day": 1.5, "lifetime_years": 10, "refrigerant": "R290", "refrigerant_gwp": 3,
                 "refrigerant_charge_kg": 1, "annual_leak_rate": 0.05, "holdover_hours": 6,
                 "commodities": ["veg"]},
        "cooler": {"energy": "grid", "capacity_t": 2, "capex_usd": 8000, "fixed_opex_per_year": 100000,
                   "energy_kwh_per_t_day": 10, "lifetime_years": 10, "refrigerant": "R290", "refrigerant_gwp": 3,
                   "refrigerant_charge_kg": 1, "annual_leak_rate": 0.05, "holdover_hours": 4,
                   "commodities": ["milk"]},
    },
    "profiles": {
        "investor": {"objective": "return", "discount_rate": 0.15, "horizon_years": 10, "viability_buffer": 0.1},
        "budgeted": {"objective": "impact", "discount_rate": 0.08, "horizon_years": 10, "grant_share_of_capex": 0.5,
                     "budget_local": 1500000, "max_sites": 1},
    },
    "energy": {"grid_tariff_per_kwh": 25, "diesel_cost_per_kwh": 60, "grid_ef_kgco2_per_kwh": 0.1,
               "diesel_ef_kgco2_per_kwh": 0.8},
    "finance": {"currency": "KES", "fx_per_usd": 130, "ramp_up": [0.5, 0.75]},
    "uncertainty": {"draws": 20},
    "soft_criteria_weights": {"equity": 0.5, "food": 0.3, "women": 0.2},
    "data_layers": [{"name": "all", "source": "test", "license": "test", "vintage_year": 2026, "quality": 0.5,
                     "synthetic": True}],
    "data_paths": {"supply": "supply.csv", "sites": "sites.csv", "existing_hubs": "hubs.csv",
                   "facilities": "fac.csv", "service_centres": "centres.csv"},
}


def _site(i, lat, lon, **kw):
    row = {"site_id": f"S{i}", "name": f"Site {i}", "county": kw.pop("county", "A"), "lon": lon, "lat": lat,
           "paved_share": 0.8, "minutes_to_road": 5, "grid_access": 1, "outage_hours_per_day": 2,
           "solar_kwh_per_kwp_day": 5.0, "anchor_offtaker": 1, "security_index": 0.1, "flood_prone": 0,
           "protected": 0, "technician_hours": 1}
    row.update(kw)
    return row


@pytest.fixture
def tiny(tmp_path: Path):
    supply = []
    for p, (lat, lon) in enumerate([(0.0, 37.0), (0.05, 37.05), (0.5, 37.5), (0.55, 37.55)]):
        supply.append({"point_id": f"P{p}", "county": "A" if p < 2 else "B", "lon": lon, "lat": lat,
                       "paved_share": 0.7, "commodity": "veg", "production_t_year": 6000})
        supply.append({"point_id": f"P{p}", "county": "A" if p < 2 else "B", "lon": lon, "lat": lat,
                       "paved_share": 0.7, "commodity": "milk", "production_t_year": 3000})
    sites = [_site(1, 0.02, 37.02), _site(2, 0.52, 37.52, county="B"),
             _site(3, 3.0, 40.0, county="C", flood_prone=1)]
    pd.DataFrame(supply).to_csv(tmp_path / "supply.csv", index=False)
    pd.DataFrame(sites).to_csv(tmp_path / "sites.csv", index=False)
    pd.DataFrame(columns=["hub_id", "county", "lon", "lat", "capacity_t", "operational", "commodities"]).to_csv(
        tmp_path / "hubs.csv", index=False)
    pd.DataFrame([
        {"facility_id": "F1", "county": "A", "lon": 37.0, "lat": 0.0, "annual_births": 800,
         "has_functional_pqs_cce": 0, "power_hours_per_day": 12, "zero_dose_share": 0.05},
        {"facility_id": "F2", "county": "B", "lon": 37.5, "lat": 0.5, "annual_births": 400,
         "has_functional_pqs_cce": 0, "power_hours_per_day": 3, "zero_dose_share": 0.3},
        {"facility_id": "F3", "county": "B", "lon": 37.6, "lat": 0.6, "annual_births": 300,
         "has_functional_pqs_cce": 1, "power_hours_per_day": 20, "zero_dose_share": 0.02},
    ]).to_csv(tmp_path / "fac.csv", index=False)
    pd.DataFrame([{"centre_id": "C1", "county": "A", "lon": 37.0, "lat": 0.0}]).to_csv(
        tmp_path / "centres.csv", index=False)
    cfg_path = tmp_path / "test.yaml"
    cfg_path.write_text(yaml.safe_dump(CONFIG))
    return cfg_path
