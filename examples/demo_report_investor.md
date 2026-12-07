# Cold chain hub siting report: Kenya

> **DEMO DATA.** Every figure below comes from synthetic inputs generated to exercise the model. It says nothing about real sites. Replace the inputs listed in docs/data_requests.md before using any result.

Profile: **investor** (objective: return, discount rate 20%, horizon 10 years, grant share 0%). Money in KES millions. Run 2026-12-07T05:25:30+00:00, tool version 0.1.0, config hash 9091fd9f016dd8e7.

## Recommended portfolio

27 sites, net capex 149.0M, base-case NPV 442.5M, food loss avoided 5,807 t/year.

| Site | County | Technology | Utilisation | Break-even | NPV | IRR | Payback (y) | P(NPV>0) | P(U>U*) | Optimism gap | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KE013-S1 | Tharaka-Nithi | grid_room_20t | 89% | 39% | 10.5M | 57% | 3 | 88% | 88% | 20% | 0.19 |
| KE014-S1 | Embu | grid_room_20t | 90% | 36% | 12.3M | 62% | 2 | 90% | 90% | 27% | 0.19 |
| KE014-S2 | Embu | grid_room_20t | 76% | 48% | 4.8M | 38% | 3 | 67% | 67% | 40% | 0.19 |
| KE020-S1 | Kirinyaga | grid_room_20t | 90% | 24% | 23.0M | 93% | 2 | 97% | 97% | 2% | 0.19 |
| KE020-S3 | Kirinyaga | grid_room_20t | 88% | 33% | 13.7M | 66% | 2 | 73% | 73% | 23% | 0.19 |
| KE021-S1 | Murang'a | grid_room_20t | 90% | 24% | 23.2M | 94% | 2 | 97% | 97% | 2% | 0.19 |
| KE021-S2 | Murang'a | grid_room_20t | 90% | 25% | 21.3M | 88% | 2 | 96% | 96% | 6% | 0.19 |
| KE027-S1 | Uasin Gishu | grid_room_20t | 90% | 24% | 22.7M | 92% | 2 | 98% | 98% | 3% | 0.19 |
| KE037-S1 | Kakamega | grid_room_20t | 79% | 35% | 10.4M | 56% | 3 | 92% | 92% | 31% | 0.19 |
| KE037-S3 | Kakamega | grid_room_20t | 70% | 37% | 7.3M | 47% | 3 | 87% | 87% | 34% | 0.19 |
| KE038-S1 | Vihiga | grid_room_20t | 83% | 32% | 12.9M | 64% | 2 | 97% | 97% | 35% | 0.19 |
| KE038-S2 | Vihiga | grid_room_20t | 73% | 35% | 9.1M | 52% | 3 | 90% | 90% | 36% | 0.19 |
| KE039-S2 | Bungoma | grid_room_20t | 75% | 26% | 15.4M | 71% | 2 | 99% | 99% | 32% | 0.19 |
| KE040-S1 | Busia | grid_room_20t | 70% | 24% | 16.2M | 74% | 2 | 98% | 98% | 23% | 0.19 |
| KE041-S1 | Siaya | grid_room_20t | 73% | 23% | 18.1M | 79% | 2 | 99% | 99% | 34% | 0.19 |
| KE041-S3 | Siaya | grid_room_20t | 90% | 13% | 47.7M | 159% | 1 | 100% | 100% | 5% | 0.19 |
| KE042-S1 | Kisumu | grid_room_20t | 90% | 20% | 29.0M | 110% | 2 | 100% | 100% | 15% | 0.19 |
| KE042-S3 | Kisumu | grid_room_20t | 66% | 24% | 14.3M | 68% | 2 | 99% | 99% | 37% | 0.19 |
| KE043-S1 | Homa Bay | grid_room_20t | 88% | 17% | 35.8M | 128% | 2 | 100% | 100% | 17% | 0.19 |
| KE043-S2 | Homa Bay | solar_room_5t | 90% | 32% | 9.5M | 69% | 2 | 99% | 99% | 7% | 0.19 |
| KE043-S3 | Homa Bay | solar_room_5t | 89% | 34% | 8.5M | 65% | 2 | 99% | 99% | 10% | 0.19 |
| KE044-S1 | Migori | grid_room_20t | 66% | 18% | 22.0M | 90% | 2 | 100% | 100% | 12% | 0.19 |
| KE044-S2 | Migori | solar_room_5t | 86% | 29% | 10.6M | 74% | 2 | 99% | 99% | 1% | 0.19 |
| KE044-S3 | Migori | grid_room_20t | 42% | 17% | 12.5M | 63% | 2 | 98% | 98% | 26% | 0.19 |
| KE045-S2 | Kisii | solar_room_5t | 90% | 38% | 7.4M | 60% | 3 | 98% | 98% | 12% | 0.19 |
| KE046-S1 | Nyamira | grid_room_20t | 90% | 38% | 11.3M | 59% | 3 | 92% | 92% | 15% | 0.19 |
| KE046-S3 | Nyamira | grid_room_20t | 90% | 35% | 12.8M | 64% | 2 | 73% | 73% | 13% | 0.19 |


