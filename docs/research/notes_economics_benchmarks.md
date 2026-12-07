# Economics of cold storage and cooling in Kenya and comparable SSA markets: parameter benchmarks for a cold chain siting model

Conventions used throughout:
- Conversion rate for late 2026: **KES 130 / USD**. Basis: the shilling crossed KES 130/USD in late November 2026 ([Kenyans.co.ke, Nov 2026](https://www.kenyans.co.ke/news/129539-kenyan-shilling-crosses-ksh130-against-us-dollar-amid-growing-pressure); [Kenya Times, 20 Nov 2026](https://thekenyatimes.com/business/kenyan-shilling-hits-ksh130-against-us-dollar-for-first-time-in-7-months/)). CBK's rate was 129.62 on 17 Sep 2026 ([CBK Weekly Bulletin, 18 Sep 2026](https://www.centralbank.go.ke/uploads/weekly_bulletin/1596007887_Weekly%20CBK%20Bulletin%2018%20September%202026_260918_161546.pdf)). Most figures from before 2024 were reported at about KES 100/USD (E4A 2023 uses "KES 50 (~US$0.5)"). So converting old USD capex at 130 also inflates it for later shilling depreciation. Converted KES values are labelled "@130".
- Evidence quality tags: peer-reviewed / donor (incl. think tank, multilateral, CGIAR discussion paper) / company / press / regulator.
- "E4A 2023" = Efficiency for Access Coalition (PManifold & Intellecap for CLASP), *Assessment of the Cold Chain Market in Kenya*, March 2023, 51 pp. I read it in full, including the annexes on fruit and vegetables (FFV), dairy, meat and fish. The URL in the brief (storage.googleapis.com/e4a-website-assets/...) now returns "NoSuchBucket". The live copy is at https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf.

---

## Q1. What do the core donor, think-tank and academic sources report on technology costs, energy use, lifetime and holdover?

### Takeaway
The best-documented price band for solar walk-in cold rooms in Kenya is **US$11,000-30,000 for a 2-4 t / 10-11 m³ room** (KES 1-3 M at 2022 rates; about KES 1.4-3.9 M @130). Two operator case studies sit inside the band: FreshBox sells at US$11.5-12.3k and Tree_Sea.mals at KES 3.8 M for 4 t of meat. The World Bank/ESMAP gives US$10-30k for units under 5 t in SSA, and also US$30-50k per 10 m³ fully installed. In Nigeria, ColdHubs/IFPRI rooms cost about US$40k for 3 t. Measured energy data is thin: FreshBox reports 2-4 kWh/day for 2-4 t, about 1 kWh per tonne-day. I found no Kenya-sourced capex or energy figures for grid 10-30 t rooms, 50-200 t stores, bulk milk coolers (per unit) or ice makers. Those remain gaps.

### Cited Findings
**Solar walk-in cold rooms (2-5 t)**
- A 2-3 t walk-in cold room (10-11 m³) costs US$11,000-30,000, depending on sophistication, customisation and location. Such rooms are often donated to cooperatives or installed in government facilities, [E4A 2023, p.22](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Food-safety-compliant cold rooms of 2-4 t cost at least KES 1-3 million (US$11,000-30,000), [E4A 2023, p.30](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- FreshBox case study (Kenya, registered 2018, 27+ units in East Africa and Somalia):
  - Production cost US$8,200; selling price US$11,480-12,300 depending on install location.
  - 2-4 t of FFV; 0-10 °C; 2.2×2×2.5 m (11 m³); DC 12/24 V.
  - Energy 2-4 kWh/day; 1,000-1,500 W of PV.
  - Uses phase change material (PCM)/thermal storage; PAYG-capable.
  - Source: [E4A 2023, p.25](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Tree_Sea.mals case study (Kenya, meat):
  - Production cost KES 3.3 M (~US$33,000); selling price KES 3.8 M (~US$38,000).
  - 4 t of meat; 0-5 °C; 6×2×2 m (24 m³); 240 V AC output.
  - Power 3.5 kW; 4.7 kW of PV.
  - Product range: 10 ft "Nanos", 20 ft "Minis", 40 ft "Mega".
  - Source: [E4A 2023, p.27](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- The standard aggregation-level cold room is a 40 ft container (12 × 2.4 × 2.4 m) at 0-10 °C, [E4A 2023, Annex p.40](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Import duty can reach about 40% of the manufacturing cost of a cold room (Ecozen interview). Taxes and duties are "close to 40% of the production cost", [E4A 2023, pp.31-32](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Walk-in cold rooms need 3,000-10,000 Wp (minimum about 1,500 Wp). They cost about US$10,000-30,000 in SSA, including import, transport, taxes and installation. ESMAP Table 3.2 lists walk-in rooms under 5 t at US$10,000-30,000 (suppliers: Ecozen, FreshBox, InspiraFarms, SelfChill), [World Bank/ESMAP & SEforALL, *Sustainable Cooling in Off-Grid Rural Areas*, 2024](https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf)
- Elsewhere the same report says installed investment "typically grow[s] to approximately US$30,000-50,000 per 10 cubic meters" in SSA, and that even small 10 m² walk-in rooms "typically cost over US$30,000" (citing Efficiency for Access 2021a). This is internally inconsistent with the US$10-30k band, [World Bank/ESMAP 2024](https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf)
- A 5 t solar cold storage unit costs about US$30,000 (general figure in a SokoFresh story, Sep 2025), [Carbon Trust TEA](https://tea.carbontrust.com/transformations/people/reducing-post-harvest-losses-for-smallholder-farmers-through-accessible-cold-storage)
- ColdHubs-type solar cold rooms in NE Nigeria:
  - Maximum capacity 3 t; typical cost about US$40,000 per unit.
  - Operating/variable costs about US$150/month (US$142-162/month in Table 1). These cover remote monitoring, 3 operators, security guards, land rent and panel cleaning.
  - Source: [Takeshima et al., IFPRI DP 02047, Oct 2021](https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content); 4 °C setpoint and US$40,000/unit repeated in [Takeshima et al., IFPRI DP 2409, Mar 2026](https://cgspace.cgiar.org/server/api/core/bitstreams/0312b8b2-bf1b-47fa-befa-651cd916f547/content)
- ColdHubs facilities generate about 5.5 kW of solar to hold 5 °C (U4E 2021 via ESMAP), [World Bank/ESMAP 2024](https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf)
- In Rwanda (April, rainy season) 1 kWp of PV delivers about 3.33 kWh/day. In a worked example for a solar cold store, the panels produced 21.7 kWh/day against 120 kWh/day needed, [WUR, Mainstreaming cold chains for agriculture in Rwanda](https://edepot.wur.nl/550965)

**Stand-alone fridges, freezers, coolers and ice**
- Off-grid DC refrigerators and freezers cost US$600-2,700 (<200 L), US$1,200-3,500 (200-400 L) and US$1,240-3,800 (>400 L), [World Bank/ESMAP 2024, Table 3.2](https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf)
- Fish cooling equipment for smallholder fishers "could cost anywhere from US$880 to 2,750". Fishers earn about US$5.5/day, [E4A 2023, Annex p.48](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- A solar ice maker (Save the Food / ISAAC) makes up to 50 kg of ice on a sunny day, enough to chill up to 100 kg of milk, [E4A 2023, p.18](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)

**Lifetime, refrigerant, holdover**
- Kenya's immunisation policy requires replacing vaccine refrigerators after 10 years. Fridges need ≥4 h holdover and freezers ≥17 h, and equipment must be CFC-free. E4A proposes these as a model for agriculture, [E4A 2023, Table 5](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Panasonic panels keep at least 90%/80% of initial capacity after 12/25 years. IFPRI also asserts that inverters and batteries are "equally long-lasting", [Takeshima et al. 2021](https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content)
- Investors face a risk that assets become obsolete before payback. A shortage of after-sales technicians shortens equipment life, [E4A 2023, p.30](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Under the Kigali Amendment, Kenya must cut HFC consumption by more than 80% by 2047, [E4A 2023, p.29](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Second-hand imported equipment performs poorly on temperature control and holdover, [E4A 2023, p.31](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)

**Large stores**
- The ARCH Cold Chain Solutions East Africa Fund announced US$70 M (July 2020) for temperature-controlled warehouses in Kenya, with a 15,000 m² flagship at Tatu City, [E4A 2023, p.30](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- JKIA offers pay-per-use cold facilities (−18 °C to 2 °C) for exporters. Third-party cold logistics (3PL) operators include Big Cold and SSL/Alpha Group, [E4A 2023, pp.13, 23](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)

### CSV: technology parameters
```csv
parameter,technology_or_commodity,value_low,value_central,value_high,unit,year,geography,evidence_quality,source_url,notes
capex_unit,solar_walkin_2-5t,11000,20000,30000,USD per unit,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"2-3 t / 10-11 m3; KES 1-3 M at ~100/USD; @130 = KES 1.43-3.9 M; central is midpoint (inference)"
capex_unit,solar_walkin_2-5t,11480,11900,12300,USD per unit,2022,Kenya,company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"FreshBox selling price, 2-4 t, 11 m3; production cost USD 8,200; @130 = KES 1.49-1.60 M"
capex_unit,solar_walkin_2-5t,3300000,3800000,3800000,KES per unit,2022,Kenya,company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Tree_Sea.mals 4 t meat chiller, 24 m3, 4.7 kWp; low = production cost, central/high = selling price"
capex_unit,solar_walkin_2-5t,10000,20000,30000,USD per unit,2024,SSA,donor,https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf,"ESMAP Table 3.2, <5 t incl. solar and storage; same report also gives USD 30-50k per 10 m3 installed"
capex_unit,solar_walkin_2-5t,30000,30000,30000,USD per unit,2025,Kenya,donor,https://tea.carbontrust.com/transformations/people/reducing-post-harvest-losses-for-smallholder-farmers-through-accessible-cold-storage,"5 t solar unit, generic figure; @130 = KES 3.9 M"
capex_unit,solar_walkin_2-5t,40000,40000,40000,USD per unit,2021,Nigeria (fallback),donor,https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content,"ColdHubs-type 3 t solar room, 4 C; @130 = KES 5.2 M"
capex_per_tonne,solar_walkin_2-5t,2900,4500,6200,USD per tonne capacity,2022,Kenya,company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Derived: FreshBox USD 11,480-12,300 / 2-4 t; Tree_Sea.mals KES 3.8M/4 t = KES 0.95 M/t (~USD 9,500/t at 100) is higher, meat 0-5 C"
fixed_opex,solar_walkin_2-5t,1700,1800,1950,USD per year,2021,Nigeria (fallback),donor,https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content,"USD 142-162/month x12: monitoring, 3 operators, guards, land rent, panel cleaning; ~4.5% of capex/yr; @130 = KES 221-253k/yr"
energy_use,solar_walkin_2-5t,0.5,1.0,2.0,kWh per tonne-day,2022,Kenya,company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Derived from FreshBox 2-4 kWh/day for 2-4 t at 0-10 C with PCM; manufacturer claim, not metered"
energy_use,solar_walkin_2-5t,3.9,3.9,6.1,kWh per tonne-day,2022,Kenya / Nigeria,company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Inference from PV sizing x 3.33 kWh/kWp-day (WUR Rwanda): Tree_Sea.mals 4.7 kWp/4 t meat; ColdHubs 5.5 kW/3 t (ESMAP). PV oversizing makes this an upper bound"
pv_size,solar_walkin_2-5t,1.0,3.0,10.0,kWp per unit,2024,SSA,donor,https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf,"Walk-in rooms minimum 1.5 kWp, typically 3-10 kWp; FreshBox 1-1.5 kWp"
holdover,solar_walkin_2-5t,4,NA,NA,hours,2013,Kenya,regulator,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Only benchmark found: vaccine-fridge minimum 4 h (freezers 17 h); no measured agri cold room holdover"
lifetime,solar_walkin_2-5t,10,NA,25,years,2021,Kenya / Nigeria,donor,https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content,"10 = Kenya vaccine fridge replacement rule (E4A); 25 = PV >80% output (IFPRI); battery life not sourced"
import_tax_share,all_imported_cold_rooms,NA,40,40,% of production cost,2022,Kenya,company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Ecozen interview; solar components VAT-exempt since July 2021 but applied inconsistently by KRA"
capex_unit,standalone_DC_fridge_freezer,600,2000,3800,USD per unit,2024,SSA,donor,https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf,"<200 L USD 600-2,700; 200-400 L USD 1,200-3,500; >400 L USD 1,240-3,800"
capex_unit,fish_cooler_box_smallholder,880,NA,2750,USD per unit,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Equipment for small-scale fishers"
output,solar_ice_maker,NA,50,50,kg ice per sunny day,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"ISAAC/Save the Food; chills up to 100 kg milk; no capex found"
capex_programme,large_cold_store_50-200t,NA,70000000,NA,USD programme,2020,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"ARCH Cold Chain Solutions fund, multiple warehouses, 15,000 m2 flagship (Tatu City); not usable per tonne"
capex_unit,grid_coldroom_10-30t,NA,NA,NA,NA,NA,Kenya,NA,NA,"GAP: no sourced figure found"
capex_unit,hybrid_coldroom,NA,NA,NA,NA,NA,Kenya,NA,NA,"GAP"
capex_unit,mobile_container_unit,NA,NA,NA,NA,NA,Kenya,NA,NA,"GAP: 40 ft container is the standard aggregation form (E4A) but unpriced; Tree_Sea.mals 10/20/40 ft range unpriced except 4 t unit"
refrigerant,all,NA,NA,NA,NA,NA,Kenya,NA,NA,"GAP: no technology-specific refrigerant data; Kigali >80% HFC cut by 2047 applies"
```

### Inferences
- A central solar walk-in value of **US$12-20k for 3 t** (about KES 1.6-2.6 M @130) fits FreshBox and the E4A band. Use **US$30-40k for 5 t** or for meat/fish rooms (0-5 °C, larger PV), based on Tree_Sea.mals, Carbon Trust and ColdHubs.
- Fixed opex for a staffed CaaS site is about **4-5% of capex per year**, dominated by labour, security and land (IFPRI's Nigeria cost structure). An owner-operated cooperative room would be cheaper.
- The roughly 1 kWh per tonne-day for PCM solar rooms is a manufacturer figure. For grid rooms the model should use a distinct, higher assumption. None was sourced, so it should be flagged as an engineering assumption rather than a benchmark.

### Gaps
- No Kenyan sourced capex, opex or energy for **grid 10-30 t rooms**, **hybrid rooms**, **50-200 t cold stores**, **container/mobile units**, or **ice makers** (capex). The CLASP "Key cold chain infrastructure markets Nigeria Kenya" and Carbon Trust TEA technical pages could not be fetched (tool limit hit). Likewise the World Bank/FAO 2023 agro-logistics report (not located), the GIZ WE4F cold room brochure, and the E4A low-carbon cold room blueprint.
- The GCCA Kenya Cold Chain Assessment (2018) was read. It contains no cost or tariff tables, only qualitative findings on outages and backup-generator dependence, [GCCA 2018](https://www.gcca.org/system/files/Kenya%20Cold%20Chain%20Assessment%20final%20report%202%2016%2018.pdf)
- No measured holdover hours for agricultural cold rooms, and no refrigerant inventory by technology.

---

## Q2. What tariffs, holding days, losses, adoption shares and willingness to pay apply per commodity?

### Takeaway
Observed first-mile tariffs in Kenya cluster at about **KES 1-2 per kg per day** for FFV. SokoFresh charges KES 1/kg flat or KES 2/kg/day. The 2023 E4A shorthand is "KES 50 per 30 kg crate". Meat CaaS is about **KES 10/kg/day** (Tree_Sea.mals). ColdHubs in Nigeria charges **NGN 100 per 20 kg crate per day**. Measured potato willingness to pay is far lower: **KES 96-104 per 90 kg bag per month**, about KES 0.04/kg/day. Losses without cooling are 19-56% for fruit and potato and about 30-34% for fish. Cooling cuts losses by 5-9 percentage points in rigorous studies (Duke, IFPRI) and to as low as 2% in operator claims (SokoFresh). Adoption of paid cold storage is very low. Only 26% of potato farmers store at all, more than 85% of dairy farmers lack refrigeration, and 4% of fish landing sites have cold rooms.

### Cited Findings
**Tariffs (CaaS)**
- Farmers pay about KES 50 (~US$0.5) per crate stored at the first mile, with each crate carrying about 30 kg. "Usually about US$0.5 per crate" is the price point at which margins are negligible, [E4A 2023, pp.23, 30](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- FreshBox initially charged "KES 70 cents (US$0.007) per crate per day". It found per-use billing hard to enforce and is moving to fixed monthly rentals: up to US$300/month for 0.5 t (~20 crates), US$450 for 1.5 t (~50 crates) and US$550 for 3 t (~100 crates), [E4A 2023, p.25](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Tree_Sea.mals charges KES 10 (~US$0.1) per kg per day for communal meat refrigeration at Burma market, Nairobi, [E4A 2023, p.27](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- SokoFresh charges a flat 1 shilling per piece or kg, matching informal aggregation prices. Its model assumes 10 months of use per year; crops are French beans, mango and avocado, [BASE](https://energy-base.org/news/sokofresh-first-mile-cold-storage-as-a-service/)
- SokoFresh's farmer-centric model charges KES 2 per kg per day plus a success fee on linked sales. Storage is at 4-13 °C and 85-95% RH, [People Daily](https://peopledaily.digital/business/cold-rooms-save-farmers-from-post-harvest-loss)
- SokoFresh revenue per cold storage is about US$8,800/yr from a flat daily rental fee plus about US$15,000/yr from per-kg-per-day fees. E4A presents the two as combined streams, [E4A 2023, p.23](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf). PFAN presents the same numbers as two alternative models (flat monthly vs per-kg), [PFAN](https://pfan.net/?p=4593)
- ColdHubs charges NGN 100 (~US$0.28 in 2021) per crate (~20 kg) per day, [Takeshima et al. 2021](https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content). Older reporting gives US$0.50/crate/day, [IFPRI blog 2018](https://www.ifpri.org/blog/coldhubs-addressing-crucial-problem-food-loss-nigeria-solar-powered-refrigeration)

**Willingness to pay (WTP)**
- Potato, Nyandarua and Bomet, 502 households (double-bounded contingent valuation):
  - WTP is KES 104 per 90 kg bag per month for Shangi (shelf life about 1 month) and KES 96.4 for Unica. That is about KES 1.07-1.16 per kg per month.
  - 70.7% were willing to rent cold storage, but only 26% stored potatoes in the previous season.
  - Seasonal price gaps (2014-2019) exceeded WTP.
  - Source: [Ateka & Mbeche, *Food and Energy Security* 12(2), 2023, doi:10.1002/fes3.439](https://doaj.org/article/7f0654cb35284b2e9c5e3e8d797a81d3)
- Chilled milk minimum farmgate price is KES 35/L vs KES 33/L unchilled (2021 Dairy Regulations), a KES 2/L premium. It is enforced only in the formal channel, about 20% of marketed milk, [E4A 2023, Annex p.44](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Lake Turkana fisherfolk WTP experiment: prices of KES 130, 400, 1,000 and 2,600 per month over 5 years for community interventions that improve recovery from climate shocks. Mean WTP was KES 1,529/month for a 30% recovery improvement. This is not a cold-storage tariff and should be used only as an upper-bound indicator of ability to pay, [Duke Energy Access Project, Dec 2025](https://energyaccess.duke.edu/wp-content/uploads/2025/12/evaluating-adaptation-benefits-cold-storage-market-connectivity-kenyan-fisherfolk-lake-turkana.pdf)
- Butchers' losses without cooling cut their revenue three-fold: meat sells at KES 100/kg instead of KES 300/kg, [E4A 2023, p.27](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)

**Post-harvest loss without and with cooling**
- About 40% of food produced in Kenya is wasted from farm gate to table, [E4A 2023, p.7](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Reported loss rates by commodity (E4A 2023, pp.15, 43-46):
  - FFV: about 50% lost at farmgate (SSA estimate).
  - Milk: 2% annually post-milking, and 7% at production, mainly evening milk. Post-milking losses are about 95 M litres a year.
  - Meat: up to 50% lost post-slaughter, of which up to 14% is attributed to lack of cold chain.
  - Source: [E4A 2023](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Food loss and waste ranges (WRI/Mbeche et al. 2025):
  - Maize 20-36%; potato 19-22%; mango 17-56%; avocado 15-35%, at 35% for domestic vs 15% for export; banana 7-11%.
  - Lake Turkana fish: 34%.
  - Potato losses fall below 15.5% (quantity) and 8.5% (quality) in improved stores, including cold rooms (Stathers et al. 2020).
  - Source: [WRI Africa, *Food loss and waste in maize, potato, fresh fruits, and fish value chains in Kenya*, 2025](https://africa.wri.org/sites/default/files/2025-09/food-loss-and-waste-in-maize-potato-fresh-fruits-and-fish-value-chains-in-kenya.pdf)
- About 6% of marketed milk is lost annually, roughly 175 M litres worth KES 7.9 bn (2024 production 5.3 bn L), [The Star, 24 Jul 2025](https://www.the-star.co.ke/news/2025-07-24-state-rolls-out-sh145bn-milk-coolers-project-to-boost-dairy-sector)
- Fish post-harvest losses at Lake Turkana are about 30% (Kimani et al. 2018). Keep IT Cool (KIC) cold chain access cut post-harvest losses as a share of harvest by **5.5-6.3 percentage points** (treatment × endline coefficients −0.0555 to −0.0632, significant in fixed-effects specifications) and did not change catch. Baseline 2023, endline Oct 2024, [Duke Energy Access Project, Dec 2025](https://energyaccess.duke.edu/wp-content/uploads/2025/12/evaluating-adaptation-benefits-cold-storage-market-connectivity-kenyan-fisherfolk-lake-turkana.pdf)
- In Nigeria, horticulture market agents lose 9.6% of commodities at baseline. Cold storage use cut the value share of loss by 9 pp for stored items and 6 pp across all items. It raised sales revenue and volume by up to 65%, [Takeshima et al., IFPRI DP 2409, 2026](https://cgspace.cgiar.org/server/api/core/bitstreams/0312b8b2-bf1b-47fa-befa-651cd916f547/content). The earlier round found a 4.7 pp reduction across all items, [Takeshima et al. 2021](https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content)
- SokoFresh says it cut post-harvest loss to "as low as 2%", against 30-40% common in Kenyan horticulture. Farmer income rose about 20% on average; 14,500+ farmers onboarded since 2020, [Carbon Trust TEA, Sep 2025](https://tea.carbontrust.com/transformations/people/reducing-post-harvest-losses-for-smallholder-farmers-through-accessible-cold-storage)

**Holding days / shelf life**
- Fish keeps 10-15 days at 0 °C, but only a few hours in hot weather unchilled. GIZ cold rooms of up to 5 t at Lake Victoria keep fish fresh 2-3 days, [E4A 2023, Annex pp.47-48](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Kenya Meat Commission (KMC) chills carcasses at 0-2 °C for 5-7 days of ageing. The hot-meat chain sells within 1-2 days of slaughter, [E4A 2023, Annex p.46](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Milk must be cooled to 4-7 °C within 2 hours of milking (2018 regulations; relaxed for raw milk in 2021). Bulk milk coolers (BMCs) reach 4 °C within 2-3 h, [E4A 2023, pp.20, 28](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- ColdHubs extends produce shelf life "from 2 to 21 days", [IFPRI blog 2018](https://www.ifpri.org/blog/coldhubs-addressing-crucial-problem-food-loss-nigeria-solar-powered-refrigeration)
- E4A's market model assumes export produce sits one day in a packhouse before export, [E4A 2023, p.13](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)

**Adoption / market structure**
- 96% of FFV is grown for local consumption and only 4% exported. Over 99% of meat is consumed domestically. About 50% of milk is consumed on farm; of the rest, about 80% is sold informally and raw, and cooperatives handle about 13% of total milk, [E4A 2023](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Over 85% of Kenya's 800,000+ dairy farmers lack refrigerated storage, [E4A 2023, Annex p.43](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Meat retailers: 57.9% have deep freezers, 24.2% refrigerators, 10.7% display chillers and 2.2% cold rooms. 17-23% of consumers think chilled meat loses freshness (Kenya Markets Trust survey), [E4A 2023, Annex p.46](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Of 557 fish landing sites, only 25 (4%) have cold rooms and only two of those can be used for storage. 13% have ice and 20% have electricity, [WRI 2025](https://africa.wri.org/sites/default/files/2025-09/food-loss-and-waste-in-maize-potato-fresh-fruits-and-fish-value-chains-in-kenya.pdf)
- GOGLA estimates about 12% of SSA smallholders (0.89 of 7.4 M cold-storage-dependent farmers) could afford cold storage services, at an average facility capital cost of US$332 per farmer, [World Bank/ESMAP 2024](https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf)

### CSV: commodity parameters
```csv
parameter,technology_or_commodity,value_low,value_central,value_high,unit,year,geography,evidence_quality,source_url,notes
tariff,vegetables,1,1.5,2,KES per kg per day,2021-2022,Kenya,company,https://peopledaily.digital/business/cold-rooms-save-farmers-from-post-harvest-loss,"SokoFresh KES 2/kg/day farmer model (People Daily); BASE reports flat KES 1/kg; central is midpoint (inference)"
tariff,fruit_avocado_mango,1,1.5,2,KES per kg per day,2021-2022,Kenya,company,https://energy-base.org/news/sokofresh-first-mile-cold-storage-as-a-service/,"SokoFresh crops are mango, avocado, French beans; BASE KES 1/kg flat may be per storage event, not per day"
tariff,vegetables,NA,50,NA,KES per 30 kg crate,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"E4A first-mile figure; period not specified; = KES 1.7/kg; @130 = USD 0.38"
tariff,vegetables,0.25,0.25,0.5,USD per 20 kg crate per day,2018-2021,Nigeria (fallback),donor,https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content,"ColdHubs NGN 100/crate/day (~USD 0.28 in 2021); USD 0.50 in 2018 blog; = USD 0.014-0.025/kg/day; @130 = KES 1.6-3.3/kg/day"
tariff_monthly_rental,vegetables,300,450,550,USD per unit-month,2021,Kenya,company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"FreshBox fixed rental: 0.5 t / 1.5 t / 3 t units"
tariff,meat,NA,10,NA,KES per kg per day,2022,Kenya (Nairobi),company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Tree_Sea.mals communal chilling, Burma market"
wtp,potatoes,96.4,100,104,KES per 90 kg bag per month,2023,Kenya (Nyandarua/Bomet),peer-reviewed,https://doaj.org/article/7f0654cb35284b2e9c5e3e8d797a81d3,"Unica 96.4, Shangi 104; = KES 1.07-1.16/kg/month = ~KES 0.036-0.039/kg/day"
adoption,potatoes,26,26,70.7,% of farmers,2023,Kenya,peer-reviewed,https://doaj.org/article/7f0654cb35284b2e9c5e3e8d797a81d3,"26% stored at all last season (any storage); 70.7% stated willing to rent cold storage"
premium_chilled,milk,NA,2,NA,KES per litre,2021,Kenya,regulator,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Min farmgate KES 35 chilled vs 33 unchilled; enforced only in formal ~20% of market"
adoption,milk,NA,15,NA,% of dairy farmers with refrigerated storage access,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,">85% lack access (inverse); coops handle ~13% of milk"
adoption,fish,NA,4,13,% of landing sites with cold rooms (ice),2021,Kenya,donor,https://africa.wri.org/sites/default/files/2025-09/food-loss-and-waste-in-maize-potato-fresh-fruits-and-fish-value-chains-in-kenya.pdf,"25 of 557 have cold rooms (2 usable); 13% have ice"
adoption,meat,NA,2.2,NA,% of retailers with cold rooms,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"57.9% deep freezers; Kenya Markets Trust survey"
adoption_affordable,all_FFV_smallholders,NA,12,NA,% of smallholders able to afford CaaS,2022,SSA,donor,https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf,"GOGLA estimate, capex USD 332/farmer"
loss_no_cooling,vegetables,30,40,50,% of harvest,2022-2025,Kenya,donor,https://tea.carbontrust.com/transformations/people/reducing-post-harvest-losses-for-smallholder-farmers-through-accessible-cold-storage,"30-40% common horticulture (Carbon Trust/SokoFresh); 50% farmgate SSA (E4A)"
loss_no_cooling,fruit_mango,17,35,56,% of harvest,2025,Kenya,donor,https://africa.wri.org/sites/default/files/2025-09/food-loss-and-waste-in-maize-potato-fresh-fruits-and-fish-value-chains-in-kenya.pdf,"WRI review range; central = rough midpoint (inference)"
loss_no_cooling,fruit_avocado,15,25,35,% of harvest,2025,Kenya,donor,https://africa.wri.org/sites/default/files/2025-09/food-loss-and-waste-in-maize-potato-fresh-fruits-and-fish-value-chains-in-kenya.pdf,"35% domestic vs 15% export chains"
loss_no_cooling,potatoes,19,20,22,% of harvest,2025,Kenya,donor,https://africa.wri.org/sites/default/files/2025-09/food-loss-and-waste-in-maize-potato-fresh-fruits-and-fish-value-chains-in-kenya.pdf,""
loss_with_cooling,potatoes,NA,NA,15.5,% quantity loss,2020,Kenya/SSA,peer-reviewed,https://africa.wri.org/sites/default/files/2025-09/food-loss-and-waste-in-maize-potato-fresh-fruits-and-fish-value-chains-in-kenya.pdf,"Stathers et al. 2020 via WRI: <15.5% quantity and <8.5% quality in improved stores incl. cold rooms"
loss_with_cooling,vegetables_fruit,2,NA,NA,% of harvest,2025,Kenya,company,https://tea.carbontrust.com/transformations/people/reducing-post-harvest-losses-for-smallholder-farmers-through-accessible-cold-storage,"SokoFresh claim 'as low as 2%'"
loss_reduction_pp,vegetables,4.7,6,9,percentage points of value lost,2021-2026,Nigeria (fallback),donor,https://cgspace.cgiar.org/server/api/core/bitstreams/0312b8b2-bf1b-47fa-befa-651cd916f547/content,"IFPRI PSM: 9 pp for cold-stored items, 6 pp all items (2026); 4.7 pp (2021); baseline loss 9.6%"
loss_no_cooling,milk,2,6,7,% of production / marketed milk,2022-2025,Kenya,donor,https://www.the-star.co.ke/news/2025-07-24-state-rolls-out-sh145bn-milk-coolers-project-to-boost-dairy-sector,"6% of marketed (State Dept 2025); 7% at production (evening milk) and 2% post-milking (E4A)"
loss_no_cooling,fish,30,32,34,% of harvest,2018-2025,Kenya (L. Turkana),peer-reviewed,https://energyaccess.duke.edu/wp-content/uploads/2025/12/evaluating-adaptation-benefits-cold-storage-market-connectivity-kenyan-fisherfolk-lake-turkana.pdf,"30% Kimani et al. 2018 (via Duke); 34% WRI 2025"
loss_reduction_pp,fish,5.5,6,6.3,percentage points of harvest,2023-2024,Kenya (L. Turkana),donor,https://energyaccess.duke.edu/wp-content/uploads/2025/12/evaluating-adaptation-benefits-cold-storage-market-connectivity-kenyan-fisherfolk-lake-turkana.pdf,"Keep IT Cool DiD; significant in FE specs, not with village-clustered SE"
loss_no_cooling,meat,14,14,50,% post-slaughter,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Up to 50% total; up to 14% attributed to lack of cold chain"
holding_days,fish,2,3,15,days,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"GIZ L. Victoria rooms 2-3 days; 10-15 days possible at 0 C"
holding_days,meat,1,2,7,days,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Hot chain 1-2 d; KMC ageing 5-7 d"
holding_days,vegetables,2,NA,21,days,2018,Nigeria (fallback),donor,https://www.ifpri.org/blog/coldhubs-addressing-crucial-problem-food-loss-nigeria-solar-powered-refrigeration,"Shelf-life extension claim, not observed average dwell"
holding_days,potatoes,NA,30,NA,days,2023,Kenya,peer-reviewed,https://doaj.org/article/7f0654cb35284b2e9c5e3e8d797a81d3,"WTP elicited per month; Shangi shelf life ~1 month"
holding_days,milk,NA,1,NA,days,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Inference: cooled within 2 h and collected daily; no explicit dwell figure"
holding_days,fruit_avocado_mango,NA,NA,NA,days,NA,Kenya,NA,NA,"GAP: no observed dwell found; storage 4-13 C, 85-95% RH (SokoFresh)"
```

### Inferences
- Tariff bands imply a big gap between operator prices (KES 1-2/kg/day) and potato WTP (about KES 0.04/kg/day). At KES 1.5/kg/day, a month of storage costs about KES 45/kg, far above potato WTP and above most seasonal price gaps. So the model should treat potatoes as monthly-tariff, low-WTP storage and FFV/avocado/mango as short-dwell, high-turnover storage.
- The SokoFresh revenue of US$8.8-15k per unit-year, against about US$30k capex for 5 t, implies a simple payback of about 2-3.5 years before opex. This is consistent with the IFPRI estimate (below) only if utilisation is high.
- Use "loss with cooling = loss without cooling minus 5-9 pp" as the conservative causal estimate (Duke, IFPRI). Reserve the 2% operator claims for an optimistic scenario.

### Gaps
- No observed holding days for avocado or mango in Kenyan CaaS rooms. No Kenyan tariffs for milk cooling per litre at cooperative BMCs (see Q3). No WTP studies for FFV or fish cold storage in Kenya other than the potato study.
- The FreshBox "KES 70 cents per crate per day" figure is likely garbled in the source: it is far below every other tariff. Do not use it.

---

## Q3. What are the economics of milk coolers: prices, cooling charges, chilled premium, energy?

### Takeaway
The 2025 national programme (KES 1.45 bn for 230 BMCs, 475,000 L/day total) implies an average of about **KES 6.3 M per installed cooler of about 2,000 L/day**. Solar pre-chilling as a service charges about **US$0.05/L** (Savanna Circuit). The regulated chilled premium is only **KES 2/L** and is unenforced in the informal 80% of the market. Electricity is **20-40% of a milk chiller's total expense**. No per-model price list for 500/1,000/3,000/5,000 L coolers and no measured kWh/L for Kenya were found.

### Cited Findings
- The State Department rolled out 230 bulk milk coolers across 40 counties (KES 1.45 bn), adding 475,000 L/day of chilling capacity (July 2025), [The Star, 24 Jul 2025](https://www.the-star.co.ke/news/2025-07-24-state-rolls-out-sh145bn-milk-coolers-project-to-boost-dairy-sector)
- An earlier government programme (US$22 M) had bought more than 180 coolers of 3,000 L by 2020, but only about 80 were installed because of missing electricity and water. In 2015 there were about 500 operational milk coolers in Kenya, [E4A 2023, Annex p.43](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Brookside invested KES 112 M in raw milk cooling tanks of 5,000 L and 10,000 L; the number of tanks was not disclosed, [The Standard](https://www.standardmedia.co.ke/sports/amp/business/article/2001523429/brookside-invests-sh112m-in-cooling-tanks-to-reduce-post-harvest-milk-losses)
- Electricity is 20-40% of the total expense of a milk chiller. Processing-level chillers are about 2,500 L and mostly grid-reliant. Portable 50 L chillers exist for smallholders and 200 L cooling tanks for transport, [E4A 2023, pp.13, 44](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- In Tharaka Nithi, a county-built solar milk cooling facility (2015) was transferred to the farmers' association, which deducts 10% of farmers' earnings for maintenance, [E4A 2023, Annex p.43](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Savanna Circuit MaziwaPlus pre-chiller:
  - Units: 140 L (motorbike), 1 t (tricycle), 10 t (truck).
  - 15 W solar panel; battery gives up to 36 h at 5 °C.
  - Charges US$0.05 per litre chilled and delivered, plus a US$150/month platform fee per cooperative. The page also mentions a 10% per-litre commission, so the fee basis is inconsistent.
  - Source: [MIT Solve](https://solve.mit.edu/solutions/7582)
- Chilled milk minimum farmgate price is KES 35/L vs KES 33/L unchilled (2021). Smallholders produce 7-9 L/day, [E4A 2023](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Biogas milk chiller (SimGas): cools 35 → 7 °C in 3.5 h for 2-10-cow farmers. The company went bankrupt in 2018, [E4A 2023, p.18](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Fallback, Ethiopia: SNV/EnDev solar milk cooling charges a 1 Birr per litre cooling fee, [SNV, *Milking the sun*](https://www.snv.org/assets/downloads/f/191310/x/d342df9c9c/milking-the-sun-a-case-study.pdf)

### CSV: milk technology parameters
```csv
parameter,technology_or_commodity,value_low,value_central,value_high,unit,year,geography,evidence_quality,source_url,notes
capex_unit_installed,bulk_milk_cooler_500-5000L,NA,6300000,NA,KES per cooler,2025,Kenya,press,https://www.the-star.co.ke/news/2025-07-24-state-rolls-out-sh145bn-milk-coolers-project-to-boost-dairy-sector,"Derived: KES 1.45 bn / 230 units; avg capacity 475,000/230 = ~2,065 L/day; likely includes installation/accessories; ~KES 3,050 per L/day capacity; @130 = USD 48k"
capacity_typical,bulk_milk_cooler_500-5000L,2500,3000,10000,litres,2020-2025,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Govt coolers 3,000 L; processor chillers 2,500 L; Brookside 5,000/10,000 L tanks"
energy_cost_share,bulk_milk_cooler_500-5000L,20,30,40,% of total operating expense,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Electricity share of milk chiller total expense"
fixed_opex,bulk_milk_cooler_500-5000L,NA,10,NA,% of farmer milk earnings,2015,Kenya (Tharaka Nithi),donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Maintenance levy at a county-donated solar cooling plant"
cooling_charge,solar_milk_prechiller,NA,0.05,NA,USD per litre,2020-2023,Kenya,company,https://solve.mit.edu/solutions/7582,"Savanna Circuit chilled+delivered; @130 = KES 6.5/L; plus USD 150/month per coop"
holdover,solar_milk_prechiller,NA,36,NA,hours at 5 C,2020-2023,Kenya,company,https://solve.mit.edu/solutions/7582,"Battery backup; 15 W PV"
premium_chilled,milk,NA,2,NA,KES per litre,2021,Kenya,regulator,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Weakly enforced"
cooling_time,bulk_milk_cooler_500-5000L,2,2.5,3,hours to 4 C,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,""
installation_rate,bulk_milk_cooler_500-5000L,NA,44,NA,% of procured coolers installed,2020,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"~80 of 180 installed (lack of power/water)"
energy_use,bulk_milk_cooler_500-5000L,NA,NA,NA,kWh per litre,NA,Kenya,NA,NA,"GAP: no Kenyan measured value found"
capex_unit,bulk_milk_cooler_by_size_500/1000/3000/5000L,NA,NA,NA,KES,NA,Kenya,NA,NA,"GAP: no model-specific price list found"
```

### Inferences
- At KES 2/L premium and a cooling charge of about KES 6.5/L (pre-chiller), farmers only gain from cooling where it unlocks the formal market or cuts losses (6-7%). This matches the E4A finding that coolers sit idle in informal milksheds. A siting model should weight BMC demand by the formal/cooperative milk share, not by total milk.
- At the median 2025 BMC (~2,000 L, KES 6.3 M), capex is about KES 3,000 per L/day. This is plausible but includes programme overheads, so it is an upper-side public-procurement cost.

### Gaps
- Retail prices for 500, 1,000, 3,000 and 5,000 L BMCs from Kenyan suppliers. A measured kWh/L figure. Cooling fees per litre charged by cooperatives (anecdotally a deduction from the farmgate price; not sourced).

---

## Q4. What is the observed evidence on utilisation and failure?

### Takeaway
The only rigorous utilisation measurement found is IFPRI's NE Nigeria ColdHubs evaluation: **53% average** occupancy of 7 solar rooms (March 2021), ranging **15-89%** across markets and counting horticulture only. In Kenya the evidence is of idle public assets: only about 80 of 180 procured coolers installed, only 1 of 5 government coastal fish cold rooms operating regularly, and only 2 of 25 landing-site cold rooms usable. I could not verify the "Rwanda 19% average utilisation" figure. In the IFPRI table, 19% is the occupancy of one Nigerian market's cold room, so the figure may be a mis-citation.

### Cited Findings
- Seven ColdHubs rooms (3 t each) stored about 11 t of horticultural produce on an average day, 53% of maximum capacity. Per-market utilisation on horticulture alone was 89%, 19%, 43%, 15% and so on. Actual occupancy is higher because meat and drinks are also stored, [Takeshima et al. 2021, Appendix B, Table 17](https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content)
- IFPRI notes cold storage has "often failed in Africa south of Sahara due to underutilization (Odoli et al. 2019; Behuria 2018)". Behuria 2018 is a paper on Rwandan policy failure, [Takeshima et al. 2021](https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content)
- Rwanda's grid and solar cold stores "are few and far between, and experience low operational and utilization rates". Causes are unreliable operation, cost concerns, limited access and unfamiliarity. Rwanda's perishable losses are about 40% per year, [World Bank/ESMAP 2024, Appendix A](https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf)
- Rwanda has 43 cold storage facilities totalling about 2,154 t (NAEB 2022); many hold 10 t or less. Vendors cite high operating costs and low customer traffic. No utilisation percentage is reported, [AllAfrica/New Times, Mar 2025](https://allafrica.com/stories/202503130061.html)
- In Kenya, about 80 of 180 government coolers were installed by 2020. Of the government fish cold rooms at Vanga, Shimoni, Malindi, Mombasa and Lamu, only Mombasa operates regularly because of power cuts. Not all first-mile cold rooms are used, because of missing water and drainage. Seasonality of rain-fed produce leaves assets idle part of the year, [E4A 2023](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Of 25 landing-site cold rooms, only 2 can be used for storage, [WRI 2025](https://africa.wri.org/sites/default/files/2025-09/food-loss-and-waste-in-maize-potato-fresh-fruits-and-fish-value-chains-in-kenya.pdf)
- CaaS operators report high non-performing assets from contract enforcement. FreshBox abandoned per-crate daily billing for monthly rental. SimGas closed in 2018 over working capital and lack of product financing, [E4A 2023](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- ACTS stakeholder workshop (Kenya cold chain diagnostic validation): "Most CCI is incomplete or not being fully utilized". It flags idle installed infrastructure and calls to optimise utilisation before installing more, [ACTS workshop proceedings](https://acts-net.org/wp-content/uploads/Cold_Chain_Stakeholders_Workshop_Proceedings.pdf)
- Operator planning assumptions: SokoFresh assumes 10 months of use per year, [BASE](https://energy-base.org/news/sokofresh-first-mile-cold-storage-as-a-service/). IFPRI's viability calculation conservatively assumes benefits accrue 6 months per year, [Takeshima et al. 2021](https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content)

### CSV: utilisation parameters
```csv
parameter,technology_or_commodity,value_low,value_central,value_high,unit,year,geography,evidence_quality,source_url,notes
utilisation_observed,solar_walkin_2-5t,15,53,89,% of capacity occupied (avg day),2021,Nigeria (fallback),donor,https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content,"7 ColdHubs rooms, horticulture only; one market at 19%"
active_months,solar_walkin_2-5t,6,8,10,months per year,2021-2022,Kenya / Nigeria,company,https://energy-base.org/news/sokofresh-first-mile-cold-storage-as-a-service/,"10 = SokoFresh business assumption; 6 = IFPRI conservative; central = inference"
operational_rate,public_fish_coldrooms,NA,20,NA,% of facilities operating regularly,2022,Kenya (coast),donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"1 of 5 (Mombasa only)"
operational_rate,landing_site_coldrooms,NA,8,NA,% usable for storage,2021,Kenya,donor,https://africa.wri.org/sites/default/files/2025-09/food-loss-and-waste-in-maize-potato-fresh-fruits-and-fish-value-chains-in-kenya.pdf,"2 of 25"
installation_rate,public_bulk_milk_coolers,NA,44,NA,% installed of procured,2020,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"80 of 180"
utilisation_rampup,all,NA,NA,NA,NA,NA,Kenya,NA,NA,"GAP: no time-series ramp-up data found"
utilisation_observed,rwanda_coldrooms,NA,NA,NA,%,NA,Rwanda,NA,NA,"UNVERIFIED: '19% average' not found; only qualitative 'low utilization' (ESMAP 2024)"
```

### Inferences
- For private CaaS rooms with market linkage, use a **central utilisation of 50%** of capacity-days, with low 20% and high 85%, consistent with IFPRI's distribution. For donor or county assets without an operator model, use a **20-45% "operational" haircut** before applying utilisation (Kenyan installation and operation rates of 20-44%).
- The model should require water, drainage and reliable power as siting constraints. Absence of these is the main documented cause of idle Kenyan public assets.

### Gaps
- No Kenyan operator self-reported utilisation. No ramp-up curves. The Rwanda 19% figure could not be traced to a primary source.

---

## Q5. What are current Kenya energy prices and the grid emission factor?

### Takeaway
All-in small-commercial grid electricity is about **KES 26-31/kWh** (April 2023 end-user rates incl. pass-throughs; EPRA highlights). The October 2026 pass-throughs are **fuel energy cost charge (FCC) KES 3.22 + forex fluctuation charge (FERFA) KES 0.87 + Water Resources Authority (WRA) levy KES 0.0134/kWh**, on top of base rates and the REP levy (5%), EPRA levy (KES 0.03) and VAT (16%). **Diesel is KES 227.76/L** in Nairobi (15 Nov-14 Dec 2026). The CDM standardised baseline gives a **combined margin of 0.317 tCO2/MWh** (OM 0.500, BM 0.135; 2017-19 data, validity expired Dec 2023).

### Cited Findings
- April 2023 approved end-user bills per kWh (incl. pass-throughs at the time):
  - Small commercial: 0-30 kWh 21.16; 30-100 kWh 26.22; >100 kWh 30.80.
  - Commercial and industrial: CI1 27.62, CI2 23.29, CI3 23.35, CI4 22.39, CI5 21.47.
  - Domestic >100 kWh: 31.75.
  - Source: [EPRA tariff highlights, Mar 2023](https://www.hubzmedia.africa/wp-content/uploads/2023/03/Key-Highlights-of-the-Electricity-Tariffs-as-Appro_230325_172117.pdf)
- KPLC's multi-year base-rate *proposal* for Jul-2025 was: SC >30 kWh KES 19.86; SC time-of-use 9.93; CI1 15.29 (+ KES 1,100/kVA demand charge); CI2 14.02 (+700/kVA). These are proposed, not confirmed approved, rates, [KPLC abridged tariff application, EPRA, 2023](https://www.epra.go.ke/wp-content/uploads/2023/01/ABRIDGED-KPLC-TARIFF-2023.pdf)
- Approved domestic base rates as of Sep 2025: KES 12.23 (<30 kWh), 16.45 (31-100), 19.20 (>100). Levies and pass-throughs (Sep 2025):
  - VAT 16%.
  - FCC KES 3.60/kWh.
  - FERFA KES 0.8067/kWh.
  - EPRA levy KES 0.03/kWh.
  - WRA levy KES 0.0134/kWh.
  - REP levy 5% of the cost of units.
  - Inflation adjustment every six months.
  - Source: [Kenyans.co.ke, 23 Sep 2025](https://www.kenyans.co.ke/news/116469-explainer-7-taxes-and-levies-kplc-electricity-bill)
- October 2026: FCC KES 3.22/kWh, FERFA KES 0.87/kWh, WRA levy KES 0.0134/kWh (about KES 4.10 combined), [AllAfrica, 12 Oct 2026](https://allafrica.com/stories/202610120033.html)
- Nairobi pump prices for 15 Nov-14 Dec 2026: diesel KES 227.76/L, super petrol 226.96, kerosene 219.87, [Kenyans.co.ke, 14 Nov 2026](https://kenyans.co.ke/news/129383-epra-maintains-fuel-prices-unchanged-super-petrol-retail-ksh22696)
- Kenya grid emission factor (CDM ASB0050-2020):
  - OM 0.4999, BM 0.1350, CM 0.3174 tCO2/MWh. CM is 0.4087 for wind/solar projects.
  - Data vintage 2017-2019; valid 29 Dec 2020-28 Dec 2023.
  - Source: [UNFCCC CDM ASB0050-2020](https://cdm.unfccc.int/sunsetcms/storage/contents/stored-file-20201230125121808/ASB0050-2020_PSB0055.pdf)
- SEforALL's Kenya net-zero scenario projects a 2050 grid factor of −0.07 gCO2/kWh, negative because of biomass with carbon capture. This is a scenario, not a current value, [SEforALL Kenya Cooling Report, Nov 2024](https://seforall.org/system/files/2024-11/SEforALL-Kenya-Cooling-Report-Final-webversion.pdf)
- Daily outages and surges force backup generators and raise repair costs for Kenyan cold stores, [GCCA Kenya Cold Chain Assessment, 2018](https://www.gcca.org/system/files/Kenya%20Cold%20Chain%20Assessment%20final%20report%202%2016%2018.pdf)

### CSV: energy parameters
```csv
parameter,technology_or_commodity,value_low,value_central,value_high,unit,year,geography,evidence_quality,source_url,notes
electricity_price_allin,grid_small_commercial,26.22,29,30.80,KES per kWh,2023 (central 2026 inference),Kenya,regulator,https://www.hubzmedia.africa/wp-content/uploads/2023/03/Key-Highlights-of-the-Electricity-Tariffs-as-Appro_230325_172117.pdf,"Low/high = Apr 2023 SC 30-100 and >100 kWh end-user rates; central = inference: (19.86 base + 3.22 FCC + 0.87 FERFA + 0.04 levies + 5% REP) x 1.16 VAT ≈ 29"
electricity_price_allin,grid_commercial_CI1,22,24,27.62,KES per kWh,2023 (central 2026 inference),Kenya,regulator,https://www.hubzmedia.africa/wp-content/uploads/2023/03/Key-Highlights-of-the-Electricity-Tariffs-as-Appro_230325_172117.pdf,"High = Apr 2023 CI1 end-user; central = inference from 15.29 proposed base + Oct 2026 pass-throughs + REP + VAT ≈ 23.4; excludes KES 1,100/kVA demand charge"
fuel_energy_cost_charge,grid_all,3.22,3.22,3.60,KES per kWh,2025-2026,Kenya,press,https://allafrica.com/stories/202610120033.html,"Oct 2026 3.22; Sep 2025 3.60"
forex_charge,grid_all,0.81,0.87,0.87,KES per kWh,2025-2026,Kenya,press,https://allafrica.com/stories/202610120033.html,""
vat,grid_all,16,16,16,%,2025,Kenya,press,https://www.kenyans.co.ke/news/116469-explainer-7-taxes-and-levies-kplc-electricity-bill,"Plus REP 5% of unit cost, EPRA 0.03/kWh, WRA 0.0134/kWh"
diesel_price,genset_backup,NA,227.76,NA,KES per litre,2026-11,Kenya (Nairobi),press,https://kenyans.co.ke/news/129383-epra-maintains-fuel-prices-unchanged-super-petrol-retail-ksh22696,"EPRA cycle 15 Nov-14 Dec 2026; @130 = USD 1.75/L"
grid_emission_factor,grid_all,0.135,0.317,0.500,tCO2 per MWh,2017-2019 data,Kenya,regulator,https://cdm.unfccc.int/sunsetcms/storage/contents/stored-file-20201230125121808/ASB0050-2020_PSB0055.pdf,"BM / CM / OM from CDM ASB0050; validity expired Dec 2023; for load reduction use CM 0.317 or OM 0.500"
```

### Inferences
- With measured cold-room use of about 1-4 kWh per tonne-day (Q1), grid energy costs about **KES 29-116 per tonne-day** at KES 29/kWh. That is roughly KES 0.03-0.12 per kg per day, or 2-8% of a KES 1.5/kg/day tariff. Energy is therefore not the binding cost for small rooms; capex recovery and utilisation are.

### Gaps
- No EPRA-confirmed 2025/26 base rates for SC and CI (only KPLC's proposal and the 2023 approved end-user totals). No Kenya diesel-genset fuel use per tonne-day. No current post-2023 official grid emission factor.

---

## Q6. What finance parameters apply: lending rates, lease terms, payback, FX?

### Takeaway
Kenya's **average commercial bank lending rate was 14.3-14.4% in mid-2026**, down from 17.2% in November 2024. The Central Bank Rate is **8.75%** (cut Feb 2026) and loans are now priced on a risk-based model (base plus customer premium). Cold-chain lease-to-own terms run **12-48 months with 20-50% down**: InspiraFarms at about 10% p.a., FreshBox at 12 months, Tree_Sea.mals at 24-48 months. Payback evidence: appliances recover cost in months to 2 years. Solar rooms take about 5 years simple and about 10 years including 7% interest (IFPRI Nigeria). Commercial investors want returns within 5-7 years.

### Cited Findings
- Average commercial bank lending rate: 14.3% in July 2026 and 14.4% in June 2026, vs 17.2% in November 2024, [Business Daily, 2026](https://www.businessdailyafrica.com/bd/economy/ceos-cut-reliance-on-bank-loans-on-sticky-rates-claim-11116632). It was 14.40% in September 2026 (14.34% in August), [Trading Economics](https://tradingeconomics.com/kenya/bank-lending-rate)
- The CBR was cut from 9.00% to 8.75% on 10 Feb 2026 (tenth consecutive cut). Major banks repriced variable loans at 8.75% plus a customer risk premium under the risk-based pricing model. Inflation was 4.4% in January 2026, [Capital FM via AllAfrica, 16 Feb 2026](https://allafrica.com/stories/202602160115.html)
- On 17 Sep 2026, the Kenya Shilling Overnight Interbank Average (KESONIA) was 8.75%; T-bills were 8.784% (91-day), 8.910% (182-day) and 9.057% (364-day); KES/USD 129.62, [CBK Weekly Bulletin, 18 Sep 2026](https://www.centralbank.go.ke/uploads/weekly_bulletin/1596007887_Weekly%20CBK%20Bulletin%2018%20September%202026_260918_161546.pdf)
- In 2022/23, debt for cold chain infrastructure (CCI) was priced at CBR + 4% (CBR then 10%). Forex-denominated debt "appreciat[es] by 5 to 10% per annum" for KES earners. Short-term commercial investors want returns within 5-7 years, [E4A 2023, pp.29-30](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Lease-to-own terms:
  - Generally 20-24 months.
  - InspiraFarms: 12-36-month leases with six-monthly instalments after a 20-50% down payment, about 10% p.a.
  - FreshBox: 12 months typical; 55% of customers lease-to-own, 15% rent, 30% buy upfront.
  - Tree_Sea.mals: 24-48 months.
  - SunFunder put US$500,000 into an InspiraFarms asset-finance facility.
  - Source: [E4A 2023, pp.22, 25, 27](https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf)
- Off-grid appliances used productively recover their cost "within months to up to 2 years" if the underlying business is viable, [World Bank/ESMAP 2024](https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf)
- A 3 t solar room in Nigeria is estimated to generate US$1,653/month of extra profit per market. Net of US$142-162/month opex, that is about US$8,000/yr over 6 active months. This is "sufficient to recoup the investment costs of US$40,000 … in the order of 10 years even when interest rates are 7%", [Takeshima et al. 2021](https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content)
- SEforALL calls for patient capital because of long payback periods. It cites a EUR 15.28 M facility (concessional loans, credit guarantee, tariff liquidity support) for cold chain service providers, [SEforALL Kenya Cooling Report, Nov 2024](https://seforall.org/system/files/2024-11/SEforALL-Kenya-Cooling-Report-Final-webversion.pdf)

### CSV: finance parameters
```csv
parameter,technology_or_commodity,value_low,value_central,value_high,unit,year,geography,evidence_quality,source_url,notes
lending_rate_avg,all_SME_asset_finance,14.3,14.4,17.2,% per year,2024-2026,Kenya,press,https://tradingeconomics.com/kenya/bank-lending-rate,"Sep 2026 14.40%; Jul 2026 14.3%; Nov 2024 17.2% (Business Daily); SME loans priced above average under risk-based model (premium not sourced)"
policy_rate,all,8.75,8.75,9.00,% per year,2026,Kenya,press,https://allafrica.com/stories/202602160115.html,"CBR 8.75% from Feb 2026; KESONIA 8.75% Sep 2026"
risk_free_rate,all,8.78,8.91,9.06,% per year,2026-09,Kenya,regulator,https://www.centralbank.go.ke/uploads/weekly_bulletin/1596007887_Weekly%20CBK%20Bulletin%2018%20September%202026_260918_161546.pdf,"91/182/364-day T-bill"
lease_rate,solar_walkin_2-5t,NA,10,NA,% per year,2022,Kenya,company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"InspiraFarms implied lease rate"
lease_term,solar_walkin_2-5t,12,24,48,months,2022,Kenya,company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"FreshBox 12; general 20-24; InspiraFarms 12-36; Tree_Sea.mals 24-48"
lease_down_payment,solar_walkin_2-5t,20,35,50,% of price,2022,Kenya,company,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"InspiraFarms"
fx_depreciation,all_USD_debt,5,7.5,10,% per year,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Hedging expensive; KES was ~stable at ~129-130 through 2025-26 (CBK, press)"
exchange_rate,all,129.62,130,130,KES per USD,2026,Kenya,regulator,https://www.centralbank.go.ke/uploads/weekly_bulletin/1596007887_Weekly%20CBK%20Bulletin%2018%20September%202026_260918_161546.pdf,"129.62 on 17 Sep 2026; crossed 130 late Nov 2026 (Kenyans.co.ke)"
payback_simple,solar_walkin_2-5t,2,5,10,years,2021-2022,Kenya / Nigeria,donor,https://cgspace.cgiar.org/server/api/core/bitstreams/491a407f-1bae-40b5-9da7-7cf251403f89/content,"Central 5 = USD 40k / USD 8k net per yr (IFPRI); 10 incl. 7% interest; low 2 = inference from SokoFresh USD 8.8-15k revenue/yr vs ~USD 30k capex"
payback,standalone_DC_fridge_freezer,0.25,1,2,years,2024,SSA,donor,https://documents1.worldbank.org/curated/en/099053124150533090/pdf/P174321194a3b10131a1ee1c550a837e664.pdf,"Productive-use appliances"
investor_return_horizon,all,5,6,7,years,2022,Kenya,donor,https://efficiencyforaccess.org/wp-content/uploads/Assessment-of-the-Cold-Chain-Market-in-Kenya.pdf,"Commercial investors' required return window"
revenue_per_unit,solar_walkin_2-5t,8800,15000,23800,USD per unit-year,2021-2022,Kenya,company,https://pfan.net/?p=4593,"SokoFresh: flat model 8.8k, per-kg model 15k (PFAN); E4A presents them as additive (23.8k)"
```

### Inferences
- For siting-model discount rates, use **about 14.5% nominal KES** as the central SME borrowing cost (CBK average). Use **about 10%** for supplier lease finance and **18-20%** as a stress case (pre-2025 level plus risk premium). The last is an inference: the SME premium over the average is not published in the sources found.
- A 5-year asset at 14.5% and 50% utilisation is unlikely to clear a 5-7-year commercial return horizon on domestic FFV tariffs. This matches E4A's conclusion that patient or blended capital is needed.

### Gaps
- No CBK-published SME-specific lending rate or the risk-based premiums for agri-SMEs. No Kenyan cold-chain-specific ramp-up or payback data from operators. No World Bank/FAO 2023 agro-logistics (Kenya/Rwanda) report numbers, as the document was not located in search.
