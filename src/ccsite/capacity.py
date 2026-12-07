"""Capacity rationing when a hub is offered more than it can hold.

An operator with a full room takes the produce that pays most per tonne-day
first (for example fish before potatoes). Proportional scaling would let
low-value, long-stay produce crowd out high-value produce and understate
revenue; ignoring capacity would overstate it.
"""
from __future__ import annotations

import numpy as np

from .config import DAYS_PER_MONTH


def fill_by_priority(flows: np.ndarray, hold: np.ndarray, margin_per_t: np.ndarray, cap: np.ndarray) -> np.ndarray:
    """Accepted inflows.

    flows: [n, c, t] tonnes offered per month
    hold: [c] holding days
    margin_per_t: [n, c] operator margin per tonne stored
    cap: [n, t] maximum average occupancy, tonnes
    """
    n, nc, nt = flows.shape
    margin_td = margin_per_t / hold[None, :]
    order = np.argsort(-margin_td, axis=1)                         # [n, c] best first
    occ_per_t = hold / DAYS_PER_MONTH                              # occupancy tonnes per tonne inflow
    out = np.zeros_like(flows)
    rows = np.arange(n)
    for t in range(nt):
        remaining = cap[:, t].astype(float).copy()
        for r in range(nc):
            c = order[:, r]
            offered_occ = flows[rows, c, t] * occ_per_t[c]
            take_occ = np.minimum(offered_occ, np.clip(remaining, 0, None))
            # never accept loss-making produce
            take_occ = np.where(margin_td[rows, c] > 0, take_occ, 0.0)
            out[rows, c, t] = np.where(occ_per_t[c] > 0, take_occ / occ_per_t[c], 0.0)
            remaining -= take_occ
    return out
