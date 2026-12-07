# Kenya cold chain siting: market prices, seasonality, market locations and energy access

Research date: 7 December 2026. Coverage is uneven. The live KAMIS query pages, WFP VAM dataviz, FEWS NET price bulletins, the KNBS 2019 census Volume IV county lighting table and the World Bank Enterprise Survey outage figures could not be pulled into machine-readable form in this pass. Where a figure comes from a secondary or aggregator source, it is labelled. Items without a citable source are in the Gaps sections, not the tables.

## (a) Wholesale prices and seasonal price spreads for perishables (2023-2026)

### Takeaway
Primary-source wholesale series (KAMIS) could not be extracted. The usable 2026 price points come from secondary sources and show large lean-season prices in Nairobi in early 2026 after poor October-December 2025 short rains: tomatoes KES 120-180/kg (February 2026) against about KES 76/kg as a 2026 "Kenya average". That implies a lean-to-normal spread of roughly 1.6-2.4x for tomatoes. Mango retail prices double between peak and off-season (KES 8 vs 16 per fruit, 2023). Farm-gate milk is KES 40-50/litre from processors, against a state-set KES 65/litre at New KCC (2026).

### Cited Findings
- **Tomatoes, Nairobi markets, February 2026 (lean, after poor OND 2025 short rains):** KES 120-180/kg. Onions about KES 160/kg. Cabbage about KES 100/head. Sukuma wiki (kale) about KES 40/bunch wholesale, nearly double at retail. Bananas KES 300-600/bunch. Avocado up to KES 100/piece, cheapest about KES 40/piece. Passion fruit about KES 200/kg at Marikiti. Capsicum about KES 260/kg. The article does not say consistently whether these are wholesale or retail., [FarmBiz Africa, 13 Feb 2026](https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/)
- **Causes of the early-2026 spike, per the same article:** poor OND short rains cut supply from counties such as Makueni, dry spells at flowering, heat stress, and pest losses. It cites KNBS 2025 reporting lower tomato, cabbage and kale yields., [FarmBiz Africa](https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/)
- **Tomatoes in Nairobi passed KES 100/kg in May 2026.** Only the headline was seen; the article was not fetched., [Crazy Kanairo Farming](https://crazykanairofarming.com/why-tomatoes-prices-hiked-in-kenya/)
- **Aggregator listing, Nairobi, "2026" with no exact date, wholesale or retail not stated, no source named:**
  - tomatoes KES 76/kg (Kenya avg)
  - kale KES 66/kg (Kenya avg)
  - onions KES 65/kg (Kangemi)
  - Irish potatoes KES 2,500 per 50 kg bag, about KES 50/kg (Kangemi)
  - mango KES 21/kg (Kenya avg)
  - bananas KES 20/piece
  - milk KES 187/litre (likely retail packaged)
  - beef KES 606/kg
  - goats KES 1,200/head

  Markets covered: Toi, Kangemi, Korogocho, Wakulima., [Agrisoko254 Nairobi market intelligence](https://www.agrisoko254.com/market-intelligence/county/nairobi)
- **Mango, Eastern/Coast:** retail about KES 8 per mango in peak season against about KES 16 off-season, from January-March 2023 field interviews. No per-kg or farm-gate figures were given., [TechnoServe Mango Value Chain Analysis, 2025](https://www.technoserve.org/wp-content/uploads/2025/04/Mango-Value-Chain-Analysis.pdf)
- **Milk, farm-gate, 2026:**
  - Processors traditionally pay KES 40-50/litre.
  - New KCC's new buying price is KES 65/litre, announced by the President before the October 2026 summit.
  - A Kiambu farmer sells to Limuru Dairy at KES 50/litre and direct to consumers at KES 80/litre.
  - A national milk shortage of about three months was reported, linked to poor rainfall and fodder.
 , [Daily Nation (KDB story), late 2026](https://nation.africa/kenya/climate/kenya-dairy-board-milk-supply-may-stabilise-in-a-month-if-rains-improve-5651866)
- **Milk volumes:**
  - Formal milk deliveries are about 1 billion litres, up from about 700 million.
  - National production is about 5.6 billion litres/yr, up from 4.5 billion.
  - New KCC intake fell about 5% in July-August 2026.
 , [Daily Nation](https://nation.africa/kenya/climate/kenya-dairy-board-milk-supply-may-stabilise-in-a-month-if-rains-improve-5651866)
- **A separate headline reports a KES 65 farm-gate milk price** set alongside a state dairy overhaul. Only the headline was seen., [Streamline Feed](https://streamlinefeed.co.ke/news/kenya-sets-new-ksh-65-farmgate-milk-price-amid-state-dairy-overhaul)
- **Mango post-harvest loss** is about 35% of production, roughly 283,000 t/yr: 13% at production, 14% at aggregation, 8% at offtake. Informal aggregators lack temperature-controlled transport. Solar cold rooms (Solar Freeze, Tanager) and subscription cold storage (FreshBox) are named as options., [TechnoServe, 2025](https://www.technoserve.org/wp-content/uploads/2025/04/Mango-Value-Chain-Analysis.pdf)

### Inferences
- **Tomato seasonal spread:** taking about KES 60-80/kg as a normal or glut wholesale level and KES 120-180/kg as lean (February 2026) gives a lean/glut ratio of about 1.5-3x. A spread parameter of KES 60-100/kg is defensible for scenario ranges, but it should be checked against KAMIS series before calibration.
- **Mango:** a 2x peak/off-season ratio at retail, with 35% losses, suggests the main value of cold storage lies in pushing sales out of the December-March glut.
- **Milk:** the gap between KES 40-50 (private processors) and KES 65 (New KCC) is a policy-driven price, not a storage spread. For siting milk coolers, volume (flush/dry swing) matters more than price spread.
- The "milk KES 187/litre" and "beef KES 606/kg" aggregator figures look like retail prices. Do not use them as wholesale inputs.

### Gaps
- No KAMIS wholesale series (KES/kg by market and date) were extracted. kamis.kilimo.go.ke/site/market_search is a dynamic query page that returned no tabular data via fetch. **Recommended:** pull the KAMIS CSV export directly (commodity × market × date, wholesale and retail columns) for 2023-2026 to calibrate.
- No WFP VAM, FEWS NET or KNBS CPI average-price figures were retrieved for these commodities.
- No 2024-2026 wholesale per-kg prices were found for cabbage (per kg), avocado (domestic wholesale per kg), tilapia, omena, Nile perch, or goat meat per kg.
- Avocado: the USDA GAIN Kenya Avocado report (April 2026) failed to download, so no avocado prices or seasons from it. [USDA GAIN KE2026-0007](https://www.fas.usda.gov/data/gain-report/2026/04/Avocado%20_Nairobi_Kenya_KE2026-0007.pdf)

## (b) Harvest and peak-supply calendars

### Takeaway
Confirmed from sources:
- Mango has one main season of about December-March, centred on Makueni, Machakos and Kilifi.
- The omena (dagaa) fishery on Lake Victoria has an annual four-month closure that is lifted in July.
- Milk supply falls in dry spells. A roughly three-month shortage was reported in mid/late 2026.
- Vegetable gluts and scarcities follow Kenya's bimodal rains (long rains March-May, short rains October-December). A failed OND 2025 season drove lean-season prices in January-February 2026.

### Cited Findings
- **Mango:** primary season roughly December-March. Production (2019) by county: Makueni 159,000 t (18% of national), 13,300 ha; Machakos 147,000 t, 5,700 ha; Kilifi 138,000 t (16%), 7,700 ha. Only about 3% is exported fresh., [TechnoServe, 2025](https://www.technoserve.org/wp-content/uploads/2025/04/Mango-Value-Chain-Analysis.pdf)
- **Mango season media coverage, late February 2026:** the season was ending ("enjoy the mango season while it lasts"). A March 2026 report covers post-harvest losses and low export demand. Only headlines were seen., [The Star, 28 Feb 2026](https://www.the-star.co.ke/sasa/lifestyle/2026-02-28-out-and-about-why-you-should-enjoy-the-mango-season-while-it-lasts); [CGTN, 5 Mar 2026](https://newsaf.cgtn.com/news/2026-03-05/Kenyan-mango-farmers-hit-by-post-harvest-losses-low-export-demand-1Lf6EoJKAzm/p.html)
- **Omena/dagaa, Lake Victoria (Kenya):** an annual fishing ban lasting four months and lifted in July, "to allow fish species ample time to reproduce"., [The Standard](https://www.standardmedia.co.ke/amp/nyanza/article/2000058897/annual-fishing-ban-on-omena-in-place-product)
- **Lean vegetable season Jan-Feb 2026:** poor OND short rains led to tomato, cabbage and kale shortfalls and price spikes in Nairobi., [FarmBiz Africa, Feb 2026](https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/)
- **Milk:** supply shortage of about three months linked to poor rainfall and fodder scarcity in 2026. KDB expected stabilisation within a month if rains improved., [Daily Nation](https://nation.africa/kenya/climate/kenya-dairy-board-milk-supply-may-stabilise-in-a-month-if-rains-improve-5651866)
- **Supply origins (structure, older data, 2003-2007 surveys):**
  - Nairobi tomatoes come about 78-80% from Kirinyaga (Mwea), plus Loitokitok (Kajiado).
  - Cabbage comes from Nyandarua (Kinangop).
  - Irish potatoes come nearly half from Nyandarua (Ol Kalou, Kinangop), plus Narok and Nakuru.
  - Bananas come about 60% from Meru plus Kirinyaga, and about a third from Kisii plus Nyamira.
  - Onions come from Nyeri and Narok.
  - Kale comes from peri-urban Kiambu.
 , [Tegemeo WPS 32/2008 (Tschirley and Ayieko, 2009)](https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf)

### Inferences
- The omena ban, being four months and ending in July, is consistent with an April-July closed season. The start month is inferred, not confirmed by the fetched text; FAOLEX holds the Kenyan fisheries regulations. [FAOLEX ken62309](https://faolex.fao.org/docs/pdf/ken62309.pdf)
- **Milk flush (inference, not sourced here):** the flush typically follows the rains (about April-June and November-December), and dry months (about January-March, August-September) are lean.
- **Potato harvest (inference):** in Nyandarua and Meru, harvests typically fall about 3-4 months after planting at the onset of each rains. That puts main harvest peaks around July-August (long rains crop) and December-January (short rains crop).
- **Tomato (inference):** the Kirinyaga (Mwea) supply is partly irrigated and so less tied to the rains. Gluts commonly follow the long rains (about June-August), and scarcity follows failed short rains (January-March). This is consistent with the 2026 observations above but should be verified with the KAMIS monthly series.

### Gaps
- FAO GIEWS and FEWS NET seasonal calendars for Kenya were not retrieved. The general Kenya rains windows (long rains Mar-May, short rains Oct-Dec) are standard but not cited from a fetched source here.
- **Avocado:** neither the Hass nor the Fuerte season months were confirmed from a fetched source. Relevant sources identified but not retrieved: [ExportReady Africa Hass calendar](https://exportready.africa/market-intelligence/hass-avocado-export-season-kenya-east-africa/), [USDA GAIN 2025](https://apps.fas.usda.gov/newgainapi/api/Report/DownloadReportByFileName?fileName=Avocado+_Nairobi_Kenya_KE2025-0001.pdf).
- No sourced Nile perch or tilapia seasonality, and no Lake Victoria Nile perch closure data.
- No sourced cattle or goat slaughter seasonality.

## (c) Major wholesale markets and aggregation points

### Takeaway
Nairobi's Wakulima (Marikiti) market dominates. It handled about 67% of the roughly 687 t/day of fresh produce entering Nairobi in the Tegemeo surveys (2003-2007), with Gikomba at about 16%. The other main regional terminals are Kongowea (Mombasa), Kibuye (Kisumu), Wakulima Nakuru, Eldoret, Karatina, Kerugoya, Meru, Githurai and Daraja Mbili (Kisii). No current per-market volume figures were retrieved.

### Cited Findings
- **Nairobi fresh produce inflow:** about 687 t/day (vegetables 594, fruit 101), worth about KES 10 million/day at the time.
  - Wakulima handled about 67% and Gikomba about 16%. Korogocho was estimated at about 10%.
  - Canters make up about 65% of vehicles. Loads are bimodal: 40% at 0.5-2 t and 40% at 3-6 t.
  - About half of traders buy daily because there is no cold chain.
  - Cold storage was proposed for Vision 2030 wholesale hubs.
  - Retail trader counts: Marikiti about 1,670, Gikomba about 1,456, Korogocho about 754, Kibera-Toi about 730, Kangemi about 403.
 , [Tegemeo WPS 32/2008](https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf)
- Wakulima, Kongowea and Kibuye are each profiled as major Kenyan wholesale markets, covering what trades and when supply peaks. The pages failed to load in full., [Divisi Wakulima](https://divisi.africa/markets/kenya/wakulima-market/); [Divisi Kongowea](https://divisi.africa/markets/kenya/kongowea-market/); [Divisi Kibuye](https://divisi.africa/markets/kenya/kibuye-market/)
- The Kenya Trade Portal keeps a wholesale/retail markets listing, which was not fetched., [Kenya Trade Portal](https://www.kenyatradeportal.go.ke/wholesale-retail-markets)
- KAMIS publishes prices by market and county. Its market search is the authoritative list of monitored markets, but it was not extracted., [KAMIS](https://kamis.kilimo.go.ke/)

### Inferences
- The market list in the CSV below gives commonly cited terminal markets. Their county and town assignments are standard administrative geography.
- The lat/lon values are **approximate town centroids from general knowledge, not geocoded market sites**. Verify them with OpenStreetMap before use.

### Gaps
- No 2023-2026 volume data (t/day) were found for any market other than the old Tegemeo Nairobi figures.
- The KAMIS monitored-markets list by county was not retrieved.
- Aggregation points (milk cooling centres, fish landing sites such as Dunga, Kichinjio, Mbita and Usenge, and avocado packhouses) were not sourced in this pass.

## (d) County-level energy conditions, tariffs and diesel prices

### Takeaway
**Electricity access:** household access in 2019 ranged from about 97% in Nairobi and 92% in Kiambu to under 15% in Turkana, West Pokot, Samburu and Wajir.

**Tariffs:** the small commercial base energy charge (July 2025 schedule) is KES 12.28-19.00/kWh depending on band. November 2026 pass-throughs add about KES 4.56/kWh (fuel cost 3.54, forex 1.00, WRA levy 0.014). The estimated all-in small commercial cost is about KES 20-28/kWh including VAT.

**Diesel:** KES 227.76/litre in Nairobi and KES 224.61 in Mombasa (15 Oct-14 Nov 2026), rising to about KES 248 in Mandera.

**Solar:** specific yield is about 4.8-7.0 kWh/kWp/day across 13 Kenyan sites, highest in Marsabit and Meru and lowest in Murang'a in the cool season.

### Cited Findings
- **Household electricity access, 2019 census (2009 in brackets):**
  - Nairobi 96.7% (72.4%)
  - Kiambu 91.9% (54.1%)
  - Nyeri 72% (26.3%)
  - Kirinyaga 66% (16.4%)
  - Murang'a 60.5% (13.9%)
  - Marsabit 21.2% (7.5%)
  - Mandera 15.8% (2.5%)
  - Samburu 14.6%
  - Wajir 14.6%
  - West Pokot 11.9%
  - Turkana 8.8% (2.4%)
  - National: 14.3% (2009) and 38.7% (2019)

 , [StatsKenya, citing KPHC and CRA County Factsheets 2022](https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70)
- **Conflict on the national figure:** The Star reported that about half of households used electricity as their main lighting source in 2019. That is inconsistent with StatsKenya's 38.7%, possibly because of a different definition or denominator (main-grid lighting versus all electricity)., [The Star, 22 Feb 2020](https://www.the-star.co.ke/business/kenya/2020-02-22-half-of-the-country-using-electricity-power-for-lighting-knbs/)
- **Full county table:** KNBS KPHC 2019 Volume IV Table 2.19 gives the percentage distribution of conventional households by main lighting fuel, by county and sub-county. It is available in the rKenyaCensus R package (`V4_T2.19`), which is the recommended way to extract all 47 counties., [rKenyaCensus V4_T2.19](https://rdrr.io/github/Shelmith-Kariuki/rKenyaCensus/man/V4_T2.19.html)
- **Base energy charges, KES/kWh, tariff schedule effective July 2025:**
  - Small Commercial: SC1 12.28; SC2 16.30; SC3 19.00 (TOU 9.50)
  - CI1 (415 V): 13.44 plus KES 1,100/kVA demand
  - CI2 (11 kV): 12.16 plus KES 700/kVA
  - Domestic: 0-30 kWh 12.14; 31-100 kWh 16.50; above 100 kWh 18.57

  Other charges:
  - ERC levy: KES 0.08/kWh
  - REP levy: 5% of base
  - VAT: 16% on demand charge, fuel cost and non-fuel energy charges
  - FCC, FERFA, inflation adjustment and WRA levy are variable monthly

 , [StimaTracker](https://www.stimatracker.com/)
- **November 2026 pass-through charges (gazetted 20 Nov 2026):** fuel energy cost KES 3.54/kWh, forex adjustment KES 1.0031/kWh (Gazette Notice 18326), WRA levy KES 0.013606/kWh. The sum is KES 4.556706/kWh before other components and taxes. There is a separate 5-cent levy on power bought from qualifying hydro plants., [Godwin Kirimi (Substack) summarising Kenya Gazette](https://godwinkirimi.substack.com/p/epra-announces-higher-electricity)
- **Generator fuel cost, October 2026, KES/kg for grid diesel plants:** Kipevu III 106.69, Rabai 118.21. Isolated mini-grids: Mfangano 386.36, Kiunga 372.23, Maikona 329.35. These indicate the very high cost of off-grid diesel at remote sites., [Godwin Kirimi (Substack)](https://godwinkirimi.substack.com/p/epra-announces-higher-electricity)
- **EPRA pump prices, 15 Oct-14 Nov 2026, KES/litre (diesel / super / kerosene):**
  - Nairobi 227.76 / 226.96 / 219.87
  - Mombasa 224.61 / 223.81 / 216.71
  - Nakuru 226.93 / 225.73 / 219.06
  - Eldoret and Kisumu 227.71 / 226.51 / 219.83
  - Moyale 242.60 (diesel)
  - Mandera 248.41 (diesel)

 , [EPRA Pump Prices](https://www.epra.go.ke/pump-prices)
- **Diesel peak earlier in 2026:** diesel reached a record KES 242.92/litre in the May-June 2026 cycle., [Tech-ish, 14 May 2026](https://tech-ish.com/2026/05/14/epra-fuel-prices-may-june-2026-diesel-record/)
- **Solar specific yield, kWh/kWp/day, seasonal, 13 Kenyan locations:**
  - Summer: 5.88 (Eldoret) to 6.54 (Nairobi)
  - Autumn: 6.29 (Diani/Mombasa) to 6.99 (Marsabit)
  - Winter: 4.78 (Murang'a) to 6.95 (Marsabit)
  - Spring: 6.05 (Murang'a/Kianyaga) to 7.00 (Meru)

  Marsabit and Meru are strongest, and winter (about June-August) is weakest at most sites. The site does not clearly name its data source., [ProfileSolar Kenya](https://profilesolar.com/countries/KE/)
- **EPRA statistics reports** (FY2024/25 annual and bi-annual) exist and hold KPLC connections and reliability data. They were not parsed here., [EPRA Statistics Report June 2025](https://www.epra.go.ke/sites/default/files/2025-09/Statistics-Report-June-2025-Web.pdf); [EPRA Bi-Annual 2024/25](https://www.epra.go.ke/sites/default/files/2025-03/Bi-Annual%20Energy%20&%20Petroleum%20Statistics%20Report%202024_2025.pdf)

### Inferences
- **All-in small commercial cost, November 2026 (my calculation, excluding the unpublished monthly inflation adjustment):** base + FCC 3.54 + forex 1.00 + WRA 0.014 + ERC 0.08 + REP 5% of base, then 16% VAT on (base + FCC + forex).
  - SC1 ≈ KES 20.2/kWh
  - SC2 ≈ KES 25.1/kWh
  - SC3 ≈ KES 28.4/kWh

  A central value of about **KES 24-26/kWh** is a reasonable model parameter for a cold room on a small commercial tariff. Industrial CI1 with TOU would be lower, but demand charges apply.
- **Diesel genset energy cost (inference):** at about KES 228/litre and roughly 3-3.5 kWh per litre for small gensets, generation costs about KES 65-75/kWh on fuel alone. That is 2.5-3x grid power, which strengthens the case for solar at off-grid or unreliable sites.
- **Solar parameter:** about 5.5 kWh/kWp/day as a conservative annual average for the central highlands and western Kenya, about 6.0-6.5 for Eastern, Coast and Nairobi, and about 6.5-7.0 for northern arid counties. Size systems for the June-August minimum (about 4.8-5.9). These are derived from the ProfileSolar ranges, not from Global Solar Atlas county rasters.

### Gaps
- Grid reliability data was not retrieved:
  - World Bank Enterprise Survey Kenya (2018; a 2025 round if published): outages per month, duration, and percentage of sales lost. Microdata variables c7/c8/c9 exist ([WB Microdata catalog 3585](https://microdata.worldbank.org/catalog/3585/variable/F1/V56?name=c9a)), but the values were not extracted. The OWID chart page did not show the Kenya value ([OWID](https://ourworldindata.org/grapher/power-outages-in-firms-per-month)).
  - KPLC SAIDI/SAIFI by region was not retrieved.
- Global Solar Atlas county-level PVOUT was not retrieved. Download the Kenya GIS raster (PVOUT, kWh/kWp/yr) and compute county means.
- No county electricity access was found for the other 36 counties. Use rKenyaCensus `V4_T2.19`.
- The November 2026 inflation adjustment and the 15 Nov-14 Dec 2026 pump price cycle were not captured. The EPRA page fetched showed the 15 Oct-14 Nov cycle.

---

## CSV tables

### Table 1: prices
```csv
commodity,market,county,date,price_low,price_high,unit,source_url
tomatoes,Nairobi markets (lean; post-OND failure),Nairobi,2026-02,120,180,KES/kg,https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/
tomatoes,Nairobi,Nairobi,2026-05,100,,KES/kg (headline >100),https://crazykanairofarming.com/why-tomatoes-prices-hiked-in-kenya/
tomatoes,Kenya average (aggregator; wholesale/retail unstated),National,2026 (undated),76,76,KES/kg,https://www.agrisoko254.com/market-intelligence/county/nairobi
onions,Nairobi markets (lean),Nairobi,2026-02,160,160,KES/kg,https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/
onions,Kangemi (aggregator),Nairobi,2026 (undated),65,65,KES/kg,https://www.agrisoko254.com/market-intelligence/county/nairobi
cabbage,Nairobi markets (lean),Nairobi,2026-02,100,100,KES/head,https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/
kale (sukuma wiki),Nairobi markets wholesale (lean),Nairobi,2026-02,40,40,KES/bunch,https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/
kale (sukuma wiki),Kenya average (aggregator),National,2026 (undated),66,66,KES/kg,https://www.agrisoko254.com/market-intelligence/county/nairobi
irish potatoes,Kangemi (aggregator),Nairobi,2026 (undated),2500,2500,KES/50kg bag (~50 KES/kg),https://www.agrisoko254.com/market-intelligence/county/nairobi
avocado,Nairobi markets (lean),Nairobi,2026-02,40,100,KES/piece,https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/
bananas,Nairobi markets,Nairobi,2026-02,300,600,KES/bunch,https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/
bananas,Kenya average (aggregator),National,2026 (undated),20,20,KES/piece,https://www.agrisoko254.com/market-intelligence/county/nairobi
mango,Kenya average (aggregator),National,2026 (undated),21,21,KES/kg,https://www.agrisoko254.com/market-intelligence/county/nairobi
mango,Eastern/Coast retail peak vs off-season,Makueni/Machakos/Kilifi,2023-01 to 2023-03,8,16,KES/fruit (peak low; off-season high),https://www.technoserve.org/wp-content/uploads/2025/04/Mango-Value-Chain-Analysis.pdf
passion fruit,Marikiti/Wakulima,Nairobi,2026-02,200,200,KES/kg,https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/
milk (farm-gate),private processors,National,2026,40,50,KES/litre,https://nation.africa/kenya/climate/kenya-dairy-board-milk-supply-may-stabilise-in-a-month-if-rains-improve-5651866
milk (farm-gate),New KCC,National,2026,65,65,KES/litre,https://nation.africa/kenya/climate/kenya-dairy-board-milk-supply-may-stabilise-in-a-month-if-rains-improve-5651866
milk (farm-gate direct sale),Kiambu farmer,Kiambu,2026,50,80,KES/litre (dairy vs direct to consumer),https://nation.africa/kenya/climate/kenya-dairy-board-milk-supply-may-stabilise-in-a-month-if-rains-improve-5651866
beef,Kenya average (aggregator; likely retail),National,2026 (undated),606,606,KES/kg,https://www.agrisoko254.com/market-intelligence/county/nairobi
goat,Kenya average (aggregator),National,2026 (undated),1200,1200,KES/head (not per kg),https://www.agrisoko254.com/market-intelligence/county/nairobi
diesel (AGO),Nairobi pump,Nairobi,2026-10-15 to 2026-11-14,227.76,227.76,KES/litre,https://www.epra.go.ke/pump-prices
diesel (AGO),Mombasa pump,Mombasa,2026-10-15 to 2026-11-14,224.61,224.61,KES/litre,https://www.epra.go.ke/pump-prices
diesel (AGO),Nakuru pump,Nakuru,2026-10-15 to 2026-11-14,226.93,226.93,KES/litre,https://www.epra.go.ke/pump-prices
diesel (AGO),Kisumu/Eldoret pump,Kisumu/Uasin Gishu,2026-10-15 to 2026-11-14,227.71,227.71,KES/litre,https://www.epra.go.ke/pump-prices
diesel (AGO),Mandera pump,Mandera,2026-10-15 to 2026-11-14,248.41,248.41,KES/litre,https://www.epra.go.ke/pump-prices
diesel (AGO),Nairobi pump (record),Nairobi,2026-05-15 to 2026-06-14,242.92,242.92,KES/litre,https://tech-ish.com/2026/05/14/epra-fuel-prices-may-june-2026-diesel-record/
electricity base charge,Small Commercial SC1/SC2/SC3,National,tariff from 2025-07,12.28,19.00,KES/kWh (base only),https://www.stimatracker.com/
electricity pass-through,FCC+forex+WRA,National,2026-11,4.5567,4.5567,KES/kWh,https://godwinkirimi.substack.com/p/epra-announces-higher-electricity
```
Tilapia, omena, Nile perch and goat meat (per kg) are absent because no sourced 2024-2026 prices were found. Cabbage per kg and avocado wholesale per kg are absent for the same reason.

### Table 2: calendar
```csv
commodity,region,peak_months,lean_months,source_url
mango,Eastern (Makueni; Machakos) and Coast (Kilifi),Dec-Mar,Apr-Nov (off-season; prices ~2x),https://www.technoserve.org/wp-content/uploads/2025/04/Mango-Value-Chain-Analysis.pdf
omena (dagaa),Lake Victoria (Kenya),Aug-Mar (open season; inferred),4-month closed season ending July (inferred Apr-Jul),https://www.standardmedia.co.ke/amp/nyanza/article/2000058897/annual-fishing-ban-on-omena-in-place-product
tomatoes; cabbage; kale,Nairobi supply basin (Kirinyaga; Nyandarua; Kiambu),UNVERIFIED (inferred post-long-rains Jun-Aug),Jan-Feb 2026 observed lean after failed OND 2025 rains,https://farmbizafrica.com/poor-short-rains-cut-harvests-drive-up-fruit-and-veg-prices-in-nairobi/
milk,National (highland dairy counties),UNVERIFIED (inferred rainy seasons Apr-Jun; Nov-Dec),~3-month dry-weather shortage reported 2026,https://nation.africa/kenya/climate/kenya-dairy-board-milk-supply-may-stabilise-in-a-month-if-rains-improve-5651866
irish potatoes,Nyandarua; Narok; Nakuru (supply origins),UNVERIFIED (inferred Jul-Aug and Dec-Jan),UNVERIFIED,https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf
avocado (Hass; Fuerte),Central/Murang'a; Western,NOT SOURCED,NOT SOURCED,https://exportready.africa/market-intelligence/hass-avocado-export-season-kenya-east-africa/
```

### Table 3: markets
The lat/lon values are approximate town centroids from general knowledge, not geocoded market sites. Verify them with OpenStreetMap before use.
```csv
market_name,county,town,lat,lon,type,volume_note,source_url
Wakulima (Marikiti),Nairobi,Nairobi CBD,-1.286,36.830,terminal wholesale (horticulture),~67% of ~687 t/day fresh produce entering Nairobi (2003-07 surveys); ~1670 retail traders at Marikiti,https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf
Gikomba,Nairobi,Nairobi,-1.284,36.840,wholesale/retail (produce; fish),~16% of Nairobi fresh produce inflow (2003-07); ~1456 retail traders,https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf
Korogocho,Nairobi,Nairobi,-1.250,36.880,wholesale/retail,~10% of Nairobi inflow (estimated; 2003-07),https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf
Kangemi,Nairobi,Nairobi,-1.265,36.750,wholesale/retail,~403 retail traders (2003-07),https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf
Githurai,Kiambu/Nairobi border,Githurai,-1.200,36.910,peri-urban wholesale,no volume data found,
Kongowea,Mombasa,Mombasa (Nyali),-4.030,39.690,terminal wholesale (Coast),no volume data retrieved,https://divisi.africa/markets/kenya/kongowea-market/
Kibuye,Kisumu,Kisumu,-0.090,34.770,regional wholesale (Western/Nyanza),no volume data retrieved,https://divisi.africa/markets/kenya/kibuye-market/
Wakulima Nakuru,Nakuru,Nakuru,-0.290,36.070,regional wholesale (Rift Valley),no volume data found,
Eldoret Municipal market,Uasin Gishu,Eldoret,0.514,35.270,regional wholesale,no volume data found,
Karatina,Nyeri,Karatina,-0.483,37.128,rural assembly/wholesale (horticulture),no volume data found,
Kerugoya,Kirinyaga,Kerugoya,-0.499,37.280,rural assembly (near Mwea tomato basin),Kirinyaga supplied ~78-80% of Nairobi tomatoes (2003-07),https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf
Meru (Gakoromone),Meru,Meru,0.047,37.649,regional wholesale (bananas; horticulture),Meru+Kirinyaga ~60% of Nairobi bananas (2003-07),https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf
Daraja Mbili,Kisii,Kisii,-0.677,34.780,regional wholesale (bananas; Gusii highlands),Kisii+Nyamira ~1/3 of Nairobi bananas (2003-07),https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf
Ol Kalou / Kinangop (assembly),Nyandarua,Ol Kalou,-0.270,36.380,potato and cabbage aggregation,~half of Nairobi potatoes from Nyandarua (2003-07),https://tegemeo.egerton.ac.ke/images/_tegemeo_institute/downloads/publications/working_papers/wp32.pdf
```

### Table 4: energy
Solar ranges are seasonal min-max at named sites from ProfileSolar; blank means no site in that county was given. Access is the 2019 census share of households.
```csv
county,electricity_access_share,outage_note,solar_kwh_per_kwp_day,source_url
Nairobi,0.967,no county outage data retrieved,~6.0-6.5 (Nairobi summer 6.54),https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70 ; https://profilesolar.com/countries/KE/
Kiambu,0.919,no county outage data retrieved,,https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70
Nyeri,0.72,no county outage data retrieved,,https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70
Kirinyaga,0.66,no county outage data retrieved,~6.05 spring (Kianyaga),https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70 ; https://profilesolar.com/countries/KE/
Murang'a,0.605,no county outage data retrieved,4.78 (winter min) to ~6.05,https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70 ; https://profilesolar.com/countries/KE/
Marsabit,0.212,no county outage data retrieved,~6.95-6.99 (winter/autumn),https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70 ; https://profilesolar.com/countries/KE/
Mandera,0.158,no county outage data retrieved,,https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70
Samburu,0.146,no county outage data retrieved,,https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70
Wajir,0.146,no county outage data retrieved,,https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70
West Pokot,0.119,no county outage data retrieved,,https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70
Turkana,0.088,no county outage data retrieved,,https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70
Meru,,no county outage data retrieved,up to 7.00 (spring),https://profilesolar.com/countries/KE/
Uasin Gishu (Eldoret),,no county outage data retrieved,5.88 (summer min),https://profilesolar.com/countries/KE/
Kwale/Mombasa (Diani),,no county outage data retrieved,6.29 (autumn min),https://profilesolar.com/countries/KE/
NATIONAL,0.387 (StatsKenya) vs ~0.50 (The Star) - definitional conflict,WB Enterprise Survey outage values not extracted,4.78-7.00 range across 13 sites,https://statskenya.co.ke/at-stats-kenya/about/population-access-to-electricity-in-kenya-by-county/70 ; https://www.the-star.co.ke/business/kenya/2020-02-22-half-of-the-country-using-electricity-power-for-lighting-knbs/
```
