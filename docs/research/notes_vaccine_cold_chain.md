# Kenya vaccine and pharmaceutical cold chain: county-level data for the cold chain siting model

Research date: 7 December 2026. County figures come from primary data where possible. KDHS 2022 county values were pulled directly from the DHS Program API (survey KE2022DHS, subnational breakdown). Facility counts come from the MoH Kenya Health Facility Census (KHFC), September 2023, Table 2. Infant population comes from the 2019 Kenya Population and Housing Census (KNBS Vol. III Table 2.3, read from the rKenyaCensus data package). A machine-readable copy of Table 1, with full source URLs in source_url, is in [`data/kenya/vaccine_county.csv`](../../data/kenya/vaccine_county.csv).

## County dataset for the vaccine module (CSV Table 1)

### Takeaway
All 47 counties have observed values for: KMHFL-listed facilities (2023), operational facilities (2023), 2019 census infants, and KDHS 2022 Penta1/Penta3/MCV1/fully-immunised/zero-dose/facility delivery. No public county breakdown was found for immunising-facility counts, facility power or CCE units. For immunising facilities and absolute birth volumes, the table gives clearly labelled derived estimates.

### Cited Findings
Column definitions and years:
- `facilities_total`: facilities listed in KMHFL and targeted by the 2023 census. Sum = 14,366., [KHFC 2023, Table 1-2](https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf)
- `facilities_operational_2023`: facilities assessed minus facilities found closed. Sum = 13,323 (14,883 assessed, 1,560 closed)., [KHFC 2023](https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf)
- `facilities_immunising`: NA. No observed county count was found.
- `facilities_immunising_est`: DERIVED. It is 0.66 x facilities_operational_2023, using the SARA 2024/25 national rate: 66% of facilities (8,819) offer child immunisation. The derived sum of 8,793 matches the SARA national figure closely., [MoH SARA popular version, Oct 2025](https://health.go.ke/sites/default/files/2026-06/Popular%20Version%20-%20SARA%2021.10.2025.pdf)
- `annual_births`: 2019 census enumerated population aged 0, used as a surviving-infant proxy. Sum = 1,105,036., [rKenyaCensus V3_T2.3 (KNBS 2019 KPHC Vol. III)](https://github.com/Shelmith-Kariuki/rKenyaCensus)
- `births_scaled_est`: DERIVED. It is the county share of census age-0 x 1.5 million live births per year, the national figure cited by Gavi in 2024., [Gavi VaccinesWork, May 2024](https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out)
- `penta3_coverage`, `penta1_coverage`, `measles1_coverage`: % of children aged 12-23 months, from any source (card or recall), KDHS 2022., [DHS API KE2022DHS](https://api.dhsprogram.com/rest/dhs/data?countryIds=KE&surveyIds=KE2022DHS&indicatorIds=CH_VACC_C_PT3,CH_VACC_C_BAS,CH_VACC_C_NON&breakdown=subnational)
- `fully_immunised`: 8 basic antigens (BCG, 3x polio, 3x DPT-containing, measles), KDHS 2022.
- `fully_immunised_national_schedule`: all age-appropriate vaccines in Kenya's schedule, KDHS 2022.
- `zero_dose_share`: % of children aged 12-23 months who received no vaccinations, KDHS 2022.
- `facility_delivery_pct`: % of births delivered in a health facility, KDHS 2022. Included as a proxy for facility contact.
- `kdhs_unweighted_n`: unweighted count of children aged 12-23 months per county. It ranges from 39 to 160, so county coverage estimates carry wide confidence intervals.
- `facilities_with_power_share` and `cce_units`: NA. No county-level public data were found (see the sections below).

```csv
county,facilities_total,facilities_immunising,annual_births,penta3_coverage,fully_immunised,zero_dose_share,facilities_with_power_share,cce_units,year,source_url,facilities_operational_2023,facilities_immunising_est,births_scaled_est,penta1_coverage,measles1_coverage,fully_immunised_national_schedule,facility_delivery_pct,kdhs_unweighted_n
Baringo,296,NA,16285,96.2,84.8,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,287,189,22106,98,88.5,43.3,79.3,79
Bomet,206,NA,19768,89.8,83.9,1.5,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,182,120,26834,98.5,92.7,63.9,86.9,81
Bungoma,283,NA,40193,97.3,88.2,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,269,178,54559,98.7,91.3,65.9,87.6,90
Busia,188,NA,21194,96.5,81.9,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,174,115,28769,100,90.5,55.8,84.7,73
Elgeyo-Marakwet,147,NA,11399,83.4,69.8,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,146,96,15473,94.9,88.3,43.2,95.5,84
Embu,211,NA,11658,97.2,90.7,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,198,131,15825,100,93.5,75.6,95.3,47
Garissa,206,NA,12427,36.4,22.9,35.1,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,180,119,16869,63.3,42.7,16.9,61.4,95
Homa Bay,406,NA,28132,86.2,75.8,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,365,241,38187,97.5,89,52.6,91.5,72
Isiolo,82,NA,6531,88.7,69.7,1.5,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,69,46,8865,96.8,78.6,37.1,83.7,93
Kajiado,352,NA,27807,73.6,61.3,0.9,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,367,242,37746,91.9,81.6,43.5,84.6,74
Kakamega,362,NA,42128,97.1,90.7,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,361,238,57185,100,96,72.8,96.3,88
Kericho,286,NA,19934,93,84.7,4.6,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,237,156,27059,95.4,89.5,47.6,90.9,79
Kiambu,748,NA,59053,91.8,87.8,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,642,424,80160,100,94,65.5,97.7,63
Kilifi,394,NA,37882,93.7,89.8,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,409,270,51422,100,95.1,62.5,84.5,66
Kirinyaga,230,NA,11973,92.1,87.3,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,200,132,16252,100,97.1,70.9,97.3,54
Kisii,296,NA,27062,95.7,89.7,0.9,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,275,182,36735,99.1,94.6,81.6,93.5,60
Kisumu,373,NA,27602,87.6,78.9,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,402,265,37468,100,93.5,62.6,96.1,82
Kitui,447,NA,22900,83.9,72.5,7,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,366,242,31085,91,83.1,49.4,79.5,74
Kwale,232,NA,24630,82.5,70.6,2,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,278,183,33433,96.7,83.7,50.1,84.1,84
Laikipia,220,NA,13064,91.9,83.7,2.9,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,201,133,17733,97.1,90.5,55.5,90,61
Lamu,71,NA,3589,85.1,72.3,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,73,48,4872,100,86.4,54.2,90.3,86
Machakos,494,NA,28627,92.3,87.8,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,457,302,38859,97.6,98,70.8,95.3,47
Makueni,355,NA,17716,85.5,82,2.2,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,296,195,24048,97.8,93.3,65.5,90,69
Mandera,216,NA,18327,43.8,29.1,33.8,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,197,130,24877,63.8,42.4,5.6,50.4,160
Marsabit,147,NA,10552,84.7,68.8,4.4,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,139,92,14324,93.2,79.2,19.3,59.3,97
Meru,591,NA,31218,92.3,81.9,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,459,303,42376,98.3,97.4,57.9,92.1,55
Migori,334,NA,29693,91.3,85.6,0.4,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,323,213,40306,99.6,93.1,71.4,92.1,102
Mombasa,378,NA,30120,97.4,93.4,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,370,244,40886,100,96.6,70.4,95.5,57
Murang'a,387,NA,21451,96.7,95.3,3.3,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,360,238,29118,96.7,95.3,66.2,96.2,42
Nairobi,1319,NA,113788,87.7,77.2,2.6,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,1224,808,154458,97.4,89.4,45.8,99.4,94
Nakuru,645,NA,54082,99.1,91.5,0.9,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,605,399,73412,99.1,92.4,69.2,94,88
Nandi,256,NA,19690,95.8,89.8,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,229,151,26728,100,93.9,65,85.6,57
Narok,221,NA,32529,90.8,74.9,1.3,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,200,132,44156,97.5,82.9,30.8,69.3,97
Nyamira,202,NA,11634,95.5,82.7,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,208,137,15792,100,92.5,55.8,93.7,44
Nyandarua,194,NA,13828,98,94.9,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,212,140,18770,100,99.2,70.6,97.1,65
Nyeri,452,NA,14765,85.9,78.2,5.3,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,396,261,20042,94.7,85.6,56.6,99.1,39
Samburu,142,NA,8913,87.2,65.8,6.4,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,134,88,12099,90.8,73.1,27.8,55.4,108
Siaya,293,NA,23443,93.9,88.1,0.7,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,248,164,31822,99.3,94.1,69.9,90.3,73
Taita-Taveta,136,NA,7748,85.8,84.7,1.6,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,113,75,10517,98.4,96.5,65.4,93.8,51
Tana River,96,NA,9642,80.8,73.5,4.4,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,94,62,13088,93.5,83.1,39.2,51.6,109
Tharaka-Nithi,202,NA,7791,96.3,94.9,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,186,123,10576,100,96.3,82.1,94.5,50
Trans-Nzoia,195,NA,23707,87.4,77.6,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,181,119,32180,100,93.9,70.6,92.9,64
Turkana,283,NA,19828,84.1,60.1,1.7,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,243,160,26915,96.6,68.8,29.3,49.5,128
Uasin Gishu,283,NA,27473,94.6,89.5,1.4,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,271,179,37292,98.6,97.6,49.3,94.3,77
Vihiga,155,NA,12142,95.9,95.9,0,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,177,117,16482,100,100,70.1,96.2,59
Wajir,175,NA,11106,66.5,48.6,2.3,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,161,106,15076,94.6,74.8,19.2,53.6,115
West Pokot,179,NA,20012,73.9,48.6,1.2,NA,NA,2019-2023 (see notes),KHFC2023+KDHS2022+Census2019,159,105,27165,98.1,62.2,10.7,59.8,147
```

National reference values (KDHS 2022, DHS API): Penta3 89.2%, MCV1 89.0%, fully immunised (basic) 80.1%, fully immunised (national schedule) 55.2%, zero-dose 2.1%., [DHS API national breakdown](https://api.dhsprogram.com/rest/dhs/data?countryIds=KE&surveyIds=KE2022DHS&indicatorIds=CH_VACC_C_PT3,CH_VACC_C_BAS,CH_VACC_C_APP,CH_VACC_C_NON,CH_VACC_C_MSL&breakdown=national)

### Inferences
- The zero-dose problem is concentrated in two counties. Garissa (35.1% zero-dose, Penta3 36.4%) and Mandera (33.8%, Penta3 43.8%) are far worse than every other county. The next tier, defined by low Penta3 or fully-immunised rates rather than zero-dose, is Wajir (Penta3 66.5%, fully immunised 48.6%), West Pokot (73.9%, 48.6%), Kajiado (73.6%, 61.3%), Turkana (fully immunised 60.1%, MCV1 68.8%), Samburu, Marsabit, Isiolo, Tana River, Kitui (zero-dose 7.0%) and Narok. These ASAL counties also have the lowest facility delivery (49-62%). That points to outreach and last-mile cold chain (passive containers, SDD fridges, cold boxes) rather than new static capacity.
- The Wajir zero-dose figure (2.3%) is not consistent with its Penta1 of 94.6%, which implies about 5.4% without Penta1. Both are small-sample estimates, so treat county zero-dose shares below about 5% as indistinguishable.
- Using births_scaled_est x (1 - Penta1 coverage) gives a rough zero-dose cohort. Garissa is about 6,200 per year, Mandera about 9,000 per year and Nairobi about 4,000 per year (using its zero-dose share instead: 154,458 x 2.6%). Nairobi has a moderate rate but a very large cohort, which gives it a high absolute burden.
- Census age-0 is about 26% below annual births: 1.105 million against about 1.5 million. This reflects known infant undercount and age heaping. Use county shares, not absolute values.

### Gaps
- No public county-level count of facilities offering immunisation. KMHFL (api.kmhfl.health.go.ke) has a services filter, but the data has not been pulled yet. The next step is to query it directly: filter on the "Immunization" service, grouped by county and keph_level.
- No KHIS/DHIS2 county live-birth or surviving-infant targets were reachable. KNBS county projections (2020-2045) were not retrieved.
- WorldPop county birth estimates were not retrieved.

## Health facilities by county and level, and facilities offering immunisation

### Takeaway
KMHFL listed 14,366 facilities in 2023. The census found 14,883 facilities (2,633 of them not in KMHFL) and 1,560 closed. About two-thirds of facilities offer child immunisation: 66% (8,819) in SARA 2024/25 and 69% of facilities with basic outpatient services in the KHFC. Public Level 2 and 3 facilities nearly all immunise.

### Cited Findings
- KHFC targeted 14,366 KMHFL facilities and visited 14,883 (104% coverage). Of these, 12,384 (83%) had complete reports, 736 were incomplete, 1,560 (10%) were closed, and 203 denied access. 2,633 facilities were missing from KMHFL, mostly new, and 63 lacked KMFL codes., [KHFC Sept 2023](https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf)
- By KEPH level, among assessed facilities with complete reports: Level 2 = 8,806, Level 3 = 2,559, Level 4 = 971, Level 5 = 34, Level 6 = 5. Level 2 is 71% of the total., [KHFC 2023](https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf)
- Ownership of assessed facilities (N=12,375): public 47%, private 46%, NGO/FBO 8%. Private facilities are the plurality of Level 4 (49%) and Level 5 (44%)., [KHFC 2023](https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf)
- Nairobi (1,319) and Nakuru (645) had the most targeted facilities. Isiolo (82) and Lamu (71) had the fewest., [KHFC 2023](https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf)
- Immunisation services were offered by 69% of facilities with basic outpatient services (n=11,213). By level: Level 2 63%, Level 3 81%, Level 4 91%. Among government PHC facilities, 89% of Level 2 (N=4,172) and 98% of Level 3 (N=1,217) offer immunisation., [KHFC 2023](https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf)
- SARA 2024/25: 66% (8,819) of all health facilities offered child immunisation. Of these, 65% immunise 5 days a week, 16% 7 days a week and 19% on specific days. Only 1% offer immunisation as outreach. The immunisation readiness score was 90%, the highest RMNCAH sub-area, and "cold chain capacity was generally strong in public and Level 3-5 facilities"., [MoH SARA popular version, Oct 2025](https://health.go.ke/sites/default/files/2026-06/Popular%20Version%20-%20SARA%2021.10.2025.pdf)
- The Kitengela depot article (2021) says vaccines reach "more than 8,000 health facilities" quarterly., [The Star, 7 Mar 2021](https://www.the-star.co.ke/news/2021-03-07-inside-kitengela-central-vaccines-depot/)
- County check, Vihiga (2023 study): 86 public facilities offer immunisation., [PMC11025400](https://pmc.ncbi.nlm.nih.gov/articles/PMC11025400)

### Inferences
- The figure of about 8,000-8,800 immunising facilities is consistent across three sources: depot reach (>8,000), SARA (8,819) and the derived county sum (8,793). This is the right national denominator for CCE gap modelling.
- In Vihiga, 86 public immunising facilities against a derived all-ownership estimate of 117 implies about 31 private/FBO immunising sites. This is plausible.

### Gaps
- No per-county by-level counts were found. The KHFC report gives county counts only in its coverage table. KMHFL by keph_level per county needs a direct API or CSV export.

## Immunisation coverage, WUENIC trend and zero-dose counties

### Takeaway
National coverage has slipped since 2022. WUENIC 2025 gives DTP1 91%, DTP3 88% and MCV1 80%, against 99/94/85 in 2022. That implies a zero-dose cohort above 100,000 a year, far above the 30,000-48,000 figures cited in 2024 press releases. The burden is concentrated in the north-east and the ASALs.

### Cited Findings
- WUENIC 2025 revision (published July 2026), Kenya, % coverage:

  | Vaccine | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
  |---|---|---|---|---|---|---|
  | BCG | 97 | 94 | 94 | 90 | 87 | 88 |
  | DTP1 | 97 | 99 | 99 | 97 | 93 | 91 |
  | DTP3 | 93 | 95 | 94 | 93 | 91 | 88 |
  | MCV1 | 89 | 88 | 85 | 85 | 82 | 80 |
  | MCV2 | 67 | 71 | 70 | 76 | 76 | 81 |
  | PCV (final dose) | 92 | 94 | 93 | 91 | 89 | 87 |
  | Rota (final dose) | 92 | 95 | 29 | 71 | 82 | 79 |

  The 2022 rotavirus value of 29% reflects an adjustment and a stock-out year., [UNICEF/WHO WUENIC Kenya profile](https://data.unicef.org/wp-content/uploads/cp/immunisation/wuenic_ken.pdf)
- KDHS 2022: 80% fully vaccinated and 2-3% with no vaccines. Gavi and UNICEF cite 3%; the DHS API value is 2.1%., [Gavi 2024](https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out); [DHS API](https://api.dhsprogram.com/rest/dhs/data?countryIds=KE&surveyIds=KE2022DHS&indicatorIds=CH_VACC_C_NON&breakdown=national)
- KDHS 2022 county extremes reported in the press: Vihiga 96%, Nyandarua 95%, Murang'a 95%, Tharaka Nithi 95%, Mombasa 93%, against Turkana 60%, West Pokot 49%, Wajir 49%, Mandera 29% and Garissa 23% (fully immunised). These match the DHS API values in Table 1., [The Standard](https://www.standardmedia.co.ke/health/article/2001465457/vihiga-leads-in-childhood-immunisation-as-garissa-trails)
- About 320,000 children under one are partially vaccinated each year, of whom about 48,000 are zero-dose. This is the MoH/UNICEF figure from March 2024., [Eastleigh Voice, Mar 2024](https://eastleighvoice.co.ke/gavi kenya/23108/health-ministry-completes-distribution-of-2-061-vaccine-storage-units-to-counties). Gavi's May 2024 range is 30,000-45,000 zero-dose children out of 1.5 million live births., [Gavi](https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out). The Star (July 2024) reported ">14,000" zero-dose children citing WHO data. This conflicts with the other two figures and looks unreliable., [The Star](https://www.the-star.co.ke/health/2024-07-23-number-of-zero-dose-children-on-the-rise-in-kenya/)
- In 2021, Grade A refrigerators supported vaccination of 833,238 infants out of a total cohort of 1.7 million (50%)., [SEforALL Chilling Prospects 2022](https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya)
- Malaria vaccine: in the 8 target counties (lake endemic), 64% of facilities offered malaria vaccination, and readiness (vaccine availability) was 61%., [SARA 2025](https://health.go.ke/sites/default/files/2026-06/Popular%20Version%20-%20SARA%2021.10.2025.pdf)
- MoH county administrative coverage cited in a 2024 study: Nairobi 86% (the highest county) and Vihiga 79%. MoH 2021 administrative data contradict the KDHS 2022 ranking, where Vihiga is top., [PMC11025400](https://pmc.ncbi.nlm.nih.gov/articles/PMC11025400)

### Inferences
- With WUENIC 2025 DTP1 at 91% and about 1.5 million births, roughly 135,000 children per year are zero-dose (DTP1-unvaccinated). This is derived, not published. It is about three times the 2024 press figures, which date from before the 2024-25 decline and the vaccine stock-outs.
- WUENIC is administrative-plus-survey modelling and KDHS is a survey. KDHS 2022 Penta3 (89.2%) is lower than WUENIC 2022 DTP3 (94%).

### Gaps
- No official Gavi or UNICEF list of Big Catch-Up target counties (2023-2025) was found in an accessible primary document. Press items mention northern and ASAL counties, Turkana and last-mile communities, but not a definitive list. The Gavi full portfolio/joint appraisal documents were not retrieved.
- No published county-level WUENIC or DHIS2 Penta3 for 2024-2025.

## Cold chain equipment: CCEOP deployments, gaps, depots, temperature monitoring (with CSV Table 2)

### Takeaway
Kenya's CCEOP-era deployments total 8,342 refrigerators to date (SEforALL 2022). The phase that finished in April 2024 added 2,061 units (US$7.09m), and a further 2,000 units (KSh 2.06bn) were flagged off in May 2025. The 2016 baseline was 18% of facilities with no CCE and 81% of CCE-equipped facilities with non-PQS equipment. The network is one national depot (Kitengela), nine regional depots and about 290 sub-county depots. No county-level allocation table of units was found.

### Cited Findings
- 2016 national inventory: about 18% (1 in 5) of facilities had no CCE, and 81% of facilities with CCE did not meet PQS standards., [Gavi, May 2024](https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out)
- In 2016, 13% of facilities relied entirely on LPG fridges because they had no other power. The LPG fridges used about 11.4 kg per month per facility (about 123 t/yr nationally, US$422 per facility per year) and were linked to a 3.5% freeze-excursion rate. Sub-optimal sites fell 18%, from 4,036 to 3,300., [SEforALL 2022](https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya)
- First CCEOP wave: 3,082 new refrigerators, of which 20% SDD and 80% ice-lined mains (ILR). 2,463 optimal units were added over 5 years. "Kenya has deployed 8,342 refrigerators to date." Optimised equipment reached 33% by 2021, later cited as nearly 50% optimised and 92% functional. Ice-lined holdover is at least 20 h. The MoH target is optimal CCE in all facilities by 2026., [SEforALL 2022](https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya)
- 2022-2024 phase: 2,061 units worth US$7.09m (KSh 1.1bn), for 47 counties and 2,061 facilities. Phase 1 was 200 units (arrived Dec 2022, installed Q1 2023). Phase 2 was 1,861 units in 42 forty-foot containers (Jun-Sep 2023). By 1 Mar 2024, about 1,666 units had gone to 43 counties. The last 195 went to Kirinyaga, Nyeri, Embu and Meru on 5 Mar 2024. Installation finished in April 2024. Kenya was one of 3 pilot countries for local installation and commissioning. Size classes: small <30 L, medium 30-60 L, large 60-90 L., [Eastleigh Voice, Mar 2024](https://eastleighvoice.co.ke/gavi kenya/23108/health-ministry-completes-distribution-of-2-061-vaccine-storage-units-to-counties); [Gavi, May 2024](https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out); [The Star, 5 Mar 2024](https://www.the-star.co.ke/news/2024-03-05-moh-flags-off-cold-chain-equipment-to-counties/)
- May 2025: 2,000 CCE units (solar and electric refrigerators, cold boxes, temperature monitors) donated through UNICEF and flagged off to 47 counties on 14 May 2025. The value was reported as KSh 2.06bn. The KeNVIP digital vaccine and immunisation portal launched at the same event., [KBC, 14 May 2025](https://www.kbc.co.ke/98060-2); [Eastleigh Voice](https://eastleighvoice.co.ke/health cs aden duale/150016/kenya-invests-sh2-06-billion-in-vaccine-storage-to-safeguard-child-health); [The Star, 14 May 2025](https://www.the-star.co.ke/news/2025-05-14-moh-lunches-digital-vaccine-tracking-system)
- National depot, Kitengela: built 2013 with JICA support. Capacity is 130,000 L at +2-8 °C and 14,400 L at -30 °C, plus more than 1,000 m2 of dry store, enough for more than 6 months of national stock. More than KSh 6bn of vaccines pass through each year. It has web/SMS remote temperature monitoring with alarms and a standby generator. The network has 9 regional depots (Nairobi, Eldoret, Kakamega, Kisumu, Nyeri, Nakuru, Meru, Garissa, Mombasa) and 290 sub-county depots, serving more than 8,000 facilities quarterly., [The Star, 7 Mar 2021](https://www.the-star.co.ke/news/2021-03-07-inside-kitengela-central-vaccines-depot/)
- Facility-level CCE status example, Vihiga 2023 (86 public immunising facilities): 70.9% had at least 1 functional refrigerator and 70.9% had a functional temperature device (all fridge-tags). 57% discarded vaccine due to temperature excursions in the previous 6 months. 7% had a person responsible for preventive maintenance and 4.7% had functional power backup., [PMC11025400](https://pmc.ncbi.nlm.nih.gov/articles/PMC11025400)

**CSV Table 2: national CCE and depot facts**

```csv
fact,value,unit,year,source_url
facilities_without_any_CCE_share,18,% of facilities,2016,https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out
CCE_equipped_facilities_non_PQS_share,81,% of CCE-equipped facilities,2016,https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out
facilities_LPG_only_share,13,% of facilities,2016,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
suboptimal_sites_before,4036,sites,2016,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
suboptimal_sites_after,3300,sites,~2021,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
CCEOP_first_wave_units,3082,refrigerators,2017-2021,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
CCEOP_first_wave_SDD_share,20,% of 3082 units (rest ice-lined mains),2017-2021,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
optimal_CCE_added_5yr,2463,units,~2017-2021,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
cumulative_refrigerators_deployed,8342,refrigerators,2022,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
CCE_optimised_share,33,% of CCE,2021,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
CCE_functional_share,92,% of CCE,~2022,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
LPG_fridge_freeze_excursion_rate,3.5,% of facilities,~2021,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
LPG_cost_per_facility,422,USD/yr,~2021,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
CCE_phase_2022_2024_units,2061,units (47 counties; 2061 facilities),Dec 2022-Apr 2024,https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out
CCE_phase_2022_2024_value,7.09,USD million (KSh 1.1bn),2024,https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out
CCE_phase_2022_2024_batch1,200,units,Dec 2022,https://eastleighvoice.co.ke/gavi kenya/23108/health-ministry-completes-distribution-of-2-061-vaccine-storage-units-to-counties
CCE_phase_2022_2024_batch2,1861,units (42 x 40ft containers),Jun-Sep 2023,https://eastleighvoice.co.ke/gavi kenya/23108/health-ministry-completes-distribution-of-2-061-vaccine-storage-units-to-counties
CCE_May2025_units,2000,units (solar + electric fridges; cold boxes; monitors),May 2025,https://www.kbc.co.ke/98060-2
CCE_May2025_value,2.06,KSh billion,May 2025,https://eastleighvoice.co.ke/health cs aden duale/150016/kenya-invests-sh2-06-billion-in-vaccine-storage-to-safeguard-child-health
MoH_target_all_facilities_optimal_CCE,2026,target year,2022,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
national_depot_Kitengela_2_8C_capacity,130000,litres,2021,https://www.the-star.co.ke/news/2021-03-07-inside-kitengela-central-vaccines-depot/
national_depot_Kitengela_minus30C_capacity,14400,litres,2021,https://www.the-star.co.ke/news/2021-03-07-inside-kitengela-central-vaccines-depot/
national_depot_dry_store,1000,m2 (more than),2021,https://www.the-star.co.ke/news/2021-03-07-inside-kitengela-central-vaccines-depot/
national_depot_stock_holding,6,months (more than),2021,https://www.the-star.co.ke/news/2021-03-07-inside-kitengela-central-vaccines-depot/
regional_vaccine_depots,9,depots (Nairobi; Eldoret; Kakamega; Kisumu; Nyeri; Nakuru; Meru; Garissa; Mombasa),2021,https://www.the-star.co.ke/news/2021-03-07-inside-kitengela-central-vaccines-depot/
subcounty_vaccine_depots,290,depots,2021,https://www.the-star.co.ke/news/2021-03-07-inside-kitengela-central-vaccines-depot/
facilities_served_quarterly,8000,facilities (more than),2021,https://www.the-star.co.ke/news/2021-03-07-inside-kitengela-central-vaccines-depot/
facilities_offering_child_immunisation,8819,facilities (66% of all),2024/25,https://health.go.ke/sites/default/files/2026-06/Popular%20Version%20-%20SARA%2021.10.2025.pdf
cold_chain_technicians_trained,410,technicians (national + county),2024,https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out
cold_chain_technicians,490,technicians (described as insufficient),~2022,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
live_births_per_year,1500000,births,2024,https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out
facilities_main_power_national_grid,87,% of facilities,2023,https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf
facilities_main_power_solar,13,% of facilities,2023,https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf
facilities_reliable_power,89,% of facilities,2023,https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf
facilities_backup_power,41,% of facilities,2023,https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf
govt_facility_electricity_access,70,% of government facilities,2021,https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya
WUENIC_DTP3_2025,88,%,2025,https://data.unicef.org/wp-content/uploads/cp/immunisation/wuenic_ken.pdf
WUENIC_DTP1_2025,91,%,2025,https://data.unicef.org/wp-content/uploads/cp/immunisation/wuenic_ken.pdf
WUENIC_MCV1_2025,80,%,2025,https://data.unicef.org/wp-content/uploads/cp/immunisation/wuenic_ken.pdf
```

### Inferences
- Cumulative CCE is roughly 8,342 (to 2022) + 2,061 (2024) + 2,000 (2025), or about 12,400 units. Some of the 8,342 overlap with the 2,061, and some units are replacements, so this is an upper bound. Set against about 8,800 immunising facilities, it suggests near-universal coverage of public immunising sites with at least one unit by 2025-26. The binding constraints have shifted to functionality, maintenance and outreach cold chain.
- Contradiction on unit value. The 2024 phase cost about US$3,440 per unit (US$7.09m / 2,061). The May 2025 batch was reported at KSh 2.06bn / 2,000, about KSh 1.03m (about US$8,000) per unit. The 2025 figure may include cold boxes, monitors, installation or programme costs, or it may be misreported. Treat it with caution.
- The 9 regional depots plus Kitengela are the natural "hub" nodes for the vaccine module. The ~290 sub-county depots (about 6 per county) are the secondary layer.

### Gaps
- No county-by-county CCEOP allocation table was found for any phase. Only the 4 counties in the final March 2024 batch are named (195 units to Kirinyaga, Nyeri, Embu and Meru). The Gavi CCEOP proposal and the midline/endline evaluations ([proposal](https://gavi.org/fr/actualites/librarie-de-documents/proposal-cceop-support-kenya), [endline evaluation](https://gavi.org/news/document-library/endline-evaluation-gavis-cold-chain-equipment-optimization-platform-final)) may contain county lists but were not retrieved.
- No recent Effective Vaccine Management (EVM 2.0) assessment scores for Kenya were found. The [Gavi programme audit, April 2024](https://gavi.org/news/document-library/programme-audit-report-kenya-april-2024) may contain supply-chain findings but was not retrieved.
- The rollout scale of remote temperature monitoring (RTM) beyond the national depot was not found. Kitengela has web/SMS RTM, and the May 2025 batch included "temperature monitors".
- The current capacity of the regional depots in litres was not found.

## Facility power access

### Takeaway
Nationally, 87% of assessed facilities use the grid as their main power source and 13% use solar. 89% report a reliable power source, but only 41% have backup. Reliability falls to 87% at Level 2. No county-level breakdown was found in public sources.

### Cited Findings
- KHFC 2023 (N=12,375): reliable power source 89%, national grid as main source 87%, solar as main source 13%, backup power supply 41%., [KHFC 2023](https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf)
- Reliable electricity in PHC facilities: Level 2 87% (n=8,806), Level 3 94% (n=2,559), Level 4 99% (n=971)., [KHFC 2023](https://www.washinhcf.org/wp-content/uploads/2025/04/Kenya-Health-Facility-Census-Report-September-2023.pdf)
- Electricity access in government health facilities rose only from 69% (2016) to 70% (2021), while household access rose from 52% to 70% (2016-2019)., [SEforALL 2022](https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya)
- In 2016, 13% of facilities relied entirely on LPG for vaccine refrigeration because they had no electricity., [SEforALL 2022](https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya)
- Vihiga 2023: grid electricity was the main power source at all 61 facilities with a functional fridge, none used solar as main source, and 4.7% had functional backup., [PMC11025400](https://pmc.ncbi.nlm.nih.gov/articles/PMC11025400)

### Inferences
- There is a contradiction between 70% of government facilities with electricity (2021) and 87-89% of all facilities with grid or reliable power (2023). The KHFC figure includes private facilities, which are mostly urban and grid-connected. It is self-reported, and its denominator excludes closed facilities. For public rural Level 2 dispensaries in ASAL counties, use the lower figure.
- Low backup (41% nationally, 4.7% in Vihiga) means grid-connected ILR fridges remain exposed to outages. That supports SDD and solar retrofits even in "electrified" counties.

### Gaps
- No county-level facility electrification shares were found. The SEforALL Kenya cooling report (Nov 2024) was not retrieved. KOSAP health facility electrification counts (14 underserved counties) were not found in the accessible newsletter. The World Bank/WHO 2023 "Energizing Health" report gives national figures only. The energydata.info Kenya healthcare facilities dataset may hold geocoded power attributes.

## Maintenance and technician network

### Takeaway
Kenya has roughly 410-490 cold chain technicians across national and county governments. Sources describe this as insufficient, and facility-level preventive maintenance responsibility is rare.

### Cited Findings
- About 410 technicians trained in national and county governments for local installation and commissioning of CCE (2024)., [Gavi, May 2024](https://www.gavi.org/vaccineswork/send-fridges-major-infrastructure-upgrade-kenyas-vaccine-cold-chain-rolls-out)
- 490 cold chain technicians, "insufficient in number" (2022)., [SEforALL 2022](https://www.seforall.org/data-stories/expanding-the-vaccine-cold-chain-in-kenya)
- Vihiga: only 7% of immunising facilities had a person responsible for CCE preventive maintenance, and 65.2% of immunising staff had cold chain training., [PMC11025400](https://pmc.ncbi.nlm.nih.gov/articles/PMC11025400)

### Inferences
- About 450 technicians for about 12,000 CCE units across about 8,800 sites is roughly 1 technician per 20 facilities, about 10 per county on average. This is derived, and the actual distribution is unknown.

### Gaps
- No county distribution of technicians or county cold chain officers was found. Each county has an EPI/cold chain logistician by MoH design, but no list was found.
- No information on maintenance contracts (manufacturer service bundles under CCEOP, typically a 2-year warranty plus service) for Kenya.

## Pharmaceutical cold chain: KEMSA and private distributors

### Takeaway
Public data on KEMSA cold storage volume are thin. KEMSA's new Embakasi National Commodities Supply Centre (2023) includes a cold room, and KEMSA said it planned to lease cold space to vaccine manufacturers. No cubic-metre or pallet figures were found, and no quantified data on private pharma cold chain operators were retrieved.

### Cited Findings
- KEMSA's new Embakasi facility (April 2023) has a cold room for perishable medicines. KEMSA plans to lease space to vaccine manufacturers. The article gives no capacity figure., [The Standard, 5 Apr 2023](https://www.standardmedia.co.ke/health-science/article/2001470329/kemsa-reveal-a-new-face-of-their-medical-facility); [The Star photo story, 6 Apr 2023](https://www.the-star.co.ke/in-pictures/2023-04-06-photos-a-look-into-kemsas-new-warehouse-in-embakasi/)
- The routine vaccine chain (NVIP: Kitengela, 9 regional depots, 290 sub-county depots) is separate from KEMSA's commodities chain. Vaccines worth more than KSh 6bn per year move through Kitengela., [The Star, 2021](https://www.the-star.co.ke/news/2021-03-07-inside-kitengela-central-vaccines-depot/)
- Press headline only, article not read: "Kenya seeks to strengthen cold chain systems for medical research"., [The Standard](https://www.standardmedia.co.ke/counties/article/2001556609/kenya-seeks-to-strengthen-cold-chain-systems-for-medical-research)

### Inferences
- For siting, the pharma cold chain is effectively Nairobi-centred: KEMSA Embakasi, Kitengela NVIP and private distributors around JKIA and Embakasi. Regional spokes follow the 9 NVIP depots and KEMSA's regional stores.

### Gaps
- No KEMSA cold room capacity (m3 or pallets), no list of KEMSA regional depots with cold capacity, and no market data on private pharma cold chain operators were found. Candidates include DHL/Kuehne+Nagel pharma hubs at JKIA, Transworld, Phillips/Surgipharm-type distributors and Imperial Health Sciences. These are names to verify, not confirmed findings. The KEMSA annual reports, the [GCCA Kenya Cold Chain Assessment 2018](https://www.gcca.org/system/files/Kenya%20Cold%20Chain%20Assessment%20final%20report%202%2016%2018.pdf) and the [Logistics Cluster DLCA Kenya](https://d10.dlca.logcluster.org/node/2134) pages are the next places to look.
