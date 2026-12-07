# Contributing

Contributions of data, methods and code are welcome.

## Data

The most useful contributions are records of existing cold rooms, operator cost and utilisation figures, and
named hubs that are working or idle (for back-testing). Open an issue with the "data" label describing the source
and licence. Do not commit restricted or personal data.

## Code

1. Open an issue first for anything beyond a small fix.
2. Keep country-specific values in config files, not in `src/`.
3. Add or update tests; `pytest` must pass.
4. Changes to default parameters or weights follow `docs/governance.md`: state the evidence, rerun the reference
   profiles and include the change in results.

## Style

Plain language in documentation. Numbers in reports carry their units and their uncertainty.
