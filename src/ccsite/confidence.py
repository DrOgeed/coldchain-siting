"""Data confidence score attached to every output.

score = geometric mean over data layers of quality * (1 - decay) ** age,
with synthetic layers capped at 0.2, raised for sites that have been ground
truthed. Bands: low < 0.4 <= medium < 0.7 <= high.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from .config import CountryConfig


def layer_scores(cfg: CountryConfig, today: date | None = None) -> pd.DataFrame:
    year = (today or date.today()).year
    rows = []
    for layer in cfg.data_layers:
        age = max(0, year - layer.vintage_year)
        s = layer.quality * (1 - cfg.confidence_decay_per_year) ** age
        if layer.synthetic:
            s = min(s, 0.2)
        rows.append({"layer": layer.name, "source": layer.source, "license": layer.license,
                     "vintage_year": layer.vintage_year, "age_years": age, "synthetic": layer.synthetic,
                     "effective_resolution": layer.effective_resolution, "score": round(s, 3)})
    return pd.DataFrame(rows)


def band(score: float) -> str:
    return "low" if score < 0.4 else ("medium" if score < 0.7 else "high")


def site_confidence(cfg: CountryConfig, sites: pd.DataFrame, today: date | None = None) -> pd.Series:
    ls = layer_scores(cfg, today)
    base = float(np.exp(np.log(np.clip(ls["score"], 1e-3, 1)).mean())) if len(ls) else 0.1
    gt = sites["ground_truthed"].to_numpy() if "ground_truthed" in sites else np.zeros(len(sites))
    return pd.Series(np.clip(base * np.where(gt == 1, 1.25, 1.0), 0, 1), index=sites.index)
