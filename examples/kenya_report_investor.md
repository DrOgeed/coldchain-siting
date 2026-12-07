# Cold chain hub siting report: Kenya

> **Evidence status.** Inputs combine sourced statistics with labelled priors where no Kenyan figure exists (see the config comments and the data confidence table at the end). Treat rankings and probabilities as screening results to be checked on the ground, and point values (NPV, IRR) as optimistic until operator data replace the priors.

Profile: **investor** (objective: return, discount rate 18%, horizon 10 years, grant share 0%). Money in KES millions. Run 2026-12-07T09:09:21+00:00, tool version 0.2.0, config hash f7dee68845bad3a2.

## Recommended portfolio

28 sites, net capex 143.7M, base-case NPV 234.1M, food loss avoided 1,484 t/year.

| Site | County | Technology | Utilisation | Break-even | NPV | IRR | Payback (y) | P(NPV>0) | P(U>U*) | Optimism gap | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KE001-S1 | Mombasa | grid_room_20t | 38% | 18% | 10.1M | 51% | 3 | 80% | 80% | 13% | 0.43 |
| KE002-S1 | Kwale | solar_room_3t | 85% | 33% | 6.3M | 64% | 2 | 88% | 88% | 0% | 0.43 |
| KE003-S1 | Kilifi | solar_room_3t | 90% | 35% | 6.1M | 63% | 2 | 88% | 88% | -7% | 0.43 |
| KE006-S1 | Taita Taveta | grid_room_20t | 90% | 43% | 9.4M | 49% | 3 | 82% | 82% | -3% | 0.43 |
| KE012-S1 | Meru | grid_room_20t | 90% | 36% | 12.7M | 59% | 3 | 90% | 90% | 0% | 0.43 |
| KE014-S1 | Embu | grid_room_20t | 76% | 47% | 5.2M | 36% | 3 | 64% | 64% | 27% | 0.43 |
| KE018-S1 | Nyandarua | grid_room_20t | 90% | 71% | 2.3M | 27% | 4 | 46% | 46% | 29% | 0.43 |
| KE019-S1 | Nyeri | grid_room_20t | 90% | 49% | 7.3M | 43% | 3 | 73% | 73% | 11% | 0.43 |
| KE020-S1 | Kirinyaga | grid_store_100t | 72% | 51% | 13.6M | 30% | 4 | 57% | 57% | 33% | 0.43 |
| KE021-S1 | Murang'a | grid_room_20t | 90% | 40% | 10.9M | 54% | 3 | 86% | 86% | 5% | 0.43 |
| KE023-S1 | Turkana | solar_room_5t | 90% | 17% | 23.8M | 120% | 2 | 100% | 100% | -9% | 0.43 |
| KE027-S1 | Uasin Gishu | grid_room_20t | 90% | 40% | 10.6M | 53% | 3 | 83% | 83% | 0% | 0.43 |
| KE032-S1 | Nakuru | grid_room_20t | 90% | 33% | 14.6M | 64% | 2 | 90% | 90% | 1% | 0.43 |
| KE033-S1 | Narok | solar_room_3t | 90% | 31% | 7.4M | 71% | 2 | 90% | 90% | -27% | 0.43 |
| KE034-S1 | Kajiado | grid_room_20t | 90% | 36% | 12.7M | 59% | 3 | 88% | 88% | -3% | 0.43 |
| KE037-S1 | Kakamega | solar_room_3t | 90% | 64% | 1.6M | 31% | 4 | 56% | 56% | 20% | 0.43 |
| KE038-S1 | Vihiga | solar_room_3t | 70% | 52% | 1.3M | 30% | 4 | 48% | 48% | 33% | 0.43 |
| KE039-S1 | Bungoma | solar_room_3t | 90% | 43% | 4.3M | 51% | 3 | 80% | 80% | -8% | 0.43 |
| KE040-S1 | Busia | solar_room_3t | 74% | 32% | 5.2M | 57% | 3 | 86% | 86% | -13% | 0.43 |
| KE041-S1 | Siaya | solar_room_3t | 90% | 33% | 6.7M | 66% | 2 | 90% | 90% | -1% | 0.43 |
| KE042-S1 | Kisumu | solar_room_3t | 88% | 23% | 11.1M | 93% | 2 | 98% | 98% | 6% | 0.43 |
| KE044-S1 | Migori | solar_room_3t | 70% | 34% | 4.2M | 50% | 3 | 76% | 76% | -18% | 0.43 |
| KE045-S1 | Kisii | grid_room_20t | 88% | 36% | 12.5M | 58% | 3 | 90% | 90% | 2% | 0.43 |
| KE046-S1 | Nyamira | grid_room_20t | 86% | 43% | 8.5M | 47% | 3 | 79% | 79% | 2% | 0.43 |
| KE019-S2 | Nyeri | grid_room_20t | 90% | 40% | 10.5M | 52% | 3 | 86% | 86% | 9% | 0.43 |
| KE020-S2 | Kirinyaga | grid_room_20t | 79% | 50% | 5.0M | 36% | 3 | 64% | 64% | 26% | 0.43 |
| KE041-S2 | Siaya | solar_room_3t | 41% | 32% | 1.0M | 27% | 4 | 42% | 42% | 31% | 0.43 |
| KE020-S3 | Kirinyaga | grid_room_20t | 89% | 42% | 9.4M | 49% | 3 | 81% | 81% | 6% | 0.43 |


