"""Build the Kenya model inputs from the sourced tables in data/kenya/raw/.

Every number either comes from a named source (see each raw file's source column and
data/kenya/README.md) or is a labelled prior listed in PRIORS below. Run:

    python scripts/build_kenya_inputs.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "kenya" / "raw"
OUT = ROOT / "data" / "kenya"

counties = pd.read_csv(ROOT / "data" / "reference" / "kenya_counties.csv", dtype={"county_code": str})
CODE = dict(zip(counties.county, counties.county_code))
HQ = counties.set_index("county")[["hq_town", "hq_lat", "hq_lon"]]

# ---------------------------------------------------------------- priors (no county data found)
LOW_GRID = {"Turkana", "West Pokot", "Wajir", "Samburu", "Mandera", "Marsabit"}  # under 25% household access, 2019 census
NORTH = {"Turkana", "Marsabit", "Mandera", "Wajir", "Garissa", "Isiolo", "Samburu"}
EAST_COAST = {"Kitui", "Machakos", "Makueni", "Mombasa", "Kwale", "Kilifi", "Lamu", "Tana River", "Taita Taveta",
              "Nairobi", "Kajiado", "Embu", "Tharaka-Nithi"}
SECURITY_PRIOR = {"Mandera": 0.75, "Wajir": 0.6, "Garissa": 0.6, "Lamu": 0.6, "Turkana": 0.5, "Baringo": 0.5,
                  "West Pokot": 0.5, "Samburu": 0.5, "Marsabit": 0.5, "Isiolo": 0.4, "Tana River": 0.4,
                  "Elgeyo-Marakwet": 0.35}
ANCHOR_COUNTIES = {"Nairobi", "Mombasa", "Kisumu", "Nakuru", "Uasin Gishu", "Kirinyaga", "Meru", "Kisii",
                   "Nyandarua"}  # county HQ hosts a regional wholesale market (Tegemeo WPS 32 and market notes)
FUNCTIONAL_CCE_SHARE = 0.709  # Vihiga public immunising facilities with a functional fridge (PMC11025400)
PRIORS = {
    "outage_hours_per_day": "2 h/day, 4 h/day in counties with under 25% household electricity access",
    "solar_kwh_per_kwp_day": "5.5 highlands and west, 6.2 east and coast, 6.8 north, 7.0 Meru (ProfileSolar bands)",
    "security_index": "0.15 default; higher priors for counties with documented insecurity; replace with ACLED",
    "anchor_offtaker": "1 where the county HQ hosts a regional wholesale market or at named market nodes",
    "paved_share": "0.8 HQ, 0.5 other nodes, 0.3 lower in northern counties",
}


def solar(c: str) -> float:
    if c == "Meru":
        return 7.0
    if c in NORTH:
        return 6.8
    if c in EAST_COAST:
        return 6.2
    return 5.5


def paved(c: str, hq: bool) -> float:
    base = 0.8 if hq else 0.5
    return round(base - (0.3 if c in NORTH else 0.0), 2)


# ---------------------------------------------------------------- supply
rows = []


def add(county, commodity, tonnes, source, confidence):
    if tonnes and tonnes > 0:
        rows.append({"county": county, "commodity": commodity, "production_t_year": round(float(tonnes), 1),
                     "source": source, "confidence": confidence})


pot = pd.read_csv(RAW / "potato_county_2023.csv")
for _, r in pot.iterrows():
    add(r.county, "potato", r.production_t, "MoALD NAPR 2023-2024 Annex 9 (2023)", "H")

live = pd.read_csv(RAW / "livestock_products_county_2021.csv")
for _, r in live.iterrows():
    add(r.county, "milk", r.milk_kg / 1000, "MoALD NAPR 2023-2024 Annex 27 (2021)", "H")
    meat = r.beef_kg + r.mutton_kg + r.chevon_kg + r.pork_kg + r.poultry_kg
    add(r.county, "meat", meat / 1000, "MoALD NAPR 2023-2024 Annex 27 (2021), beef+mutton+chevon+pork+poultry", "H")

nat = pd.read_csv(RAW / "national_totals.csv").set_index("commodity")
avo = pd.read_csv(RAW / "avocado_area_county_2023.csv")
avo_total_area = avo.harvested_area_ha.sum()
for _, r in avo[avo.county != "OTHERS"].iterrows():
    add(r.county, "avocado", nat.loc["avocado", "production_t"] * r.harvested_area_ha / avo_total_area,
        "USDA GAIN KE2025-0001: national 2023 production x county share of harvested area", "M")

mango = pd.read_csv(RAW / "mango_county_2019.csv")
for _, r in mango.iterrows():
    add(r.county, "mango", r.production_t, "TechnoServe Mango Value Chain Analysis (2019 data)", "M")

tom = pd.read_csv(RAW / "tomato_regions_2020.csv")
for _, r in tom.iterrows():
    cs = r.counties.split(";")
    for c in cs:
        add(c, "tomato", r.production_t / len(cs),
            "TechnoServe Tomato Value Chain Analysis: regional 2020 figure split equally between its counties", "L")

fish = pd.read_csv(RAW / "fish_water_body_2023.csv").set_index("water_body")
vess = pd.read_csv(RAW / "lake_victoria_vessels_by_county.csv")
for _, r in vess.iterrows():
    add(r.county, "fish", fish.loc["Lake Victoria", "production_t"] * r.vessels / vess.vessels.sum(),
        "MoALD NAPR Table 7.3 Lake Victoria 2023 landings x county share of vessels (KMA census)", "M")
add("Turkana", "fish", fish.loc["Lake Turkana", "production_t"], "MoALD NAPR Table 7.3 Lake Turkana 2023", "M")
add("Nakuru", "fish", fish.loc["Lake Naivasha", "production_t"], "MoALD NAPR Table 7.3 Lake Naivasha 2023", "M")
add("Baringo", "fish", fish.loc["Lake Baringo", "production_t"], "MoALD NAPR Table 7.3 Lake Baringo 2023", "M")
for c in ["Kilifi", "Kwale", "Lamu", "Mombasa"]:
    add(c, "fish", fish.loc["Marine", "production_t"] / 4,
        "MoALD NAPR Table 7.3 marine 2023 split equally across four coastal counties", "L")

sup = pd.DataFrame(rows)
unknown = set(sup.county) - set(HQ.index)
assert not unknown, unknown
sup["point_id"] = "KE" + sup.county.map(CODE) + "-P1"
sup["lat"] = sup.county.map(HQ.hq_lat)
sup["lon"] = sup.county.map(HQ.hq_lon)
sup["paved_share"] = [paved(c, True) - 0.2 for c in sup.county]
sup = sup[["point_id", "county", "lon", "lat", "paved_share", "commodity", "production_t_year", "source", "confidence"]]
sup.to_csv(OUT / "supply.csv", index=False)

# ---------------------------------------------------------------- candidate sites
EXTRA = [  # name, county, lat, lon, anchor, why
    ("Karatina market", "Nyeri", -0.483, 37.128, 1, "rural wholesale market"),
    ("Githurai market", "Kiambu", -1.200, 36.910, 1, "peri-urban wholesale market"),
    ("Wanguru (Mwea)", "Kirinyaga", -0.690, 37.360, 0, "Mwea tomato basin"),
    ("Loitokitok", "Kajiado", -2.930, 37.510, 0, "tomato zone"),
    ("Taveta", "Taita Taveta", -3.400, 37.680, 0, "tomato zone"),
    ("Kitengela", "Kajiado", -1.474, 36.960, 0, "SokoFresh site"),
    ("Molo", "Nakuru", -0.250, 35.730, 0, "potato zone"),
    ("Ngusishi (Timau)", "Meru", 0.090, 37.240, 0, "idle MSEA store: rehabilitation candidate"),
    ("Ol Kalou store", "Nyandarua", -0.270, 36.380, 1, "idle MSEA store: rehabilitation candidate"),
    ("Sori Beach", "Migori", -0.850, 34.130, 0, "idle fish plant: rehabilitation candidate"),
    ("Luanda K'Otieno", "Siaya", -0.080, 34.420, 0, "public fish plant"),
    ("Mbita", "Homa Bay", -0.430, 34.210, 0, "Lake Victoria landing area"),
    ("Usenge", "Siaya", -0.070, 34.070, 0, "Lake Victoria landing area"),
    ("Kalokol", "Turkana", 3.550, 35.870, 0, "Lake Turkana landing area"),
    ("Malindi", "Kilifi", -3.220, 40.120, 0, "marine landings and mango"),
    ("Shimoni", "Kwale", -4.650, 39.380, 0, "marine landings"),
    ("Matanya", "Laikipia", 0.070, 36.980, 0, "idle milk cooler: rehabilitation candidate"),
    ("Sagana CAIP", "Kirinyaga", -0.670, 37.210, 0, "county aggregation park under construction"),
]
site_rows = []
for c, r in HQ.iterrows():
    site_rows.append({"site_id": f"KE{CODE[c]}-S1", "name": f"{r.hq_town} town", "county": c, "lat": r.hq_lat,
                      "lon": r.hq_lon, "hq": True, "anchor_offtaker": int(c in ANCHOR_COUNTIES),
                      "rationale": "county headquarters"})
n_extra = {}
for name, c, lat, lon, anchor, why in EXTRA:
    n_extra[c] = n_extra.get(c, 1) + 1
    site_rows.append({"site_id": f"KE{CODE[c]}-S{n_extra[c]}", "name": name, "county": c, "lat": lat, "lon": lon,
                      "hq": False, "anchor_offtaker": anchor, "rationale": why})
sites = pd.DataFrame(site_rows)
sites["paved_share"] = [paved(c, h) for c, h in zip(sites.county, sites.hq)]
sites["minutes_to_road"] = np.where(sites.hq, 5, 15)
sites["grid_access"] = np.where(sites.name == "Long'ech", 0, 1)
sites["outage_hours_per_day"] = [4.0 if c in LOW_GRID else 2.0 for c in sites.county]
sites["solar_kwh_per_kwp_day"] = [solar(c) for c in sites.county]
sites["security_index"] = [SECURITY_PRIOR.get(c, 0.15) for c in sites.county]
sites["flood_prone"] = 0
sites["protected"] = 0
sites["technician_hours"] = np.where(sites.hq, 1.0, 3.0)
sites["ground_truthed"] = 0
sites = sites.drop(columns="hq")
sites.to_csv(OUT / "sites.csv", index=False)

# ---------------------------------------------------------------- existing hubs
ex = pd.read_csv(RAW / "existing_assets.csv")
hubs = ex.rename(columns={})[["hub_id", "county", "lon", "lat", "capacity_t", "commodities", "p_operational",
                              "operator", "status", "confidence", "source_url"]].copy()
hubs["operational"] = (hubs.p_operational >= 0.5).astype(int)
hubs.to_csv(OUT / "existing_hubs.csv", index=False)

# ---------------------------------------------------------------- vaccines (aggregate mode, one row per county)
vc = pd.read_csv(OUT / "vaccine_county.csv")
fac = pd.DataFrame({
    "facility_id": "KE" + vc.county.map(CODE) + "-AGG",
    "county": vc.county,
    "lon": vc.county.map(HQ.hq_lon), "lat": vc.county.map(HQ.hq_lat),
    "annual_births": vc.births_scaled_est,
    "facilities_n": vc.facilities_immunising_est,
    "functional_share": FUNCTIONAL_CCE_SHARE,
    "power_hours_per_day": [6.0 if c in LOW_GRID else 20.0 for c in vc.county],
    "zero_dose_share": vc.zero_dose_share / 100.0,
})
assert fac.county.isin(HQ.index).all()
fac.to_csv(OUT / "facilities.csv", index=False)

DEPOTS = [("Kitengela national depot", "Kajiado", -1.474, 36.960), ("Nairobi regional depot", "Nairobi", -1.292, 36.822),
          ("Eldoret regional depot", "Uasin Gishu", 0.514, 35.270), ("Kakamega regional depot", "Kakamega", 0.283, 34.752),
          ("Kisumu regional depot", "Kisumu", -0.092, 34.768), ("Nyeri regional depot", "Nyeri", -0.420, 36.948),
          ("Nakuru regional depot", "Nakuru", -0.303, 36.080), ("Meru regional depot", "Meru", 0.046, 37.656),
          ("Garissa regional depot", "Garissa", -0.453, 39.646), ("Mombasa regional depot", "Mombasa", -4.044, 39.668)]
pd.DataFrame([{"centre_id": f"DEP{i:02d}", "name": n, "county": c, "lat": la, "lon": lo}
              for i, (n, c, la, lo) in enumerate(DEPOTS, 1)]).to_csv(OUT / "service_centres.csv", index=False)

print(f"supply rows {len(sup)} across {sup.county.nunique()} counties; sites {len(sites)}; hubs {len(hubs)}; "
      f"facility rows {len(fac)}")
print(sup.groupby("commodity").production_t_year.sum().round(0))
