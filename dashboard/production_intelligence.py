import streamlit as st
import plotly.express as px
from engines.data_loader import load_data

def render_production():
    st.header("Production & operational intelligence")
    _, production, _ = load_data()
    st.caption("Synthetic planning records. Production decisions should be reconciled to biological, capacity, food-safety, and buyer requirements.")
    fig = px.line(production, x="month", y=["planned_harvest_units","confirmed_orders_units","inventory_units"],
                  title="Harvest plan, confirmed orders and inventory")
    st.plotly_chart(fig, use_container_width=True)
    production["order_coverage"] = production["confirmed_orders_units"] / production["planned_harvest_units"]
    st.dataframe(production, use_container_width=True)
    st.info("Potential action: where planned harvest materially exceeds confirmed orders and a validated demand forecast, review timing and volume rather than automatically increasing production.")
