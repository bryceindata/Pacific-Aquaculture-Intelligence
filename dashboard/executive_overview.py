import streamlit as st
from engines.data_loader import load_data
from engines.metrics import commercial_metrics

def render_executive_overview():
    st.header("Executive overview")
    st.write("A single view of commercial performance, production readiness, and environmental signals.")
    sales, production, env = load_data()
    m = commercial_metrics(sales)
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Net sales", f"${m['revenue']:,.0f}", f"{m['revenue_change']:+.1f}% vs prior period")
    c2.metric("Gross profit", f"${m['gross_profit']:,.0f}")
    c3.metric("Gross margin", f"{m['gross_margin']:.1f}%")
    c4.metric("Inventory on hand", f"{production['inventory_units'].sum():,.0f} units")
    st.subheader("Management signals")
    st.info("Demand is modeled as softer in selected products. Validate with actual orders, customer interviews, and channel sell-through before changing harvest plans.")
    st.warning("Environmental observations are screening signals, not proof of ecological impact or fish-health diagnosis.")
    st.subheader("Priority questions")
    st.markdown("- Are planned harvest volumes aligned with confirmed orders and demand forecasts?\n- Which products and channels are contributing positive gross margin?\n- Are environmental readings outside site-specific, approved operating thresholds?\n- Which recommendations have owners, deadlines, and measured outcomes?")
