"""Interactive front end.

    streamlit run app/streamlit_app.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import pydeck as pdk
import streamlit as st

from ccsite.config import load_config
from ccsite.pipeline import RunOptions, run
from ccsite.report import stakeholder_report

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = ROOT / "config" / "kenya_demo.yaml"

st.set_page_config(page_title="Cold chain hub siting", layout="wide")


@st.cache_data(show_spinner=False)
def cached_run(config_path: str, profile: str, mc: int, pareto: int, time_limit: float):
    res = run(config_path, RunOptions(profile=profile, mc_draws=mc, pareto_points=pareto, time_limit=time_limit),
              log=lambda *_: None)
    return res.outputs, res.warnings, res.manifest, stakeholder_report(res)


with st.sidebar:
    st.header("Run settings")
    config_path = st.text_input("Country config", str(DEFAULT_CONFIG))
    cfg = load_config(config_path)
    profile = st.selectbox("Stakeholder profile", list(cfg.profiles),
                           help="Each profile has its own objective, discount rate, grant share and rules.")
    p = cfg.profiles[profile]
    st.caption(f"Objective: {p.objective} | discount rate {p.discount_rate:.0%} | grant {p.grant_share_of_capex:.0%}"
               + (" | buyer required" if p.require_anchor_offtaker else ""))
    mc = st.slider("Monte Carlo draws", 0, 500, 100, 50)
    pareto = st.slider("Points on return-impact frontier", 0, 6, 0)
    time_limit = st.number_input("Solver time limit per solve (s)", 10, 900, 120)
    go = st.button("Run model", type="primary")

st.title(f"Cold chain hub siting: {cfg.country}")
if cfg.demo:
    st.error("DEMO DATA. Inputs are synthetic. Results illustrate how the tool works and say nothing about real sites.")

if not go and "last" not in st.session_state:
    st.info("Choose a profile and press Run model.")
    st.stop()
if go:
    with st.spinner("Screening, optimising, evaluating and stress-testing..."):
        st.session_state["last"] = cached_run(config_path, profile, mc, pareto, float(time_limit))
outputs, warnings, manifest, report_md = st.session_state["last"]
port = outputs.get("portfolio", pd.DataFrame())
opp = outputs["opportunities"]
cur = cfg.finance.currency

c1, c2, c3, c4 = st.columns(4)
c1.metric("Units recommended", len(port))
c2.metric(f"Net capex ({cur} M)", f"{port.capex_net_local.sum() / 1e6:,.1f}" if len(port) else "0")
c3.metric(f"Base-case NPV ({cur} M)", f"{port.npv_local.sum() / 1e6:,.1f}" if len(port) else "0")
c4.metric("Food loss avoided (t/yr)", f"{port.food_loss_avoided_t.sum():,.0f}" if len(port) else "0")
for w in warnings:
    st.warning(w)

tabs = st.tabs(["Map", "Portfolio", "Counties", "Uncertainty", "Trade-off", "Vaccines", "Data and report"])

with tabs[0]:
    m = opp.copy()
    m["status"] = np.where(m.site_id.isin(port.site_id) if len(port) else False, "recommended",
                           np.where(m.viable, "viable", np.where(m.allowed, "not viable", "screened out")))
    colours = {"recommended": [0, 128, 96, 220], "viable": [70, 130, 180, 180], "not viable": [200, 140, 0, 150],
               "screened out": [160, 160, 160, 120]}
    m["colour"] = m.status.map(colours)
    m["radius"] = np.where(m.status == "recommended", 9000, 5000)
    m["npv_m"] = (m.standalone_npv_local / 1e6).round(1)
    st.pydeck_chart(pdk.Deck(
        map_style=None,
        initial_view_state=pdk.ViewState(latitude=float(m.lat.mean()), longitude=float(m.lon.mean()), zoom=5.3),
        layers=[pdk.Layer("ScatterplotLayer", data=m, get_position="[lon, lat]", get_fill_color="colour",
                          get_radius="radius", pickable=True)],
        tooltip={"text": "{name} ({county})\n{status}\nstandalone NPV {npv_m}M\nconfidence {confidence_band}"},
    ))
    st.caption("Green: recommended. Blue: viable on its own. Orange: passes screening but does not pay its way. "
               "Grey: screened out (hover for details in the Screening table under Data and report).")

with tabs[1]:
    if len(port):
        cols = ["site_id", "name", "county", "technology", "utilisation", "breakeven_utilisation", "npv_local", "irr",
                "payback_years", "optimism_gap_share", "food_loss_avoided_t", "women_user_equivalents", "confidence"]
        view = port[[c for c in cols if c in port]].copy()
        mcs = outputs.get("mc_sites")
        if mcs is not None and len(mcs):
            view = view.merge(mcs[["site_id", "technology", "p_npv_positive", "p_utilisation_above_breakeven"]],
                              on=["site_id", "technology"], how="left")
        st.dataframe(view, width="stretch", hide_index=True)
        mu = outputs.get("monthly_utilisation")
        if mu is not None:
            long = mu.melt(id_vars="site_id", var_name="month", value_name="utilisation")
            st.plotly_chart(px.line(long, x="month", y="utilisation", color="site_id",
                                    title="Monthly utilisation (seasonality)"), width="stretch")
    else:
        st.write("No unit passes the viability test under this profile.")

with tabs[2]:
    st.dataframe(outputs["county_rollup"], width="stretch", hide_index=True)
    st.caption("Counties are ranked by their best site, not by averages. Hidden hotspots have a negative average "
               "but at least one viable site.")

with tabs[3]:
    mcp = outputs.get("mc_portfolio")
    if mcp is not None and len(mcp):
        st.plotly_chart(px.histogram(mcp, x="npv_local", nbins=40, title=f"Portfolio NPV across scenarios ({cur})"),
                        width="stretch")
        st.write(f"P(portfolio NPV > 0) = {(mcp.npv_local > 0).mean():.0%}")
    else:
        st.write("Run with Monte Carlo draws above 0.")
    sob = outputs.get("sobol")
    if sob is not None:
        st.plotly_chart(px.bar(sob, x="parameter", y="ST", title="What drives the uncertainty (Sobol total effect)"),
                        width="stretch")

with tabs[4]:
    par = outputs.get("pareto")
    if par is not None and len(par) > 1:
        st.plotly_chart(px.line(par.sort_values("food_loss_avoided_t"), x="food_loss_avoided_t",
                                y="annual_profit_local", markers=True,
                                title="Return versus food loss avoided"), width="stretch")
        st.dataframe(par, width="stretch", hide_index=True)
    else:
        st.write("Set the frontier points above 1 and run again.")

with tabs[5]:
    hs = outputs.get("health_county_summary")
    if hs is not None:
        st.dataframe(hs, width="stretch", hide_index=True)
        cov = manifest.get("health_births_within_service_reach")
        if cov is not None and not pd.isna(cov):
            st.write(f"Births at facilities within technician reach: {cov:.0%}")

with tabs[6]:
    st.subheader("Screening")
    st.dataframe(outputs["screening"], width="stretch", hide_index=True)
    st.subheader("Data confidence")
    st.dataframe(outputs["data_confidence"], width="stretch", hide_index=True)
    st.subheader("Run manifest")
    st.json(manifest)
    st.download_button("Download report (Markdown)", report_md, file_name=f"report_{profile}.md")
