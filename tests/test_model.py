from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from ccsite.aggregate import county_rollup, standalone_opportunity
from ccsite.capacity import fill_by_priority
from ccsite.config import Commodity, load_config
from ccsite.data import load_inputs
from ccsite.demand import build_demand, huff_allocation, monthly_potential
from ccsite.economics import build_unit_economics, crf
from ccsite.evaluate import evaluate_portfolio
from ccsite.finance import site_financials
from ccsite.health import facility_gaps
from ccsite.mcda import smaa, weight_shift_to_rank_first
from ccsite.optimize import solve_siting
from ccsite.pipeline import RunOptions, run, write_outputs
from ccsite.screen import screen_sites


def _setup(path, profile="investor"):
    cfg = load_config(path)
    inp = load_inputs(cfg, Path(path).parent)
    prof = cfg.profiles[profile]
    dm = build_demand(cfg, inp)
    ue = build_unit_economics(cfg, inp.sites, prof)
    allowed = screen_sites(inp.sites, cfg, prof, dm.catchment_residual_t_year())["passed"].to_numpy()
    return cfg, inp, prof, dm, ue, allowed


def test_crf_known_values():
    assert crf(0.10, 10) == pytest.approx(0.162745, rel=1e-5)
    assert crf(0.0, 5) == pytest.approx(0.2)


def test_config_rejects_cooling_that_increases_loss():
    with pytest.raises(ValueError):
        Commodity(name="x", marketed_share=1, cold_responsive_share=1, adoption_share=1, seasonal_profile=[1] * 12,
                  holding_days=1, loss_without_cooling=0.1, loss_with_cooling=0.2, price_per_t=1,
                  capturable_spread_per_t=0, handling_cost_per_t=0, tariff_per_t_day=1,
                  tonnes_marketed_per_user_year=1, women_user_share=0.5)


def test_production_is_not_demand(tiny):
    cfg = load_config(tiny)
    inp = load_inputs(cfg, tiny.parent)
    pot = monthly_potential(cfg, inp)
    veg = cfg.commodities["veg"]
    expected = 6000 * veg.marketed_share * veg.cold_responsive_share * veg.adoption_share
    c = list(cfg.commodities).index("veg")
    assert pot[0, c, :].sum() == pytest.approx(expected)
    assert pot.sum() < inp.supply.production_t_year.sum() * 0.5


def test_screening_removes_flood_prone_site(tiny):
    cfg, inp, prof, dm, ue, allowed = _setup(tiny)
    scr = screen_sites(inp.sites, cfg, prof, dm.catchment_residual_t_year())
    row = scr.set_index("site_id").loc["S3"]
    assert not row.passed and "flood-prone" in row.exclusion_reasons


def test_existing_operational_hub_reduces_residual(tiny):
    cfg = load_config(tiny)
    base = build_demand(cfg, load_inputs(cfg, tiny.parent)).residual.sum()
    for operational, expect_lower in [(0, False), (1, True)]:
        pd.DataFrame([{"hub_id": "H", "county": "A", "lon": 37.01, "lat": 0.01, "capacity_t": 50,
                       "operational": operational, "commodities": "all"}]).to_csv(tiny.parent / "hubs.csv", index=False)
        r = build_demand(cfg, load_inputs(cfg, tiny.parent)).residual.sum()
        assert (r < base - 1) == expect_lower


def test_huff_shares_leave_room_for_outside_option(tiny):
    cfg, inp, prof, dm, ue, allowed = _setup(tiny)
    flows = huff_allocation(dm, np.array([0, 1]), cfg.spatial.outside_option_utility)
    assert np.all(flows.sum(axis=1) <= dm.residual + 1e-9)
    assert flows.sum() < dm.residual.sum()


def test_technology_compatibility(tiny):
    cfg, inp, prof, dm, ue, allowed = _setup(tiny)
    k_room = ue.tech_names.index("room")
    c_milk = list(cfg.commodities).index("milk")
    assert not ue.compatible[k_room, c_milk]
    assert np.all(ue.margin_per_t[:, k_room, c_milk] < 0)


def test_optimiser_respects_supply_capacity_and_viability(tiny):
    cfg, inp, prof, dm, ue, allowed = _setup(tiny)
    sol = solve_siting(cfg, prof, inp.sites, dm, ue, allowed, "return")
    assert sol.status == "Optimal" and sol.open_idx.size > 0
    assert 2 not in sol.open_idx  # screened out
    assert sol.optimiser_throughput_t.sum() <= dm.residual.sum() + 1e-6
    for j, k, thr in zip(sol.open_idx, sol.tech_idx, sol.optimiser_throughput_t):
        # annual throughput cannot exceed what capacity allows
        hold = ue.hold[ue.compatible[k]].min()
        assert thr <= ue.eff_capacity_t[j, k, :].sum() * 30.42 / hold + 1e-6


def test_budget_and_site_cap(tiny):
    cfg, inp, prof, dm, ue, allowed = _setup(tiny, "budgeted")
    sol = solve_siting(cfg, prof, inp.sites, dm, ue, allowed, "impact")
    assert len(sol.open_idx) <= 1
    assert ue.capex_local_net[sol.tech_idx].sum() <= prof.budget_local + 1e-6


