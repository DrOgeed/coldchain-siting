# Assumptions register

Every parameter in `config/kenya_demo.yaml`, with its basis and how good that basis is. Demo values are priors
for testing. Values marked **elicit** must come from structured expert elicitation or operator data before use.

Evidence quality: **H** peer-reviewed or audited; **M** multilateral or government report; **L** company or press
claim; **E** placeholder to be elicited.

## Demand side

| Parameter | Demo value | Basis | Quality | Replace with |
|---|---|---|---|---|
| Marketed share by commodity | 0.6 to 0.9 | Typical smallholder marketing shares | E | KNBS household and agricultural surveys |
| Cold-responsive share | 0.4 to 0.9 | Shelf-life response by commodity | E | Elicit; commodity physiology literature |
| Adoption share | 0.05 to 0.20 | 26 percent of surveyed potato farmers in Nyandarua and Bomet had stored any potatoes the previous season, though 71 percent said they would rent storage (Food and Energy Security, 2023) | M | Operator data on users per catchment; elicit |
| Willingness to pay share theta | 0.40, Beta(4, 6) in Monte Carlo | Potato WTP of KES 1.07 to 1.16 per kg per month sits well below seasonal price gaps (same study) | M | Revealed fees from operators |
| Harvest calendars | Bimodal or peaked profiles | Kenyan long and short rains seasons | E | MoALD crop calendars; KAMIS supply volumes |
| Loss without and with cooling | Vegetables 30/10, fruit 35/12, potato 20/6, milk 15/3, fish 30/8, meat 12/3 percent | Literature ranges; fish loss varies by lake (Lake Turkana tilapia about 34 percent, Lake Victoria 2 to 4 percent per WRI Africa citing KMFRI) | L to M | Commodity and county specific loss studies |
| Prices per tonne | Vegetables 60k, fruit 40k, potato 30k, milk 50k, fish 250k, meat 500k KES | Indicative wholesale levels | E | KAMIS series by market and month |
| Capturable price spread | 0 to 10k KES per tonne | Seasonal arbitrage | E | KAMIS seasonal spreads |
| Holding days | Vegetables 4, fruit 7, potato 60, milk 1, fish 3, meat 3 | Typical use | E | Operator records |
| Tariffs per tonne-day | Vegetables 1,200, fruit 700, potato 40, milk 2,000, fish 3,000, meat 4,000 KES | SokoFresh crate fees of KES 20 to 30 a day and KES 1 to 2 per kg (BASE case study; press 2025 to 2026); potato WTP above | L to M | Operator tariff sheets |
| User volume per year | 1.5 to 5 t | Smallholder scale | E | Operator records |
| Women user share | 0.2 to 0.7 | Women dominate fish trading and indigenous vegetables | L | Gender-disaggregated operator data |

## Spatial

| Parameter | Demo value | Basis | Quality | Replace with |
|---|---|---|---|---|
| Catchment | 120 minutes | First-mile collection limits | E | Elicit by commodity (milk needs about 2 to 3 hours from milking) |
| Huff decay beta | 0.02 per minute, plus or minus 30 percent | Placeholder | E | Calibrate on observed user origins |
| Outside option utility | 1.0 | Placeholder | E | Calibrate jointly with beta |
| Capture multiplier without a buyer | 0.5 | Failure evidence: stores without offtake stand idle | E | Back-testing |
| Circuity, speeds | 1.35; 50 and 25 km/h; 1.5x rainy slowdown | Rough road factors | L | Malaria Atlas Project friction surface or OSRM; the MAP surface itself under-estimates travel time in 72 percent of validation tiles |

## Technology and energy

| Parameter | Demo value | Basis | Quality | Replace with |
|---|---|---|---|---|
| Solar room 5 t | USD 30,000; KES 300k a year opex; 10 years | 3 t walk-in rooms USD 10,000 to 40,000 (World Bank/FAO 2023); up to USD 20,000 for 3 t off-grid (Kenya NCAP); about USD 40,000 in north-east Nigeria (Takeshima et al. 2023) | M to H | Efficiency for Access Kenya cold chain market report tables; operator quotes |
| Grid room 20 t | USD 45,000; KES 600k a year | Scaled from benchmarks; 20 t collection centre KES 3.5m on grid vs 4.8m solar (World Bank/FAO deep dive) | M | Quotes |
| Hybrid room 20 t | USD 70,000 | Placeholder premium | E | Quotes |
| Store 100 t | USD 180,000 | Placeholder; government potato stores cost KES 100m each, far above this, which itself is a warning | E | Quotes |
| Milk cooler 3,000 L | USD 15,000 | Between KES 800k (1,000 L) and 2.85m (5,000 L) (World Bank/FAO 2023) | M | Quotes |
| Refrigerants | R290, R404A, R744 with GWP 3, 3922, 1 | IPCC AR4 values used under Kigali reporting | H | Keep; update leak rates from field data |
| Grid tariff | KES 25 per kWh | Approximate commercial tariff | M | Current EPRA schedule |
| Diesel | KES 60 per kWh | Approximate | L | Current pump price and genset efficiency |
| Grid emission factor | 0.10 kg CO2 per kWh | Kenya grid is mostly geothermal and hydro | M | Official grid emission factor |
| Spoilage per outage hour beyond holdover | 0.2 percent of stock | Placeholder | E | Operator records |
| Outage hours | Site-specific, scaled 0.5x to 2x in Monte Carlo | 80 percent of Kenyan firms reported outages, 3.8 a month, costing 4.3 percent of sales (World Bank Enterprise Survey 2018) | M | Kenya Power reliability by feeder |
| Minimum solar yield for solar-only rooms | 3.0 kWh per kWp per day | Engineering rule of thumb | L | Supplier design rules |

## Finance

| Parameter | Demo value | Basis | Quality | Replace with |
|---|---|---|---|---|
| Investor discount rate | 20 percent | Local-currency SME debt costs 12 to 25 percent a year (World Bank AUS0003487, 2023) | M | Investor's own hurdle |
| Start-up rate | 25 percent | Early-stage equity | E | Investor's own hurdle |
| DFI rate | 10 percent | Utility-scale solar WACC in Kenya 8.5 to 9 percent, held down by concessional debt (IEA) | M | DFI's own |
| Government rate | 8 percent | Social discount rate placeholder | E | National Treasury guidance |
| Grant shares | 0, 20, 30, 50 percent | Profile illustrations | E | Programme terms |
| FX rate | KES 129 per USD | Approximate | M | Central Bank of Kenya |
| FX depreciation | 4 percent a year, 0 to 10 percent in Monte Carlo | Historical range | M | Scenario choice |
| Ramp-up | 50 and 75 percent of steady volume in years 1 and 2 | Observed slow fill of new hubs | L | Operator records |
| Debt for DSCR | 60 percent at 18 percent over 5 years | SME loan terms | M | Lender term sheet |
| Viability buffer | 0 to 15 percent | Prudence | E | Investment committee policy |

## Vaccine module

| Parameter | Demo value | Basis | Quality |
|---|---|---|---|
| ILR power threshold | 8 hours a day | Gavi CCEOP Technology Guide (2023) | H |
| SDD and ILR cost | USD 6,000 and 3,000 including installation | Indicative | E |
| Service travel limit | 240 minutes | Placeholder | E |
| Maximum service centres | 10 | Placeholder | E |

## Soft criteria weights

Equity 0.35, food insecurity 0.30, climate vulnerability 0.20, women's participation 0.15. These are
**placeholders, not elicited.** See `docs/governance.md` for how weights must be registered.
