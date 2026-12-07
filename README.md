# coldchain-siting

Open decision support for deciding **where to build cold chain hubs, what kind and how big**, for investors,
start-ups, development finance institutions and governments in sub-Saharan Africa. It starts with Kenya's
47 counties and covers agricultural perishables (vegetables, fruit, potatoes, dairy, fish, meat) plus the
vaccine cold chain.

> **Status: v0.2.** `config/kenya.yaml` runs on sourced Kenyan data: county production of potatoes, milk, meat,
> avocado and fish from government and donor statistics, 39 existing cold assets with operating status, current
> energy, finance and tariff figures, and county vaccine data for all 47 counties. Where no Kenyan figure exists
> the config uses a labelled prior. See [data/kenya/README.md](data/kenya/README.md) for every source and gap, and
> [docs/research/kenya_data_review_2026-12.md](docs/research/kenya_data_review_2026-12.md) for the evidence review.
> `config/kenya_demo.yaml` keeps the synthetic demo for testing.

## Why another tool

Most siting studies rank areas with a weighted map: production, population and roads, each given a weight.
That approach has recommended many of the cold stores that now stand idle in the region. A cold room fails
when it is not used, and it is not used when:

- produce volume is counted instead of produce whose owners will actually pay for storage,
- an existing cold store nearby is ignored,
- the harvest lasts three months and the room stands empty for nine,
- the fee assumed is more than the cooling is worth to the user,
- nobody has agreed to buy what comes out of the room,
- power is unreliable and the room has a few hours of holdover,
- one county average hides the single place where a hub works.

This tool models each of those directly, then states how likely each recommendation is to hold.

## What it answers

| Who | Question | Main outputs |
|---|---|---|
| Investor or lender | Where is risk-adjusted return highest? | NPV and IRR ranges, P(NPV > 0), break-even utilisation vs expected utilisation, minimum DSCR, drivers of risk |
| Start-up or operator | Which site, technology and commodity mix first? | Seasonal utilisation curve, demand turned away, cost of cooling per tonne-day, need for a buyer |
| County or national government | Where should public money go, and what should it not fund? | Sites that pay their way with a subsidy, coverage of arid counties, "do not build without a buyer" list, county view by best site |
| DFI or donor | Is concessional money additional, and what does impact cost? | NPV at commercial terms, concession needed, impact accounts, price of impact along the return-impact frontier |
| Ministry of Health, UNICEF, Gavi | Which facilities lack working vaccine fridges, and where do technicians need to be? | Facility gaps, ILR vs solar direct drive, technician service centres that maximise births within reach |

## How it works

Five layers, each answering one question:

1. **Screening.** Hard exclusions with recorded reasons: flood-prone, protected, insecure, too far from an
   all-weather road, too little surplus within reach, and (for some profiles) no committed buyer.
2. **Demand.** Production becomes storage demand in explicit steps: marketed share, cold-responsive share,
   adoption share, harvest calendar. Existing operational cold stores take their share first, capped at their
   own capacity. A new hub can capture what is left according to distance, the option of not using cold
   storage, and whether it has a committed buyer.
3. **Optimisation.** A mixed-integer model picks sites and technologies (solar rooms, grid rooms, hybrid rooms,
   large stores, milk coolers) month by month, with capacity limits, solar derating in rainy months, a rule
   that every unit must pay its way, and optional budget, site and coverage constraints. Solved with HiGHS.
4. **Evaluation.** The chosen portfolio is re-run with users choosing hubs by distance rather than as the
   optimiser assumed, and with full rooms taking the produce that pays most first. Cash flows include ramp-up,
   replacements, salvage and currency loss on dollar debt. Impact is reported in separate accounts (food loss
   avoided, users, women users, energy and refrigerant emissions) that are never added together.
5. **Uncertainty.** Monte Carlo over supply, prices (negatively correlated with supply), willingness to pay,
   distance decay, capex, discount rate, outages and exchange rate; Sobol indices for what drives the spread;
   re-optimisation across scenarios to show how often each site is chosen; a weighted-sum return-impact frontier.

Non-monetised criteria (equity, food insecurity, climate vulnerability, women's participation) are handled
separately with SMAA, plus a diagnostic that reports how far the registered weights would have to move to put a
given site first. Every run writes a manifest with data hashes, config hash, seed and weights used.

Details and equations: [docs/methods.md](docs/methods.md). Every parameter and its source:
[docs/assumptions.md](docs/assumptions.md). Known limits: [docs/model_card.md](docs/model_card.md).

## Quick start

```bash
git clone https://github.com/DrOgeed/coldchain-siting.git
cd coldchain-siting
pip install -e ".[app,dev]"

python scripts/make_demo_data.py          # regenerate the synthetic demo inputs
pytest                                    # 20 tests, a few seconds

python scripts/build_kenya_inputs.py     # rebuild Kenya inputs from data/kenya/raw/

ccsite profiles --config config/kenya.yaml
ccsite run --config config/kenya.yaml --profile government --mc 200 --out outputs/government
ccsite run --config config/kenya.yaml --profile investor --mc 300 --sobol 64 --reopt 10 --pareto 5 --out outputs/investor

streamlit run app/streamlit_app.py        # interactive view
```

Each run writes CSV tables, `report.md` and `run_manifest.json` to the output folder.

## Adding a country or real data

All country-specific values sit in one YAML file (`config/kenya.yaml` is the template) and a set of CSV
tables with fixed columns (`src/ccsite/data.py` lists them). A new country needs a YAML file and those tables;
no engine code changes. Replace `travel_minutes` with a friction-surface or road-network matrix for decisions.

## Repository layout

```
config/            country configuration (parameters, profiles, data paths)
data/reference/    real reference data (county list and headquarters)
data/kenya/         sourced Kenya inputs, raw tables and build notes
data/demo/         synthetic demo inputs
scripts/           demo data generator
src/ccsite/        model engine
app/               Streamlit front end
docs/              methods, assumptions, model card, data requests, governance
tests/             unit and end-to-end tests
```

## License

Code: Apache License 2.0 (see `LICENSE`). Documentation and model outputs: Creative Commons Attribution 4.0
(see `LICENSE-docs`). Upstream data keep their own licences; see the data catalogue in each config.

## Citation

See `CITATION.cff`.

## Author

Edwin Mwema Ogeto
