# Methods

Notation: supply point i, candidate site j, technology k, commodity c, month t. Money is in local currency.

## 1. Screening (non-compensatory)

A site is excluded, with the reason recorded, if any of these hold: travel time to an all-weather road above
the limit; inside a protected area; flood-prone; security index above the limit; adopting cold-responsive
surplus within the catchment below the minimum; or, for profiles that require it, no committed buyer.
These are rules, not weighted criteria: a strong score elsewhere must not buy back a fatal flaw.

## 2. Demand

Monthly potential storage demand:

    S[i,c,t] = P[i,c] * m_c * r_c * a_c * s[c,t]

P is annual production, m the marketed share, r the cold-responsive share, a the adoption share (owners who
would pay for storage at all) and s the normalised harvest calendar. Production is never used as demand.

Existing operational hubs h take a Huff share first:

    share[i,h,c,t] = A_h exp(-beta T[i,h,t]) / (sum_h' A_h' exp(-beta T[i,h',t]) + U)

with attractiveness A proportional to capacity and outside option U (selling fresh, storing at home). Each
hub's absorbed volume is capped at its monthly capacity in tonne-days. Non-operational hubs absorb nothing.

Residual demand R[i,c,t] = S - absorbed. A single new hub j could capture at most

    ceiling[i,j,t] = g_j exp(-beta T[i,j,t]) / (exp(-beta T[i,j,t]) + U),   T within the catchment,

where g_j is 1 with a committed buyer and a lower multiplier without one.

Travel time T: great-circle distance times a circuity factor, at speeds set by the paved share, with a
rainy-season slowdown on unpaved roads. This is a placeholder for a friction surface or road router.

## 3. Unit economics

For user value per tonne v_c = dL_c p_c + spread_c - handling_c (dL is avoided loss share), the fee collected
per tonne is min(tariff_c * holding_c, theta * v_c). theta is the share of value a user will pay (the price side
of willingness to pay; adoption a is the quantity side).

Operator variable cost per tonne: energy (kWh per tonne-day x holding days x energy price) plus spoilage
liability for grid rooms when daily outage hours exceed holdover. Solar rooms have no marginal energy cost but
their capacity is derated in months when site yield (rainy months lose about 15 percent) falls below design yield.
Technologies list the commodities they can store (cold rooms do not store milk; milk coolers store only milk).

Annualised fixed cost: net capex x CRF(r, lifetime) + fixed opex + average currency loss on the dollar share
of financing, where CRF(r, n) = r(1+r)^n / ((1+r)^n - 1).

## 4. Optimisation (multi-period capacitated facility location)

Variables: y[j,k] binary; x[i,j,c,t] and z[j,k,c,t] continuous tonnes per month.

    maximise   rho * sum margin[j,k,c] z[j,k,c,t] - sum F_k y[j,k]          (return)
           or  sum dL_c z[j,k,c,t]                                            (impact)
    s.t.       sum_k y[j,k] <= 1 for each site and technology family
               sum_j x[i,j,c,t] <= R[i,c,t]
               0 <= x[i,j,c,t] <= ceiling[i,j,t] R[i,c,t]
               sum_i x[i,j,c,t] = sum_k z[j,k,c,t]
               sum_c z[j,k,c,t] holding_c / 30.4 <= cap[j,k,t] y[j,k]
               rho * sum_{c,t} margin z >= (1 + buffer) F_k y[j,k]   for each built unit (j,k)
               optional budget, maximum sites, minimum sites per county group

rho is the present-value-weighted average ramp-up multiplier over the horizon. Technology families are groups of
technologies that store the same commodities; families must store disjoint sets, so a site can host a cold room
and a milk cooler without counting the same tonnes twice. If a coverage rule makes the problem infeasible, the
run reports it and solves without the rule rather than recommending sites that cannot pay their way.

Return-impact frontier: maximise annual profit + w x tonnes of loss avoided for a geometric grid of w, then the
pure impact solve. w reads directly as the price of impact.

## 5. Behavioural evaluation

The optimiser assumes flows go where they maximise its objective. The evaluator instead allocates residual demand
among the opened hubs by Huff shares (including the outside option), then rations capacity by margin per
tonne-day (a full room takes fish before potatoes and never accepts loss-making produce). Reported:

- utilisation = average occupancy / nominal capacity, by month and on average;
- optimism gap = 1 - behavioural throughput / optimiser throughput;
- break-even utilisation u* = B / A, with A = margin per tonne-day x capacity x 365 x sum_t ramp_t d_t and
  B = net capex + PV(fixed opex + currency loss) + PV(replacements) - PV(salvage); this ignores tax;
- NPV, IRR, simple payback, minimum DSCR for the loan share, levelised cost of cooling per tonne-day;
- impact accounts: tonnes of loss avoided, value retained, user equivalents, women user equivalents, energy
  emissions, refrigerant leakage emissions (charge x leak rate x GWP), and optionally emissions embodied in
  food loss avoided. Accounts are not summed.

Behavioural repair: if any unit falls below break-even utilisation, the one furthest below is dropped and the
portfolio is re-evaluated (its neighbours gain users), until every unit clears break-even. The optimiser's
original selection is kept in `optimiser_selection.csv` and the dropped units are listed in the warnings.
Disable with `--no-repair`.

For non-commercial profiles, the portfolio is also evaluated at commercial terms. The concession needed is the
negative of commercial NPV divided by gross capex, floored at zero. A site with positive commercial NPV does not
need concessional finance.

## 6. Uncertainty

Monte Carlo draws: supply and price multipliers are lognormal with a Gaussian copula correlation (default -0.5);
theta ~ Beta; distance decay, outage and currency depreciation uniform; capex triangular; discount rate uniform
around the profile rate. For each draw the portfolio is re-evaluated. Outputs: P(NPV > 0), NPV P10/P50/P90,
P(U > u*) by site, and portfolio NPV and IRR distributions.

Sobol indices (Saltelli sampling via SALib) on portfolio NPV. Use a base sample of 128 or more for stable
indices; the confidence column shows when the sample is too small.

Selection frequency: the full optimisation is re-solved under sampled scenarios (2 percent MIP gap); a site
chosen only in the base case is fragile.

## 7. Soft criteria

Criteria are min-max normalised. SMAA draws weights from a Dirichlet distribution centred on the registered
weights (concentration 50) and reports, for each site, the probability of rank 1, of the top three and the
expected rank. The weight-shift diagnostic solves a linear programme for the smallest L1 change in weights that
puts a target site first. Criteria pairs with absolute correlation above 0.7 are flagged as double counting.

## 8. Aggregation

Each candidate is also evaluated alone with its best technology. County roll-ups report the number of viable
sites, the best site and its NPV, the mean and 90th percentile, and the share of residual surplus within reach of
a viable site. A hidden hotspot is a county with a negative mean but a viable best site. Kendall's tau between
the mean-based and best-based county rankings is written to the manifest; counties moving five or more places
are named in the warnings.

## 9. Vaccine module

Gap facilities are immunising facilities without functional WHO PQS equipment. Technology: ILR where mains power
is available for at least 8 hours a day, otherwise solar direct drive. Priority weight = births x (1 + w x
zero-dose share). Technician service centres are placed with a maximal covering model: maximise births at
facilities within the travel limit (worst month) subject to a maximum number of centres.

## 10. Confidence

Each data layer has a quality rating and vintage. Score = geometric mean of quality x (1 - 0.05)^age, with
synthetic layers capped at 0.2 and a 25 percent uplift for ground-truthed sites. Bands: low below 0.4, medium
below 0.7, high otherwise.
