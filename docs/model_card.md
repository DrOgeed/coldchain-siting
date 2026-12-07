# Model card

## Intended use

Screening and comparing candidate sites, technologies and portfolios for cold chain investment, and stating how
likely each option is to hold up. Users: investors, lenders, operators, county and national governments,
development finance institutions, donors and health supply chain planners.

## Not intended for

- Final investment decisions without site visits, signed offtake or user commitments, and due diligence.
- Ranking counties by a single score.
- Estimating carbon credits. Avoided food loss emissions are off by default and methodologically immature.
- Any decision based on the shipped demo data, which is synthetic.

## Main outputs to trust most and least

| Most decision-relevant | Least reliable today |
|---|---|
| P(utilisation > break-even), P(NPV > 0) | Point NPV and IRR |
| Which inputs drive the spread (Sobol) | Absolute impact totals |
| Whether a site still wins across scenarios | Travel times from the built-in estimator |
| Screening reasons and "needs a buyer" flags | Soft-criteria ranks with placeholder weights |

## Known limitations of v0.2

1. **Supply is placed at one point per county** (the county headquarters) in the Kenya config. Within-county
   distances are therefore ignored, which overstates how much produce a hub at the headquarters can reach. Results
   for v0.2 rank counties and site types better than they price individual sites; IRRs above about 40 percent
   should be read as a sign that a prior (adoption, capex of grid rooms) is optimistic, not as an expected return.
2. **Travel time** is a straight-line estimate with road factors. It under-states remote and rugged travel.
   Replace with a friction surface or road router before use.
3. **Only a partial inventory of existing cold rooms** exists (39 assets in v0.2, many national networks unplaced).
   The tool can only subtract what it is given. Missing competitors make every site look better than it is.
4. **Adoption, willingness to pay and distance decay** are the least known and most influential parameters
   (they dominate the Sobol indices in the demo). They need operator data or expert elicitation.
5. **Reefer transport and last-mile logistics** enter only through capture and handling costs; there is no
   explicit transport network or hub-and-spoke tier yet.
6. **One technology per site per family.** Mixed rooms at one site, staged expansion and relocation of mobile
   units over seasons are not optimised; relocatable units are flagged only.
7. **Optimiser optimism.** The optimiser places flows where they serve its objective. The behavioural evaluation
   corrects this and reports the gap; sites with large gaps need committed volumes.
8. **Tax** is a flat rate on operating profit after straight-line depreciation and is excluded from break-even.
9. **Climate change** scenarios (production shifts, heat load) are not yet in the model.
10. **Political economy, land tenure and governance** are represented only through screening flags, the buyer
   requirement and soft criteria.
11. **Vaccine module** places technician centres and equipment by rule; it does not simulate distribution
    schedules or stock (use HERMES-type simulation for that).

## Validation status

- Unit and end-to-end tests cover the accounting identities (capital recovery factor, break-even utilisation
  giving zero NPV, no double counting of supply, budget and capacity limits, technology compatibility, priority
  rationing, hidden hotspot detection, SMAA and the weight-shift diagnostic, vaccine technology rule).
- Not yet back-tested. Planned: score known working and idle hubs (including stalled public stores and aggregation
  parks) and require separation (AUC above 0.75) before any real-data release.
- Not yet ground-truthed. Planned: rapid appraisal of 30 to 50 top-ranked and 10 low-ranked candidates.

## Ethical considerations

Recommendations can steer public money towards places that are already better served. The tool reports equity
criteria separately, supports minimum coverage rules, and states when such rules cannot be met with sites that
pay their way, so the subsidy needed is explicit rather than hidden.
