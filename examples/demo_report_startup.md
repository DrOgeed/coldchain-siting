# Cold chain hub siting report: Kenya

> **DEMO DATA.** Every figure below comes from synthetic inputs generated to exercise the model. It says nothing about real sites. Replace the inputs listed in docs/data_requests.md before using any result.

Profile: **startup** (objective: return, discount rate 25%, horizon 8 years, grant share 20%). Money in KES millions. Run 2026-12-07T05:26:29+00:00, tool version 0.1.0, config hash 9091fd9f016dd8e7.

## Recommended portfolio

5 sites, net capex 51.1M, base-case NPV 153.9M, food loss avoided 2,518 t/year.

| Site | County | Technology | Utilisation | Break-even | NPV | IRR | Payback (y) | P(NPV>0) | P(U>U*) | Optimism gap | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KE020-S1 | Kirinyaga | grid_store_100t | 81% | 39% | 26.4M | 61% | 3 | 86% | 86% | 0% | 0.19 |
| KE041-S1 | Siaya | grid_room_20t | 84% | 20% | 19.9M | 122% | 2 | 100% | 100% | 15% | 0.19 |
| KE041-S3 | Siaya | grid_store_100t | 52% | 19% | 42.6M | 80% | 2 | 99% | 99% | 12% | 0.19 |
| KE042-S1 | Kisumu | grid_room_20t | 90% | 16% | 28.4M | 158% | 1 | 100% | 100% | 3% | 0.19 |
| KE043-S1 | Homa Bay | grid_room_20t | 90% | 13% | 36.7M | 192% | 1 | 100% | 100% | 1% | 0.19 |


Utilisation is computed by letting users choose among hubs by distance (Huff model), not by the optimiser's flows. The optimism gap is how much throughput the optimiser assumed beyond that. P(U>U*) is the probability that utilisation clears break-even, the single most decision-relevant number.

## Warnings

- DEMO DATA: every number in this run comes from synthetic inputs. Do not use it for decisions.
- County ranking changes by 5+ places between mean-site and best-site views for: Bungoma, Busia, West Pokot, Tana River. Do not rank counties by averages.

## For start-ups and operators

| Site | Technology | Throughput t/yr | Weakest month | Demand turned away t | LCOC (KES/t-day) | Anchor buyer |
|---|---|---|---|---|---|---|
| KE020-S1 | grid_store_100t | 3,772 | 56% | 4,062 | 265 | 1 |
| KE041-S1 | grid_room_20t | 1,344 | 63% | 775 | 332 | 0 |
| KE041-S3 | grid_store_100t | 3,490 | 33% | 2,078 | 401 | 1 |
| KE042-S1 | grid_room_20t | 1,769 | 90% | 2,649 | 312 | 1 |
| KE043-S1 | grid_room_20t | 1,954 | 90% | 1,182 | 312 | 1 |


A weak month below 20 percent means the business needs a second commodity with a different harvest calendar, or a relocatable unit. Demand turned away means the site could take a larger room.

## County view (top 15 by best site)

| County | Viable sites | Best site | Best site NPV | Mean site NPV | Surplus in reach | Hidden hotspot |
|---|---|---|---|---|---|---|
| Siaya | 2 | KE041-S3 | 51.6M | 33.9M | 100% | False |
| Homa Bay | 3 | KE043-S1 | 37.3M | 18.7M | 100% | False |
| Kisumu | 2 | KE042-S1 | 30.6M | 26.4M | 100% | False |
| Kirinyaga | 3 | KE020-S1 | 26.4M | 15.7M | 100% | False |
| Bungoma | 3 | KE039-S2 | 25.2M | 11.9M | 100% | False |
| Migori | 3 | KE044-S1 | 24.5M | 18.8M | 100% | False |
| Vihiga | 3 | KE038-S1 | 22.7M | 14.6M | 100% | False |
| Murang'a | 3 | KE021-S1 | 21.3M | 15.7M | 100% | False |
| Busia | 2 | KE040-S1 | 21.0M | 11.1M | 100% | False |
| Uasin Gishu | 3 | KE027-S1 | 18.3M | 11.5M | 100% | False |
| Kakamega | 3 | KE037-S1 | 17.8M | 13.9M | 100% | False |
| Embu | 3 | KE014-S1 | 17.1M | 11.7M | 100% | False |
| Tharaka-Nithi | 3 | KE013-S2 | 13.9M | 12.9M | 100% | False |
| Nyamira | 3 | KE046-S1 | 13.7M | 9.9M | 100% | False |
| Kisii | 3 | KE045-S2 | 13.1M | 11.4M | 100% | False |


A hidden hotspot has a negative average but at least one viable site. Ranking by averages would have missed it.

## Trade-off between return and impact

| Weight on impact (KES/t) | Annual profit | Loss avoided t/yr | Units |
|---|---|---|---|
| 0 | 52.3M | 2,680 | 5 |
| 10,000 | 51.4M | 3,015 | 5 |
| 1,000,000 | 43.0M | 3,308 | 5 |
| inf | 43.0M | 3,308 | 5 |


Price of impact along the frontier: KES 2,743 to 28,606 of annual profit given up per extra tonne of loss avoided.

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