Utilisation is computed by letting users choose among hubs by distance (Huff model), not by the optimiser's flows. The optimism gap is how much throughput the optimiser assumed beyond that. P(U>U*) is the probability that utilisation clears break-even, the single most decision-relevant number.

## Warnings

- Tariff for tomato exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- Tariff for avocado exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- Tariff for mango exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- Tariff for milk exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- Tariff for fish exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- Tariff for meat exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- 1 of 29 units chosen by the optimiser were dropped because they fall below break-even utilisation once users choose hubs by distance: KE018-S2 (grid_room_20t). The original selection is in optimiser_selection.csv.
- County ranking changes by 5+ places between mean-site and best-site views for: Nakuru, Meru, Kajiado, Siaya, Kilifi, Taita Taveta, Nyandarua, Kwale, Narok, Laikipia, Busia, Bungoma, Vihiga, Makueni, Lamu, Migori, Kitui, Machakos, Kakamega, West Pokot, Homa Bay, Tharaka-Nithi. Do not rank counties by averages.
- NPV is positive in fewer than half of scenarios for: KE018-S1 grid_room_20t (46%), KE038-S1 solar_room_3t (48%), KE041-S2 solar_room_3t (42%).

## For investors and lenders

Portfolio NPV P10 / P50 / P90: -46.7M / 159.9M / 361.5M; P(NPV>0) 82%. Portfolio IRR P10 / P50 / P90: 11% / 38% / 61%.

| Site | Technology | Min DSCR | LCOC (KES/t-day) |
|---|---|---|---|
| KE001-S1 | grid_room_20t | 1.62 | 662 |
| KE002-S1 | solar_room_3t | 2.16 | 875 |
| KE003-S1 | solar_room_3t | 2.11 | 831 |
| KE006-S1 | grid_room_20t | 1.54 | 304 |
| KE012-S1 | grid_room_20t | 1.92 | 304 |
| KE014-S1 | grid_room_20t | 1.05 | 353 |
| KE018-S1 | grid_room_20t | 0.71 | 304 |
| KE019-S1 | grid_room_20t | 1.29 | 304 |
| KE020-S1 | grid_store_100t | 0.81 | 281 |
| KE021-S1 | grid_room_20t | 1.71 | 304 |
| KE023-S1 | solar_room_5t | 4.73 | 711 |
| KE027-S1 | grid_room_20t | 1.68 | 304 |
| KE032-S1 | grid_room_20t | 2.14 | 304 |
| KE033-S1 | solar_room_3t | 2.46 | 831 |
| KE034-S1 | grid_room_20t | 1.92 | 304 |
| KE037-S1 | solar_room_3t | 0.92 | 831 |
| KE038-S1 | solar_room_3t | 0.86 | 1,061 |
| KE039-S1 | solar_room_3t | 1.64 | 831 |
| KE040-S1 | solar_room_3t | 1.88 | 1,006 |
| KE041-S1 | solar_room_3t | 2.26 | 833 |
| KE042-S1 | solar_room_3t | 3.44 | 849 |
| KE044-S1 | solar_room_3t | 1.60 | 1,061 |
| KE045-S1 | grid_room_20t | 1.90 | 309 |
| KE046-S1 | grid_room_20t | 1.44 | 318 |
| KE019-S2 | grid_room_20t | 1.66 | 304 |
| KE020-S2 | grid_room_20t | 1.03 | 341 |
| KE041-S2 | solar_room_3t | 0.78 | 1,846 |
| KE020-S3 | grid_room_20t | 1.54 | 307 |


Minimum DSCR below 1.2, a common lender covenant, at: KE014-S1, KE018-S1, KE020-S1, KE037-S1, KE038-S1, KE020-S2, KE041-S2. These need longer tenor, grace periods or more equity.

