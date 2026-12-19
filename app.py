import streamlit as st
from dashboard.executive_overview import render_executive_overview
from dashboard.commercial_intelligence import render_commercial
from dashboard.production_intelligence import render_production
from dashboard.environmental_intelligence import render_environmental
from dashboard.decision_center import render_decision_center
from dashboard.scenario_simulator import render_scenario_simulator

st.set_page_config(page_title="Pacific Aquaculture Intelligence", page_icon="🌊", layout="wide")
st.title("🌊 Pacific Aquaculture Intelligence")
st.caption("Commercial and regenerative decision support for aquaculture producers | Demonstration using synthetic data")

pages = {
    "Executive overview": render_executive_overview,
    "Commercial intelligence": render_commercial,
    "Production intelligence": render_production,
    "Environmental intelligence": render_environmental,
    "Next-best-action & tracking": render_decision_center,
    "Financial scenario simulator": render_scenario_simulator,
}
with st.sidebar:
    st.header("Navigation")
    selected = st.radio("Choose a module", list(pages.keys()))
    st.divider()
    st.caption("Demo data only. Replace synthetic assumptions with validated producer data before operational use.")
pages[selected]()