def test_breakeven_utilisation_gives_zero_npv():
    from ccsite.config import StakeholderProfile
    prof = StakeholderProfile(name="t", objective="return", discount_rate=0.12, horizon_years=10)
    cap, margin_td = 10.0, 800.0
    capex, opex = np.array([2.0e6]), np.array([2.0e5])
    probe = site_financials(capex, opex, np.array([1e6]), np.array([0.0]), np.array([1e6 / margin_td]),
                            np.array([cap]), np.array([10]), prof, [1.0])
    u = probe.breakeven_utilisation[0]
    occ = u * cap * 365
    at_u = site_financials(capex, opex, np.array([occ * margin_td]), np.array([0.0]), np.array([occ]),
                           np.array([cap]), np.array([10]), prof, [1.0])
    assert abs(at_u.npv[0]) < 1.0


def test_priority_fill_takes_high_margin_first():
    flows = np.zeros((1, 2, 1))
    flows[0, :, 0] = [100.0, 100.0]  # tonnes offered per month
    hold = np.array([30.0, 1.0])
    margin = np.array([[100.0, 1000.0]])  # second commodity pays far more per tonne-day
    cap = np.array([[10.0]])
    out = fill_by_priority(flows, hold, margin, cap)
    occ = (out[0, :, 0] * hold / (365 / 12)).sum()
    assert occ == pytest.approx(10.0)
    assert out[0, 1, 0] == pytest.approx(100.0)


def test_behavioural_evaluation_and_impact_accounts(tiny):
    cfg, inp, prof, dm, ue, allowed = _setup(tiny)
    sol = solve_siting(cfg, prof, inp.sites, dm, ue, allowed, "return")
    ev = evaluate_portfolio(cfg, prof, inp.sites, dm, ue, sol.open_idx, sol.tech_idx)
    s = ev.sites
    assert np.all(s.utilisation <= 0.9 + 1e-9)
    for col in ["food_loss_avoided_t", "energy_emissions_tco2e", "refrigerant_emissions_tco2e", "women_user_equivalents"]:
        assert col in s and np.all(s[col] >= 0)
    assert ev.cash_flows.shape == (len(s), prof.horizon_years + 1)


def test_hidden_hotspot_flagged(tiny):
    cfg, inp, prof, dm, ue, allowed = _setup(tiny)
    opp = standalone_opportunity(cfg, prof, inp.sites, dm, ue, allowed)
    opp.loc[:, "county"] = "A"
    opp.loc[:, "standalone_npv_local"] = [5e6, -9e6, -9e6]
    roll = county_rollup(cfg, opp, dm, inp.sites, inp.supply_points)
    assert bool(roll.set_index("county").loc["A", "hidden_hotspot"])


def test_smaa_and_weight_shift():
    df = pd.DataFrame({"site_id": ["a", "b", "c"], "equity": [1.0, 0.0, 0.5], "food": [1.0, 0.2, 0.4],
                       "women": [0.0, 1.0, 0.5]})
    w = {"equity": 0.5, "food": 0.3, "women": 0.2}
    res = smaa(df, w, n=2000)
    assert res.iloc[0].site_id == "a"
    assert res.p_rank_1.sum() == pytest.approx(1.0)
    top = weight_shift_to_rank_first(df, w, "a")
    assert top["feasible"] and top["l1_shift"] < 1e-6
    other = weight_shift_to_rank_first(df, w, "b")
    assert other["feasible"] and other["l1_shift"] > 0.3


def test_vaccine_technology_rule(tiny):
    cfg = load_config(tiny)
    fac = load_inputs(cfg, tiny.parent).facilities
    g = facility_gaps(cfg, fac).set_index("facility_id")
    assert g.loc["F1", "recommended_technology"] == "ILR"
    assert g.loc["F2", "recommended_technology"] == "SDD"
    assert g.loc["F3", "equipment_cost_usd"] == 0


def test_end_to_end_tiny(tiny, tmp_path):
    res = run(tiny, RunOptions(profile="investor", mc_draws=20, pareto_points=3), log=lambda *_: None)
    out = write_outputs(res, tmp_path / "out")
    assert (out / "report.md").exists() and (out / "run_manifest.json").exists()
    text = (out / "report.md").read_text()
    assert "DEMO DATA" in text
    assert "mc_sites" in res.outputs and res.manifest["demo_data"] is True


def test_operating_probability_scales_existing_capacity(tiny):
    cfg = load_config(tiny)
    base = build_demand(cfg, load_inputs(cfg, tiny.parent)).residual.sum()
    out = []
    for p in (0.0, 0.5, 1.0):
        pd.DataFrame([{"hub_id": "H", "county": "A", "lon": 37.01, "lat": 0.01, "capacity_t": 5,
                       "operational": 1, "commodities": "all", "p_operational": p}]).to_csv(
            tiny.parent / "hubs.csv", index=False)
        out.append(build_demand(cfg, load_inputs(cfg, tiny.parent)).residual.sum())
    assert out[0] == pytest.approx(base)
    assert out[0] > out[1] > out[2]


def test_vaccine_aggregate_mode(tiny):
    from ccsite.health import run_health
    cfg = load_config(tiny)
    fac = pd.DataFrame([
        {"facility_id": "A", "county": "A", "lon": 37.0, "lat": 0.0, "annual_births": 10000, "facilities_n": 100,
         "functional_share": 0.7, "power_hours_per_day": 20, "zero_dose_share": 0.02},
        {"facility_id": "B", "county": "B", "lon": 37.5, "lat": 0.5, "annual_births": 5000, "facilities_n": 50,
         "functional_share": 0.7, "power_hours_per_day": 4, "zero_dose_share": 0.30},
    ])
    res = run_health(cfg, fac, None)
    s = res.county_summary.set_index("county")
    assert s.loc["A", "facilities_needing_cce"] == pytest.approx(30)
    assert s.loc["B", "sdd_needed"] == pytest.approx(15) and s.loc["A", "ilr_needed"] == pytest.approx(30)
