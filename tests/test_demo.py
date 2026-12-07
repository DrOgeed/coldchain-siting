"""Smoke test on the Kenya demo dataset (synthetic)."""
from pathlib import Path

from ccsite.pipeline import RunOptions, run

ROOT = Path(__file__).resolve().parents[1]


def test_kenya_demo_government_profile():
    res = run(ROOT / "config" / "kenya_demo.yaml", RunOptions(profile="government", time_limit=60),
              log=lambda *_: None)
    port = res.outputs["portfolio"]
    assert len(port) > 0
    assert (port.anchor_offtaker == 1).all()  # government profile requires a committed buyer
    assert any("DEMO DATA" in w for w in res.warnings)
    roll = res.outputs["county_rollup"]
    assert roll.county.nunique() == 47
    assert "health_county_summary" in res.outputs
