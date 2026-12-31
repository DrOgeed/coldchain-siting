# Changelog

## Unreleased

- Research review and notes in `docs/research/` updated to match the version 0.2 data: county production coverage, the
  location of the county vaccine file, and which sources have not been reviewed. No model inputs or results changed.

## 0.2.0 (2026-12-07)

- Sourced Kenya configuration (`config/kenya.yaml`) and inputs (`data/kenya/`): county potato (2023), milk and
  meat (2021) and fish (2023) production from the MoALD National Agriculture Production Report; avocado, mango and
  tomato from USDA GAIN and TechnoServe; 39 existing cold assets with sources and operating probabilities;
  electricity, diesel, lending rate and exchange rate as of late 2026; tariffs, losses and capex from Efficiency for
  Access, World Bank/ESMAP, IFPRI, Duke, WRI and operators; county vaccine data for all 47 counties.
- Existing hubs accept `p_operational`, so assets of uncertain status count in proportion to the chance they run.
- Vaccine module aggregate mode for county-level facility data.
- Research review and notes in `docs/research/`.

## 0.1.0 (2026-12-07)

First release. Demo data only.

- Five-layer engine: screening, demand with existing-capacity competition, multi-period capacitated facility
  location with technology choice (HiGHS), behavioural evaluation with cash flows and separate impact accounts,
  and uncertainty (Monte Carlo, Sobol, re-optimisation robustness, return-impact frontier).
- Soft criteria with SMAA and a weight-shift diagnostic.
- County roll-ups that flag hidden hotspots and ranking instability.
- Vaccine cold chain module: facility gaps, ILR or SDD rule, technician service centre placement.
- Stakeholder profiles for investor, start-up, DFI and government; Markdown reports; Streamlit app.
- Kenya demo configuration and synthetic data generator; 17 tests; CI workflow.