Utilisation is computed by letting users choose among hubs by distance (Huff model), not by the optimiser's flows. The optimism gap is how much throughput the optimiser assumed beyond that. P(U>U*) is the probability that utilisation clears break-even, the single most decision-relevant number.

## Warnings

- DEMO DATA: every number in this run comes from synthetic inputs. Do not use it for decisions.
- County ranking changes by 5+ places between mean-site and best-site views for: Bungoma, Busia, West Pokot, Tana River. Do not rank counties by averages.

## For investors and lenders

Portfolio NPV P10 / P50 / P90: 127.8M / 331.6M / 543.4M; P(NPV>0) 98%. Portfolio IRR P10 / P50 / P90: 37% / 61% / 85%.

| Site | Technology | Min DSCR | LCOC (KES/t-day) |
|---|---|---|---|
| KE013-S1 | grid_room_20t | 1.79 | 321 |
| KE014-S1 | grid_room_20t | 2.01 | 319 |
| KE014-S2 | grid_room_20t | 1.08 | 369 |
| KE020-S1 | grid_room_20t | 3.35 | 318 |
| KE020-S3 | grid_room_20t | 2.18 | 324 |
| KE021-S1 | grid_room_20t | 3.38 | 318 |
| KE021-S2 | grid_room_20t | 3.13 | 318 |
| KE027-S1 | grid_room_20t | 3.31 | 318 |
| KE037-S1 | grid_room_20t | 1.78 | 357 |
| KE037-S3 | grid_room_20t | 1.40 | 396 |
| KE038-S1 | grid_room_20t | 2.09 | 343 |
| KE038-S2 | grid_room_20t | 1.62 | 382 |
| KE039-S2 | grid_room_20t | 2.40 | 374 |
| KE040-S1 | grid_room_20t | 2.50 | 399 |
| KE041-S1 | grid_room_20t | 2.74 | 382 |
| KE041-S3 | grid_room_20t | 6.42 | 318 |
| KE042-S1 | grid_room_20t | 4.10 | 318 |
| KE042-S3 | grid_room_20t | 2.26 | 417 |
| KE043-S1 | grid_room_20t | 4.95 | 323 |
| KE043-S2 | solar_room_5t | 2.35 | 745 |
| KE043-S3 | solar_room_5t | 2.18 | 756 |
| KE044-S1 | grid_room_20t | 3.22 | 420 |
| KE044-S2 | solar_room_5t | 2.57 | 778 |
| KE044-S3 | grid_room_20t | 2.03 | 640 |
| KE045-S2 | solar_room_5t | 1.97 | 745 |
| KE046-S1 | grid_room_20t | 1.89 | 318 |
| KE046-S3 | grid_room_20t | 2.07 | 318 |


Minimum DSCR below 1.2, a common lender covenant, at: KE014-S2. These need longer tenor, grace periods or more equity.

## County view (top 15 by best site)

| County | Viable sites | Best site | Best site NPV | Mean site NPV | Surplus in reach | Hidden hotspot |
|---|---|---|---|---|---|---|
| Siaya | 2 | KE041-S3 | 66.7M | 43.9M | 100% | False |
| Homa Bay | 3 | KE043-S1 | 48.5M | 24.2M | 100% | False |
| Kisumu | 2 | KE042-S1 | 39.8M | 34.2M | 100% | False |
| Kirinyaga | 3 | KE020-S1 | 34.0M | 20.2M | 100% | False |
| Bungoma | 3 | KE039-S2 | 32.6M | 15.4M | 100% | False |
| Migori | 3 | KE044-S1 | 31.8M | 24.3M | 100% | False |
| Vihiga | 3 | KE038-S1 | 29.4M | 18.9M | 100% | False |
| Murang'a | 3 | KE021-S1 | 27.3M | 20.2M | 100% | False |
| Busia | 2 | KE040-S1 | 27.2M | 14.3M | 100% | False |
| Uasin Gishu | 3 | KE027-S1 | 23.7M | 14.9M | 100% | False |
| Kakamega | 3 | KE037-S1 | 23.0M | 18.0M | 100% | False |
| Embu | 3 | KE014-S1 | 22.2M | 15.1M | 100% | False |
| Tharaka-Nithi | 3 | KE013-S2 | 18.0M | 16.7M | 100% | False |
| Nyamira | 3 | KE046-S1 | 17.7M | 12.7M | 100% | False |
| Kisii | 3 | KE045-S2 | 16.9M | 14.7M | 100% | False |


