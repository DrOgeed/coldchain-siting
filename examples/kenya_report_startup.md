# Cold chain hub siting report: Kenya

> **Evidence status.** Inputs combine sourced statistics with labelled priors where no Kenyan figure exists (see the config comments and the data confidence table at the end). Treat rankings and probabilities as screening results to be checked on the ground, and point values (NPV, IRR) as optimistic until operator data replace the priors.

Profile: **startup** (objective: return, discount rate 25%, horizon 8 years, grant share 20%). Money in KES millions. Run 2026-12-07T09:09:39+00:00, tool version 0.2.0, config hash f7dee68845bad3a2.

## Recommended portfolio

5 sites, net capex 64.0M, base-case NPV 65.2M, food loss avoided 806 t/year.

| Site | County | Technology | Utilisation | Break-even | NPV | IRR | Payback (y) | P(NPV>0) | P(U>U*) | Optimism gap | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| KE020-S1 | Kirinyaga | grid_store_100t | 83% | 48% | 18.1M | 50% | 3 | 68% | 68% | 19% | 0.43 |
| KE021-S1 | Murang'a | grid_store_100t | 77% | 51% | 12.2M | 42% | 3 | 60% | 60% | 10% | 0.43 |
| KE023-S1 | Turkana | solar_room_5t | 90% | 17% | 16.9M | 146% | 1 | 100% | 100% | -9% | 0.43 |
| KE032-S1 | Nakuru | grid_room_20t | 90% | 33% | 11.0M | 82% | 2 | 91% | 91% | -0% | 0.43 |
| KE019-S2 | Nyeri | grid_store_100t | 83% | 65% | 7.0M | 35% | 4 | 51% | 51% | 28% | 0.43 |


Utilisation is computed by letting users choose among hubs by distance (Huff model), not by the optimiser's flows. The optimism gap is how much throughput the optimiser assumed beyond that. P(U>U*) is the probability that utilisation clears break-even, the single most decision-relevant number.

## Warnings

- Tariff for tomato exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- Tariff for avocado exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- Tariff for mango exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- Tariff for milk exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- Tariff for fish exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- Tariff for meat exceeds the willingness-to-pay ceiling; revenue is capped at the ceiling.
- County ranking changes by 5+ places between mean-site and best-site views for: Nakuru, Meru, Kajiado, Siaya, Kilifi, Taita Taveta, Nyandarua, Kwale, Narok, Laikipia, Busia, Bungoma, Vihiga, Makueni, Lamu, Migori, Kitui, Kakamega, Machakos, West Pokot, Homa Bay, Tharaka-Nithi. Do not rank counties by averages.

## For start-ups and operators

| Site | Technology | Throughput t/yr | Weakest month | Demand turned away t | LCOC (KES/t-day) | Anchor buyer |
|---|---|---|---|---|---|---|
| KE020-S1 | grid_store_100t | 3,884 | 51% | 7,239 | 260 | 1 |
| KE021-S1 | grid_store_100t | 3,007 | 41% | 5,536 | 280 | 0 |
| KE023-S1 | solar_room_5t | 679 | 90% | 10,290 | 715 | 0 |
| KE032-S1 | grid_room_20t | 1,042 | 90% | 35,332 | 313 | 1 |
| KE019-S2 | grid_store_100t | 2,945 | 58% | 5,299 | 260 | 1 |


A weak month below 20 percent means the business needs a second commodity with a different harvest calendar, or a relocatable unit. Demand turned away means the site could take a larger room.

## County view (top 15 by best site)

| County | Viable sites | Best site | Best site NPV | Mean site NPV | Surplus in reach | Hidden hotspot |
|---|---|---|---|---|---|---|
| Kirinyaga | 3 | KE020-S1 | 30.7M | 17.7M | 100% | False |
| Murang'a | 1 | KE021-S1 | 25.5M | 25.5M | 100% | False |
| Nyeri | 2 | KE019-S2 | 22.7M | 14.9M | 100% | False |
| Turkana | 1 | KE023-S1 | 17.6M | 7.6M | 100% | False |
| Nakuru | 1 | KE032-S1 | 11.0M | 5.1M | 100% | False |
| Kisumu | 1 | KE042-S1 | 9.9M | 9.9M | 100% | False |
| Mombasa | 1 | KE001-S1 | 9.3M | 9.3M | 100% | False |
| Kisii | 1 | KE045-S1 | 9.2M | 9.2M | 100% | False |
| Meru | 1 | KE012-S1 | 8.8M | 4.1M | 100% | False |
| Kajiado | 2 | KE034-S1 | 8.8M | 2.4M | 100% | False |
| Embu | 1 | KE014-S1 | 7.9M | 7.9M | 100% | False |
| Uasin Gishu | 1 | KE027-S1 | 7.4M | 7.4M | 100% | False |
| Nyamira | 1 | KE046-S1 | 7.2M | 7.2M | 100% | False |
| Siaya | 3 | KE041-S1 | 6.9M | 3.3M | 100% | False |
| Kilifi | 1 | KE003-S1 | 6.6M | 2.2M | 100% | False |


A hidden hotspot has a negative average but at least one viable site. Ranking by averages would have missed it.

## Trade-off between return and impact

| Weight on impact (KES/t) | Annual profit | Loss avoided t/yr | Units |
|---|---|---|---|
| 0 | 29.3M | 966 | 5 |
| 11,000 | 27.2M | 1,205 | 5 |
| 1,100,000 | 26.8M | 1,229 | 5 |
| inf | 26.8M | 1,229 | 5 |


Price of impact along the frontier: KES -32,768 to 17,775 of annual profit given up per extra tonne of loss avoided.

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
