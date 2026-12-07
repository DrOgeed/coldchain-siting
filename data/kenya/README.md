# Kenya input data (v0.2, December 2026)

Model inputs for `config/kenya.yaml`, built by `python scripts/build_kenya_inputs.py` from the sourced tables in
`raw/`. Full source links and the research behind them: `docs/research/kenya_data_review_2026-12.md` and the
`docs/research/notes_*.md` files.

## What is sourced

| File | Content | Source | Year | Confidence |
|---|---|---|---|---|
| raw/potato_county_2023.csv | Irish potato production, 29 counties | MoALD National Agriculture Production Report 2023-2024, Annex 9 | 2023 | High |
| raw/livestock_products_county_2021.csv | Milk, beef, mutton, chevon, pork, poultry by county, all 47 | Same report, Annex 27 (blank entries treated as 0) | 2021 | High |
| raw/fish_water_body_2023.csv | Fish landings by water body | Same report, Table 7.3 | 2023 | High |
| raw/lake_victoria_vessels_by_county.csv | Lake Victoria vessels by county | Kenya Maritime Authority census via The Standard | 2025 | Medium |
| raw/avocado_area_county_2023.csv | Avocado harvested area, 12 counties plus others | USDA FAS GAIN KE2025-0001 | 2023 | Medium |
| raw/mango_county_2019.csv | Mango production, Makueni, Machakos, Kilifi | TechnoServe Mango Value Chain Analysis | 2019 | Medium |
| raw/tomato_regions_2020.csv | Tomato production for two producing regions | TechnoServe Tomato Value Chain Analysis | 2020 | Low |
| raw/national_totals.csv | National totals used for allocation | as listed | 2020-2023 | High to medium |
| raw/existing_assets.csv | 39 existing private, public and donor cold assets with status, operating probability and source link | Research review, December 2026 | 2020-2026 | Low to medium |
| vaccine_county.csv | Facilities, immunisation coverage, zero-dose share, births, all 47 counties | KHFC 2023, KDHS 2022 (DHS API), 2019 census, SARA 2024/25 | 2019-2023 | High (coverage medium at county level) |

## How the model inputs are derived

- **supply.csv**: one supply point per county at the county headquarters. Avocado = national 2023 production
  x county share of harvested area (the "others" share, about 21 percent, is not allocated). Fish = Lake Victoria
  landings x county share of vessels; Lake Turkana to Turkana; Naivasha to Nakuru; Baringo to Baringo; marine
  landings split equally across Kilifi, Kwale, Lamu and Mombasa. Tomato regional totals are split equally between
  the counties named for each region. Aquaculture, rivers, dams and unallocated mango, tomato and avocado volumes are
  left out, so demand is understated where those matter.
- **sites.csv**: 47 county headquarters plus 18 named nodes (wholesale markets, producing zones, landing areas,
  and idle public facilities as rehabilitation candidates).
- **existing_hubs.csv**: assets with `p_operational`, the probability the asset actually runs. Public assets without
  a documented operator get 0.3 to 0.45, idle ones 0 to 0.1. SokoFresh units are placed one per named county; the
  rest of the 40-unit network and 25 of Savanna Circuit's 26 counties have no published locations and are not
  placed.
- **facilities.csv**: one aggregate row per county (facility counts and births), used by the vaccine module's
  aggregate mode. `functional_share` is 0.709 everywhere (Vihiga study), so county differences come from births
  and zero-dose shares.
- **service_centres.csv**: the Kitengela national depot and nine regional vaccine depots.

## Priors (no county data found; replace first)

| Field | Prior |
|---|---|
| Site outage hours | 2 h/day; 4 h/day in counties with under 25 percent household electricity access |
| Site solar yield | 5.5 highlands and west, 6.2 east and coast, 6.8 north, 7.0 Meru kWh/kWp/day |
| Security index | 0.15 default; 0.35 to 0.75 for counties with documented insecurity (no site is excluded on this prior) |
| Anchor buyer | 1 where the site hosts or is a regional wholesale market |
| Paved share | 0.8 at county HQs, 0.5 elsewhere, 0.3 lower in the north |
| Facility power hours | 20 h/day; 6 h/day in low-access counties |

## Largest gaps

1. County production of vegetables other than potato and tomato, and full county mango, tomato and avocado data
   (KNBS National Agriculture Production Report 2025 county tables; AFA-HCD validated report).
2. Sub-county supply locations (MapSPAM 2020 or KNBS ward data) to replace one point per county.
3. Locations of SokoFresh, Savanna Circuit and LVCSP milk cooler units, and utilisation of public stores.
4. Grid outage data by county and KAMIS monthly price series.
5. Capex for grid rooms and large stores in Kenya.
