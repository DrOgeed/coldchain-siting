"""Soft criteria that cannot be priced: SMAA and a weight-manipulation diagnostic.

Weighted scores are used only for criteria with no defensible money value
(equity, food insecurity, climate vulnerability). Two protections:

1. Stochastic Multicriteria Acceptability Analysis (SMAA): weights are drawn
   around the pre-registered weights and every site gets a probability of
   each rank, instead of one rank that depends on one weight vector.
2. ``weight_shift_to_rank_first``: the smallest change to the registered
   weights that would put a given site first. If a tiny shift flips the
   ranking, the ranking is fragile; if someone's preferred site needs a
   large shift, that is visible.
"""
from __future__ import annotations

from typing import Dict

import numpy as np
import pandas as pd
from scipy.optimize import linprog


def normalise(df: pd.DataFrame, criteria) -> np.ndarray:
    X = df[list(criteria)].to_numpy(dtype=float)
    lo, hi = X.min(axis=0), X.max(axis=0)
    rng = np.where(hi > lo, hi - lo, 1.0)
    return (X - lo) / rng


def correlation_audit(df: pd.DataFrame, criteria, threshold: float = 0.7) -> pd.DataFrame:
    """Pairs of criteria that are so correlated they would be double counted."""
    c = df[list(criteria)].corr().abs()
    rows = []
    names = list(criteria)
    for a in range(len(names)):
        for b in range(a + 1, len(names)):
            if c.iloc[a, b] > threshold:
                rows.append({"criterion_a": names[a], "criterion_b": names[b], "abs_corr": c.iloc[a, b]})
    return pd.DataFrame(rows)


def smaa(df: pd.DataFrame, weights: Dict[str, float], id_col: str = "site_id", n: int = 5000,
         concentration: float = 50.0, seed: int = 3) -> pd.DataFrame:
    crit = list(weights)
    X = normalise(df, crit)
    w0 = np.array([weights[c] for c in crit], float)
    w0 = w0 / w0.sum()
    rng = np.random.default_rng(seed)
    W = rng.dirichlet(w0 * concentration, size=n)       # [n, criteria]
    scores = X @ W.T                                    # [sites, n]
    ranks = (-scores).argsort(axis=0).argsort(axis=0) + 1
    m = len(df)
    out = pd.DataFrame({id_col: df[id_col].to_numpy()})
    out["score_registered_weights"] = X @ w0
    out["rank_registered_weights"] = (-out["score_registered_weights"]).rank(method="min").astype(int)
    out["p_rank_1"] = (ranks == 1).mean(axis=1)
    out["p_top_3"] = (ranks <= min(3, m)).mean(axis=1)
    out["expected_rank"] = ranks.mean(axis=1)
    return out.sort_values("expected_rank").reset_index(drop=True)


def weight_shift_to_rank_first(df: pd.DataFrame, weights: Dict[str, float], target_id: str,
                               id_col: str = "site_id") -> Dict[str, object]:
    """Minimum L1 change in weights (on the simplex) that makes ``target_id`` score highest.

    LP: minimise sum(d+ + d-) subject to w = w0 + d+ - d-, sum(w) = 1, w >= 0,
    (x_target - x_other) . w >= 0 for every other site.
    """
    crit = list(weights)
    X = normalise(df, crit)
    w0 = np.array([weights[c] for c in crit], float)
    w0 = w0 / w0.sum()
    ids = df[id_col].to_numpy()
    t = int(np.flatnonzero(ids == target_id)[0])
    k = len(crit)
    # variables: w (k), dp (k), dm (k)
    c = np.concatenate([np.zeros(k), np.ones(k), np.ones(k)])
    A_eq = np.zeros((k + 1, 3 * k)); b_eq = np.zeros(k + 1)
    for i in range(k):
        A_eq[i, i] = 1; A_eq[i, k + i] = -1; A_eq[i, 2 * k + i] = 1; b_eq[i] = w0[i]
    A_eq[k, :k] = 1; b_eq[k] = 1
    others = [o for o in range(len(ids)) if o != t]
    A_ub = np.zeros((len(others), 3 * k)); b_ub = np.zeros(len(others))
    for r, o in enumerate(others):
        A_ub[r, :k] = -(X[t] - X[o])
    res = linprog(c, A_ub=A_ub if len(others) else None, b_ub=b_ub if len(others) else None,
                  A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * (3 * k), method="highs")
    if not res.success:
        return {"feasible": False, "l1_shift": np.inf, "weights": None}
    w = res.x[:k]
    return {"feasible": True, "l1_shift": float(np.abs(w - w0).sum()),
            "weights": dict(zip(crit, np.round(w, 4)))}
