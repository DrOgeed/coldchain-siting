# Governance and transparency

A siting tool used for public money and investment attracts pressure to produce a chosen answer. These rules
make that visible.

## Defaults and weights

1. Default parameters and soft-criteria weights live in the country config, under version control.
2. Weights are elicited before any map or ranking is shown, and recorded with `weights_registered_by` and
   `weights_registered_on`. Every run's manifest records which weights it used.
3. Any change to defaults goes through a pull request that states the reason and the evidence, and includes the
   change in results (rerun the reference profiles and attach the diff of the portfolio and county roll-up).
4. Anyone proposing a change to defaults declares any interest in a site, county, operator or supplier affected.
5. Users can run with their own config, but the manifest records its hash and the weights used, so a run with
   unregistered weights can always be identified. The weight-shift diagnostic shows how far the registered weights
   would have to move to put any recommended site first.

## Data

1. Every data layer is listed in the config with source, licence, vintage, effective resolution and a quality
   score. Synthetic layers are marked and capped in the confidence score.
2. Restricted data (KHIS, CCE inventories, DHS microdata, ACLED, operator data) is never committed. Only loader
   scripts and derived aggregates that the licence allows are published.
3. OpenStreetMap-derived databases are ODbL and kept separate from Apache-licensed code.
4. Corrections to data are raised as issues with the "data correction" label and evidence.

## Releases

1. Each release tags the code, config and data versions, and lists changes to defaults.
2. Reference runs for each stakeholder profile are regenerated for every release.
3. An independent methods review is invited once a year.

## Suggested technical committee

Representatives of the Cooling and Cold Chain Task Force, MoALD, Ministry of Health (NVIP), county governments,
operators, a DFI and an academic institution. The committee approves defaults and weights; it does not approve
individual site recommendations.
