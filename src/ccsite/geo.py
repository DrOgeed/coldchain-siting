"""Travel time between supply points, hubs and facilities.

The built-in estimator is a transparent fallback: great-circle distance times
a road circuity factor, at speeds that depend on the paved share of the route,
with a rainy-season slowdown on unpaved roads. It is deliberately simple and
will under-state remote travel times in rugged terrain.

For decisions, replace it with a friction-surface or network router
(Malaria Atlas Project friction rasters, r5py or OSRM on OpenStreetMap) by
passing a precomputed matrix to ``travel_minutes(..., override=...)``.
"""
from __future__ import annotations

from typing import Optional

import numpy as np

from .config import MONTHS, Spatial

EARTH_RADIUS_KM = 6371.0088


def haversine_km(lat1, lon1, lat2, lon2) -> np.ndarray:
    lat1, lon1, lat2, lon2 = (np.radians(np.asarray(x, dtype=float)) for x in (lat1, lon1, lat2, lon2))
    dlat = lat2[None, :] - lat1[:, None]
    dlon = lon2[None, :] - lon1[:, None]
    a = np.sin(dlat / 2) ** 2 + np.cos(lat1)[:, None] * np.cos(lat2)[None, :] * np.sin(dlon / 2) ** 2
    return 2 * EARTH_RADIUS_KM * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def travel_minutes(
    lat_a, lon_a, paved_a, lat_b, lon_b, paved_b, spatial: Spatial, override: Optional[np.ndarray] = None
) -> np.ndarray:
    """Return travel time in minutes with shape [a, b, month].

    ``override`` may be a [a, b] or [a, b, month] matrix from a proper router.
    """
    if override is not None:
        ov = np.asarray(override, dtype=float)
        if ov.ndim == 2:
            ov = np.repeat(ov[:, :, None], MONTHS, axis=2)
        return ov
    d = haversine_km(lat_a, lon_a, lat_b, lon_b) * spatial.circuity
    p = 0.5 * (np.asarray(paved_a, float)[:, None] + np.asarray(paved_b, float)[None, :])
    out = np.empty(d.shape + (MONTHS,))
    for m in range(MONTHS):
        slow = spatial.rainy_unpaved_slowdown if (m + 1) in spatial.rainy_months else 1.0
        hours = d * (p / spatial.speed_kmh_paved + (1 - p) * slow / spatial.speed_kmh_unpaved)
        out[:, :, m] = hours * 60.0
    return out
