"""Smoke test on the sourced Kenya configuration."""
from pathlib import Path

from ccsite.pipeline import RunOptions, run

ROOT = Path(__file__).resolve().parents[1]


def test_kenya_sourced_government_profile():
    res = run(ROOT / "config" / "kenya.yaml", RunOptions(profile="government", time_limit=60), log=lambda *_: None)
    port = res.outputs["portfolio"]
    assert len(port) > 0 and (port.anchor_offtaker == 1).all()
    assert not any("DEMO DATA" in w for w in res.warnings)
    assert res.outputs["health_county_summary"].county.nunique() == 47
