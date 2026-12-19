import streamlit as st
import plotly.express as px
from engines.data_loader import load_data

def render_environmental():
    st.header("Environmental & regenerative intelligence")
    _, _, env = load_data()
    st.caption("Synthetic sensor observations for demonstration. Thresholds must be set by qualified site operators and relevant permits; values here are not universal safety limits.")
    metric = st.selectbox("Sensor variable", ["temperature_c","dissolved_oxygen_mg_l","salinity_ppt","turbidity_ntu"])
    fig = px.line(env, x="timestamp", y=metric, color="site", markers=True, title=f"{metric.replace('_',' ').title()} over time")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(env.tail(20), use_container_width=True)
    st.warning("This module flags data patterns for review. It does not diagnose fish disease, determine regulatory compliance, or establish causation.")