## County view (top 15 by best site)

| County | Viable sites | Best site | Best site NPV | Mean site NPV | Surplus in reach | Hidden hotspot |
|---|---|---|---|---|---|---|
| Kirinyaga | 3 | KE020-S1 | 44.6M | 26.0M | 100% | False |
| Murang'a | 1 | KE021-S1 | 37.4M | 37.4M | 100% | False |
| Nyeri | 2 | KE019-S2 | 33.4M | 21.8M | 100% | False |
| Turkana | 1 | KE023-S1 | 25.0M | 10.9M | 100% | False |
| Nakuru | 1 | KE032-S1 | 15.8M | 7.4M | 100% | False |
| Kisumu | 1 | KE042-S1 | 14.0M | 14.0M | 100% | False |
| Kisii | 1 | KE045-S1 | 13.9M | 13.9M | 100% | False |
| Mombasa | 1 | KE001-S1 | 13.5M | 13.5M | 100% | False |
| Meru | 1 | KE012-S1 | 12.8M | 5.9M | 100% | False |
| Kajiado | 2 | KE034-S1 | 12.7M | 3.6M | 100% | False |
| Embu | 1 | KE014-S1 | 11.5M | 11.5M | 100% | False |
| Uasin Gishu | 1 | KE027-S1 | 10.7M | 10.7M | 100% | False |
| Nyamira | 1 | KE046-S1 | 10.4M | 10.4M | 100% | False |
| Siaya | 3 | KE041-S1 | 9.8M | 4.7M | 100% | False |
| Kilifi | 1 | KE003-S1 | 9.6M | 3.3M | 100% | False |


A hidden hotspot has a negative average but at least one viable site. Ranking by averages would have missed it.

## Trade-off between return and impact

| Weight on impact (KES/t) | Annual profit | Loss avoided t/yr | Units |
|---|---|---|---|
| 0 | 66.6M | 1,730 | 29 |
| 11,000 | 65.2M | 1,918 | 32 |
| inf | 32.7M | 2,774 | 60 |
| 1,100,000 | 32.7M | 2,774 | 60 |


Price of impact along the frontier: KES -32,768 to 37,876 of annual profit given up per extra tonne of loss avoided.

## Vaccine cold chain gaps (top 10 by births at gap facilities)

| County | Facilities needing CCE | Births affected | SDD | ILR | Cost USD |
|---|---|---|---|---|---|
| Nairobi | 235 | 44,947 | 0 | 235 | 822,948 |
| Kiambu | 123 | 23,327 | 0 | 123 | 431,844 |
| Nakuru | 116 | 21,363 | 0 | 116 | 406,382 |
| Kakamega | 69 | 16,641 | 0 | 69 | 242,403 |
| Bungoma | 52 | 15,877 | 0 | 52 | 181,293 |
| Kilifi | 79 | 14,964 | 0 | 79 | 274,995 |
| Narok | 38 | 12,849 | 0 | 38 | 134,442 |
| Meru | 88 | 12,331 | 0 | 88 | 308,606 |
| Mombasa | 71 | 11,898 | 0 | 71 | 248,514 |
| Migori | 62 | 11,729 | 0 | 62 | 216,941 |


With the selected technician service centres, 82% of births are at facilities within maintenance reach. Equipment outside reach is the documented failure mode.

## Data used and confidence

| Layer | Source | Vintage | Synthetic | Score |
|---|---|---|---|---|
| potato production by county | MoALD NAPR 2023-2024 Annex 9 | 2023 | False | 0.69 |
| milk and meat production by county | MoALD NAPR 2023-2024 Annex 27 | 2021 | False | 0.54 |
| avocado production by county | USDA GAIN KE2025-0001 area shares x national total | 2023 | False | 0.43 |
| mango and tomato production by county | TechnoServe value chain analyses (partial counties) | 2020 | False | 0.26 |
| fish landings by county | MoALD NAPR Table 7.3 allocated by KMA vessel shares | 2023 | False | 0.43 |
| existing cold assets | research review Dec 2026 (39 assets with sources) | 2026 | False | 0.45 |
| candidate sites | county HQs plus named markets and public assets | 2026 | False | 0.50 |
| site energy and security attributes | priors from census electrification and solar bands | 2026 | False | 0.30 |
| travel time | built-in distance estimator | 2026 | False | 0.30 |
| vaccine county data | KHFC 2023 | 2023 | False | 0.60 |


---
This report is decision support. It ranks options and states their uncertainty; it does not replace site visits, offtake agreements or due diligence. Methods: docs/methods.md. Limitations: docs/model_card.md.
