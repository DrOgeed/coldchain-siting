"""Generate the synthetic Kenya demo dataset.

Everything produced here is SYNTHETIC. County names and headquarters
coordinates are real reference data; every production volume, site
attribute, existing hub and health facility is invented to exercise the
model end to end. The broad agro-ecological pattern (highland horticulture,
lake fisheries, arid livestock, coastal fruit) is realistic in shape only.

Run:  python scripts/make_demo_data.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "demo"
rng = np.random.default_rng(2026)

counties = pd.read_csv(ROOT / "data" / "reference" / "kenya_counties.csv", dtype={"county_code": str})

ZONES = {
    "urban": ["Nairobi", "Mombasa"],
    "highland_horti": ["Meru", "Kirinyaga", "Murang'a", "Embu", "Tharaka-Nithi", "Kiambu", "Laikipia"],
    "highland_potato_dairy": ["Nyandarua", "Nyeri", "Elgeyo-Marakwet", "Bomet", "Uasin Gishu", "Nakuru",
                              "Trans Nzoia", "Kericho", "Nandi"],
    "lake_fish": ["Kisumu", "Homa Bay", "Siaya", "Migori", "Busia"],
    "coast_fruit": ["Kwale", "Kilifi", "Lamu", "Taita Taveta", "Tana River"],
    "western_mixed": ["Kakamega", "Bungoma", "Vihiga", "Kisii", "Nyamira"],
    "eastern_dry_fruit": ["Machakos", "Makueni", "Kitui"],
    "arid_livestock": ["Garissa", "Wajir", "Mandera", "Marsabit", "Isiolo", "Samburu", "West Pokot", "Baringo",
                       "Kajiado", "Narok", "Turkana"],
}
ZONE_OF = {c: z for z, cs in ZONES.items() for c in cs}

# illustrative annual production per county, tonnes (shape only, not statistics)
BASE = {
    "urban":               {"vegetables": 8000, "fruit": 4000, "potato": 1000, "dairy": 15000, "fish": 2000, "meat": 3000},
    "highland_horti":      {"vegetables": 90000, "fruit": 40000, "potato": 30000, "dairy": 60000, "fish": 500, "meat": 4000},
    "highland_potato_dairy": {"vegetables": 40000, "fruit": 10000, "potato": 120000, "dairy": 150000, "fish": 500, "meat": 6000},
    "lake_fish":           {"vegetables": 30000, "fruit": 15000, "potato": 5000, "dairy": 20000, "fish": 25000, "meat": 3000},
    "coast_fruit":         {"vegetables": 15000, "fruit": 80000, "potato": 500, "dairy": 10000, "fish": 4000, "meat": 3000},
    "western_mixed":       {"vegetables": 50000, "fruit": 30000, "potato": 20000, "dairy": 50000, "fish": 1500, "meat": 3000},
    "eastern_dry_fruit":   {"vegetables": 25000, "fruit": 70000, "potato": 2000, "dairy": 25000, "fish": 300, "meat": 4000},
    "arid_livestock":      {"vegetables": 3000, "fruit": 2000, "potato": 200, "dairy": 30000, "fish": 1500, "meat": 12000},
}
SPREAD_DEG = {"urban": 0.08, "arid_livestock": 0.7}
PAVED = {"urban": 0.9, "arid_livestock": 0.15, "coast_fruit": 0.35}
ANCHOR_HQ = {"Nairobi", "Mombasa", "Kisumu", "Nakuru", "Uasin Gishu", "Meru", "Kirinyaga", "Murang'a", "Kiambu",
             "Machakos", "Nyandarua", "Homa Bay", "Kilifi"}
POINTS_PER_COUNTY = 6
SITES_PER_COUNTY = 3


def jitter(lat, lon, deg, n):
    return lat + rng.normal(0, deg, n), lon + rng.normal(0, deg, n)


supply_rows, site_rows, soft_rows, fac_rows, centre_rows = [], [], [], [], []
for _, c in counties.iterrows():
    z = ZONE_OF[c.county]
    spread = SPREAD_DEG.get(z, 0.25)
    paved = PAVED.get(z, 0.5)
    lat, lon = jitter(c.hq_lat, c.hq_lon, spread, POINTS_PER_COUNTY)
    weights = rng.dirichlet(np.ones(POINTS_PER_COUNTY) * 1.5)
    for p in range(POINTS_PER_COUNTY):
        pid = f"KE{c.county_code}-P{p + 1}"
        ps = float(np.clip(paved + rng.normal(0, 0.1), 0.05, 0.98))
        for com, base in BASE[z].items():
            vol = base * rng.lognormal(0, 0.35) * weights[p]
            if vol > 1:
                supply_rows.append({"point_id": pid, "county": c.county, "lon": round(lon[p], 4),
                                    "lat": round(lat[p], 4), "paved_share": round(ps, 2), "commodity": com,
                                    "production_t_year": round(vol, 1)})
    s_lat, s_lon = jitter(c.hq_lat, c.hq_lon, spread * 0.8, SITES_PER_COUNTY)
    s_lat[0], s_lon[0] = c.hq_lat, c.hq_lon
    arid = z == "arid_livestock"
    for s in range(SITES_PER_COUNTY):
        hq = s == 0
        sid = f"KE{c.county_code}-S{s + 1}"
        grid = 1 if hq else int(rng.random() < (0.3 if arid else 0.8))
        site_rows.append({
            "site_id": sid,
            "name": f"{c.hq_town} town" if hq else f"{c.county} node {s}",
            "county": c.county, "lon": round(s_lon[s], 4), "lat": round(s_lat[s], 4),
            "paved_share": round(float(np.clip(paved + (0.3 if hq else 0) + rng.normal(0, 0.1), 0.05, 0.98)), 2),
            "minutes_to_road": round(float(5 if hq else rng.gamma(2, 25 if arid else 10)), 0),
            "grid_access": grid,
            "outage_hours_per_day": round(float(np.clip(rng.gamma(2, 2.5 if arid else 1.0), 0, 20)), 1),
            "solar_kwh_per_kwp_day": round(float(rng.uniform(5.2, 6.2) if arid else rng.uniform(4.2, 5.4)), 2),
            "anchor_offtaker": int((hq and c.county in ANCHOR_HQ) or rng.random() < 0.2),
            "security_index": round(float(rng.uniform(0.3, 0.95) if arid else rng.uniform(0.02, 0.35)), 2),
            "flood_prone": int(rng.random() < (0.25 if c.county in ("Tana River", "Kisumu", "Busia") else 0.04)),
            "protected": int(rng.random() < 0.03),
            "technician_hours": round(float(1 if hq else rng.gamma(2, 2.5 if arid else 1.0)), 1),
            "ground_truthed": 0,
        })
        soft_rows.append({
            "site_id": sid,
            "equity_index": round(float(rng.uniform(0.5, 0.9) if arid else rng.uniform(0.1, 0.6)), 3),
            "food_insecurity": round(float(rng.uniform(0.5, 0.95) if arid else rng.uniform(0.1, 0.5)), 3),
            "climate_vulnerability": round(float(rng.uniform(0.5, 0.95) if arid else rng.uniform(0.2, 0.6)), 3),
            "women_participation": round(float(rng.uniform(0.3, 0.8)), 3),
        })
    f_lat, f_lon = jitter(c.hq_lat, c.hq_lon, spread, 8)
    for f in range(8):
        power = float(np.clip(rng.normal(6 if arid else 14, 5), 0, 24))
        fac_rows.append({
            "facility_id": f"KE{c.county_code}-F{f + 1}", "county": c.county,
            "lon": round(f_lon[f], 4), "lat": round(f_lat[f], 4),
            "annual_births": round(float(rng.lognormal(6.2, 0.6)), 0),
            "has_functional_pqs_cce": int(rng.random() < (0.6 if arid else 0.8)),
            "power_hours_per_day": round(power, 1),
            "zero_dose_share": round(float(rng.uniform(0.1, 0.45) if arid else rng.uniform(0.01, 0.12)), 3),
        })
    centre_rows.append({"centre_id": f"KE{c.county_code}-C1", "county": c.county,
                        "lon": c.hq_lon, "lat": c.hq_lat})

hubs = pd.DataFrame([
    {"hub_id": "EX-01", "county": "Nairobi", "lon": 36.85, "lat": -1.30, "capacity_t": 300, "operational": 1, "commodities": "all"},
    {"hub_id": "EX-02", "county": "Mombasa", "lon": 39.66, "lat": -4.05, "capacity_t": 150, "operational": 1, "commodities": "all"},
    {"hub_id": "EX-03", "county": "Nakuru", "lon": 36.07, "lat": -0.29, "capacity_t": 40, "operational": 1, "commodities": "vegetables;fruit;dairy"},
    {"hub_id": "EX-04", "county": "Kisumu", "lon": 34.75, "lat": -0.10, "capacity_t": 30, "operational": 1, "commodities": "fish"},
    {"hub_id": "EX-05", "county": "Nyandarua", "lon": 36.39, "lat": -0.27, "capacity_t": 250, "operational": 0, "commodities": "potato"},
    {"hub_id": "EX-06", "county": "Meru", "lon": 37.66, "lat": 0.05, "capacity_t": 250, "operational": 0, "commodities": "potato"},
    {"hub_id": "EX-07", "county": "Kirinyaga", "lon": 37.30, "lat": -0.55, "capacity_t": 20, "operational": 1, "commodities": "vegetables;fruit"},
])

OUT.mkdir(parents=True, exist_ok=True)
pd.DataFrame(supply_rows).to_csv(OUT / "supply.csv", index=False)
pd.DataFrame(site_rows).to_csv(OUT / "sites.csv", index=False)
pd.DataFrame(soft_rows).to_csv(OUT / "soft_criteria.csv", index=False)
pd.DataFrame(fac_rows).to_csv(OUT / "facilities.csv", index=False)
pd.DataFrame(centre_rows).to_csv(OUT / "service_centres.csv", index=False)
hubs.to_csv(OUT / "existing_hubs.csv", index=False)
(OUT / "README.md").write_text(
    "# Synthetic demo data\n\n"
    "Every file in this folder is synthetic and generated by `scripts/make_demo_data.py` with a fixed seed.\n"
    "County names and headquarters coordinates are real; production volumes, site attributes, existing hubs\n"
    "and health facilities are invented. Existing hubs EX-05 and EX-06 are marked non-operational to show how\n"
    "idle public stores are handled. Do not use these files for decisions.\n", encoding="utf-8")
print(f"supply rows {len(supply_rows)}, sites {len(site_rows)}, facilities {len(fac_rows)}")
