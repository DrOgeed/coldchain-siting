"""Layer 5: uncertainty, sensitivity and robustness.

* Monte Carlo over the inputs that matter, with surplus and price shocks
  negatively correlated (glut years bring low prices) through a Gaussian copula.
* Sobol indices to show which inputs drive the spread in portfolio NPV.
* Re-optimisation under sampled scenarios to measure how often each site is
  chosen, so a site that wins only in the base case is visible as fragile.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional, Sequence

import numpy as np
import numpy_financial as npf
import pandas as pd
from scipy import stats

from .config import CountryConfig, StakeholderProfile
from .data import Inputs
from .demand import build_demand
from .economics import build_unit_economics
from .evaluate import evaluate_portfolio
from .geo import travel_minutes

PARAMS = ["surplus_mult", "price_mult", "theta", "beta_mult", "capex_mult", "discount_rate",
          "outage_mult", "fx_depreciation"]


def sample_parameters(cfg: CountryConfig, profile: StakeholderProfile, n: int,
                      rng: np.random.Generator) -> pd.DataFrame:
    u = cfg.uncertainty
    cov = np.array([[1.0, u.surplus_price_correlation], [u.surplus_price_correlation, 1.0]])
    z = rng.multivariate_normal([0, 0], cov, size=n)
    surplus = np.exp(u.surplus_sigma * z[:, 0] - 0.5 * u.surplus_sigma ** 2)
    price = np.exp(u.price_sigma * z[:, 1] - 0.5 * u.price_sigma ** 2)
    theta = rng.beta(u.theta_alpha, u.theta_beta, size=n)
    beta = rng.uniform(*u.beta_range, size=n)
    lo, mode, hi = u.capex_triangular
    capex = rng.triangular(lo, mode, hi, size=n)
    dr = profile.discount_rate + rng.uniform(-u.discount_rate_spread, u.discount_rate_spread, size=n)
    outage = rng.uniform(*u.outage_multiplier_range, size=n)
    fx = rng.uniform(*u.fx_depreciation_range, size=n)
    return pd.DataFrame({"surplus_mult": surplus, "price_mult": price, "theta": theta, "beta_mult": beta,
                         "capex_mult": capex, "discount_rate": dr, "outage_mult": outage,
                         "fx_depreciation": fx})


def _travel(cfg: CountryConfig, inputs: Inputs) -> np.ndarray:
    pts, s = inputs.supply_points, inputs.sites
    return travel_minutes(pts.lat, pts.lon, pts.paved_share, s.lat, s.lon, s.paved_share, cfg.spatial)


def _evaluate_draw(cfg, profile, inputs, travel, open_idx, tech_idx, p: Dict[str, float], compute_irr=False):
    prof = profile.model_copy(update={"discount_rate": float(p["discount_rate"]),
                                      "fx_depreciation_per_year": float(p["fx_depreciation"])})
    dm = build_demand(cfg, inputs, surplus_multiplier=p["surplus_mult"], beta_multiplier=p["beta_mult"],
                      travel_override=travel)
    ue = build_unit_economics(cfg, inputs.sites, prof, theta=p["theta"], price_multiplier=p["price_mult"],
                              capex_multiplier=p["capex_mult"], outage_multiplier=p["outage_mult"])
    return evaluate_portfolio(cfg, prof, inputs.sites, dm, ue, open_idx, tech_idx, compute_irr=compute_irr,
                              with_impact=True), prof


@dataclass
class MonteCarloResult:
    draws: pd.DataFrame            # sampled parameters
    site_summary: pd.DataFrame     # per opened site
    portfolio: pd.DataFrame        # per draw: npv, irr, loss avoided


def monte_carlo(cfg: CountryConfig, profile: StakeholderProfile, inputs: Inputs, open_idx: Sequence[int],
                tech_idx: Sequence[int], n: Optional[int] = None, seed: Optional[int] = None) -> MonteCarloResult:
    n = n or cfg.uncertainty.draws
    if len(open_idx) == 0:
        return MonteCarloResult(pd.DataFrame(), pd.DataFrame(), pd.DataFrame())
    rng = np.random.default_rng(cfg.uncertainty.seed if seed is None else seed)
    draws = sample_parameters(cfg, profile, n, rng)
    travel = _travel(cfg, inputs)
    ns = len(open_idx)
    npv = np.zeros((n, ns)); util = np.zeros((n, ns)); ustar = np.zeros((n, ns)); loss = np.zeros((n, ns))
    port = []
    for d in range(n):
        res, prof = _evaluate_draw(cfg, profile, inputs, travel, open_idx, tech_idx, draws.iloc[d].to_dict())
        s = res.sites
        npv[d], util[d], ustar[d], loss[d] = s.npv_local, s.utilisation, s.breakeven_utilisation, \
            s.food_loss_avoided_t
        # portfolio cash flow and IRR
        cf = _portfolio_cash_flows(cfg, prof, res)
        try:
            irr = float(npf.irr(cf)) if (cf[1:] > 0).any() else np.nan
        except Exception:  # pragma: no cover
            irr = np.nan
        port.append({"npv_local": npv[d].sum(), "irr": irr, "food_loss_avoided_t": loss[d].sum()})
    ids = res.sites
    summary = pd.DataFrame({
        "site_id": ids.site_id, "county": ids.county, "technology": ids.technology,
        "p_npv_positive": (npv > 0).mean(axis=0),
        "npv_p10": np.percentile(npv, 10, axis=0),
        "npv_p50": np.percentile(npv, 50, axis=0),
        "npv_p90": np.percentile(npv, 90, axis=0),
        "utilisation_p50": np.percentile(util, 50, axis=0),
        "p_utilisation_above_breakeven": (util > ustar).mean(axis=0),
        "food_loss_avoided_p50_t": np.percentile(loss, 50, axis=0),
    })
    return MonteCarloResult(draws=draws, site_summary=summary, portfolio=pd.DataFrame(port))


def _portfolio_cash_flows(cfg, prof, res) -> np.ndarray:
    """Portfolio cash flows: the sum of site cash flows (capex, ramp-up, replacements, salvage, FX)."""
    return res.cash_flows.sum(axis=0)


def sobol_analysis(cfg: CountryConfig, profile: StakeholderProfile, inputs: Inputs, open_idx: Sequence[int],
                   tech_idx: Sequence[int], n_base: int = 64, seed: int = 7) -> pd.DataFrame:
    """First-order and total Sobol indices of portfolio NPV."""
    from SALib.analyze import sobol
    from SALib.sample import sobol as sobol_sample

    u = cfg.uncertainty
    bounds = [
        [np.exp(-2 * u.surplus_sigma), np.exp(2 * u.surplus_sigma)],
        [np.exp(-2 * u.price_sigma), np.exp(2 * u.price_sigma)],
        list(stats.beta.ppf([0.02, 0.98], u.theta_alpha, u.theta_beta)),
        list(u.beta_range),
        [u.capex_triangular[0], u.capex_triangular[2]],
        [profile.discount_rate - u.discount_rate_spread, profile.discount_rate + u.discount_rate_spread],
        list(u.outage_multiplier_range),
        list(u.fx_depreciation_range),
    ]
    problem = {"num_vars": len(PARAMS), "names": PARAMS, "bounds": bounds}
    X = sobol_sample.sample(problem, n_base, calc_second_order=False, seed=seed)
    travel = _travel(cfg, inputs)
    Y = np.zeros(len(X))
    for r, row in enumerate(X):
        res, _ = _evaluate_draw(cfg, profile, inputs, travel, open_idx, tech_idx, dict(zip(PARAMS, row)))
        Y[r] = res.sites.npv_local.sum()
    Si = sobol.analyze(problem, Y, calc_second_order=False, print_to_console=False, seed=seed)
    return pd.DataFrame({"parameter": PARAMS, "S1": Si["S1"], "ST": Si["ST"],
                         "ST_conf": Si["ST_conf"]}).sort_values("ST", ascending=False).reset_index(drop=True)


def selection_frequency(cfg: CountryConfig, profile: StakeholderProfile, inputs: Inputs, allowed: np.ndarray,
                        objective: str = "return", n: int = 20, seed: int = 11, time_limit: float = 60.0
                        ) -> pd.DataFrame:
    """Share of sampled scenarios in which each site is selected by the optimiser."""
    from .optimize import solve_siting

    rng = np.random.default_rng(seed)
    draws = sample_parameters(cfg, profile, n, rng)
    travel = _travel(cfg, inputs)
    counts = np.zeros(len(inputs.sites))
    solved = 0
    for d in range(n):
        p = draws.iloc[d]
        prof = profile.model_copy(update={"discount_rate": float(p.discount_rate),
                                          "fx_depreciation_per_year": float(p.fx_depreciation)})
        dm = build_demand(cfg, inputs, p.surplus_mult, p.beta_mult, travel_override=travel)
        ue = build_unit_economics(cfg, inputs.sites, prof, theta=p.theta, price_multiplier=p.price_mult,
                                  capex_multiplier=p.capex_mult, outage_multiplier=p.outage_mult)
        sol = solve_siting(cfg, prof, inputs.sites, dm, ue, allowed, objective, time_limit=time_limit,
                           mip_gap=0.02)
        if sol.status in ("Optimal", "Time limit reached"):
            counts[sol.open_idx] += 1
            solved += 1
    out = inputs.sites[["site_id", "name", "county"]].copy()
    out["selection_frequency"] = counts / max(solved, 1)
    return out.sort_values("selection_frequency", ascending=False).reset_index(drop=True)