A hidden hotspot has a negative average but at least one viable site. Ranking by averages would have missed it.

## What drives the uncertainty (Sobol total-order indices)

| Input | Total effect | First order |
|---|---|---|
| surplus_mult | 0.72 | 0.71 |
| theta | 0.18 | 0.16 |
| discount_rate | 0.08 | 0.05 |
| beta_mult | 0.08 | 0.05 |
| price_mult | 0.04 | 0.01 |
| outage_mult | 0.01 | -0.00 |
| capex_mult | 0.01 | 0.01 |
| fx_depreciation | 0.00 | -0.01 |

## Robustness: how often each site is chosen across scenarios

| Site | County | Chosen in |
|---|---|---|
| KE043-S1 | Homa Bay | 100% |
| KE044-S3 | Migori | 100% |
| KE044-S2 | Migori | 100% |
| KE046-S1 | Nyamira | 100% |
| KE044-S1 | Migori | 100% |
| KE042-S3 | Kisumu | 100% |
| KE039-S2 | Bungoma | 100% |
| KE042-S1 | Kisumu | 100% |
| KE041-S3 | Siaya | 100% |
| KE020-S1 | Kirinyaga | 100% |
| KE021-S1 | Murang'a | 100% |
| KE021-S2 | Murang'a | 100% |
| KE014-S1 | Embu | 100% |
| KE038-S2 | Vihiga | 100% |
| KE038-S1 | Vihiga | 100% |

## Trade-off between return and impact

| Weight on impact (KES/t) | Annual profit | Loss avoided t/yr | Units |
|---|---|---|---|
| 0 | 152.2M | 7,194 | 27 |
| 10,000 | 147.4M | 7,575 | 31 |
| 1,000,000 | 104.5M | 8,957 | 57 |
| inf | 104.5M | 8,957 | 57 |


Price of impact along the frontier: KES 12,754 to 31,019 of annual profit given up per extra tonne of loss avoided.

## Vaccine cold chain gaps (top 10 by births at gap facilities)

| County | Facilities needing CCE | Births affected | SDD | ILR | Cost USD |
|---|---|---|---|---|---|
| Turkana | 3 | 3,364 | 3 | 0 | 18,000 |
| Garissa | 5 | 2,883 | 2 | 3 | 21,000 |
| Nakuru | 4 | 2,468 | 0 | 4 | 12,000 |
| Mandera | 5 | 2,391 | 0 | 5 | 15,000 |
| Nyandarua | 2 | 2,374 | 0 | 2 | 6,000 |
| Machakos | 4 | 2,117 | 1 | 3 | 15,000 |
| Marsabit | 4 | 1,928 | 3 | 1 | 21,000 |
| Narok | 5 | 1,907 | 4 | 1 | 27,000 |
| West Pokot | 5 | 1,904 | 2 | 3 | 21,000 |
| Baringo | 4 | 1,872 | 3 | 1 | 21,000 |


With the selected technician service centres, 84% of births are at facilities within maintenance reach. Equipment outside reach is the documented failure mode.

## Data used and confidence

| Layer | Source | Vintage | Synthetic | Score |
|---|---|---|---|---|
| production by supply point | synthetic generator | 2026 | True | 0.10 |
| candidate sites | synthetic generator | 2026 | True | 0.10 |
| existing hubs | synthetic generator | 2026 | True | 0.10 |
| county headquarters | public reference | 2026 | False | 0.90 |
| travel time | built-in distance estimator | 2026 | False | 0.30 |


---
This report is decision support. It ranks options and states their uncertainty; it does not replace site visits, offtake agreements or due diligence. Methods: docs/methods.md. Limitations: docs/model_card.md.
