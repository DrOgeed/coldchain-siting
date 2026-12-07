# Data needed to replace the demo inputs

Ordered by how much each item changes results. Each item lists the CSV it feeds (columns in
`src/ccsite/data.py`).

## 1. Existing cold chain assets (highest value, no open source exists)

Feeds `existing_hubs.csv`: location, capacity in tonnes, technology, refrigerant, operational status, commodities,
and utilisation if known. Sources: Cooling and Cold Chain Task Force members, Kenya Cold Chain Association,
KEREA and GOGLA members, operators (SokoFresh, InspiraFarms, Keep IT Cool and others), MoALD and county
departments (public potato and banana stores, County Aggregation and Industrial Parks), donor programme lists.
A member-reported registry would itself be the most useful open dataset this project could publish.

## 2. Operator economics and outcomes

Feeds the technology and commodity parameters and the back-test set: capex by component, fixed and energy
costs, tariffs actually charged, monthly utilisation, users, failures and their causes. Sources: operators under
data-sharing agreements; Efficiency for Access Kenya cold chain market assessment (2023) tables; World Bank/FAO
Kenya and Rwanda agro-logistics study (2023).

## 3. Production and marketing by county

Feeds `supply.csv`. Sources: KNBS National Agriculture Production Report 2025 county tables; AFA horticulture
statistics; Kenya Dairy Board milk intake by county or collection centre; State Department for Fisheries landings
by beach management unit; KNBS livestock data. Distribute county totals to supply points with MapSPAM 2020
(about 10 km, CC BY 4.0) or known collection points, and record the resolution in the config.

## 4. Prices and seasonality

KAMIS wholesale prices and supply volumes by market and month, five years if available, exported as CSV.
Sets price, capturable spread and harvest calendars.

## 5. Candidate sites

Feeds `sites.csv`: markets, collection and bulking centres, BMU landing sites, packhouses, trading centres and
planned aggregation parks, with grid connection, outage history (Kenya Power by feeder if obtainable), land
status and whether a buyer has been identified.

## 6. Travel time

Malaria Atlas Project motorised friction surface (2020, CC BY 4.0) or an OSRM build on OpenStreetMap for Kenya,
to produce a supply-point by site travel time matrix passed to the model as an override.

## 7. Health facilities and cold chain equipment

Feeds `facilities.csv` and `service_centres.csv`: Kenya Master Health Facility List (public), births by facility
catchment (WorldPop or KHIS), CCE inventory with functional status and facility power hours (restricted; request
through the National Vaccines and Immunization Programme), zero-dose estimates (DHS 2022, WUENIC), and locations
of refrigeration technicians or county cold chain officers.

## 8. Expert elicitation

A short structured elicitation (SHELF or Delphi) with operators, the Task Force and county officers for adoption
share, willingness-to-pay share, catchment by commodity, distance decay and the soft-criteria weights. The weights
must be registered before anyone sees a map (see `docs/governance.md`).

## 9. Back-test list

Named hubs known to be working and known to be idle or failed, with location, opening date, technology and status.
This is what turns the tool from plausible to validated.
