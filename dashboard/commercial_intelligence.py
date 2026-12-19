import streamlit as st
import plotly.express as px
from engines.data_loader import load_data

def render_commercial():
    st.header("Commercial & market intelligence")
    sales, _, _ = load_data()
    st.caption("Synthetic monthly sales records. Revenue and volume trends are illustrative, not an industry estimate.")
    a,b = st.columns(2)
    with a:
        fig = px.line(sales, x="month", y="revenue", color="product", markers=True, title="Monthly revenue by product")
        st.plotly_chart(fig, use_container_width=True)
    with b:
        fig = px.bar(sales.groupby("channel", as_index=False).agg(revenue=("revenue","sum")),
                     x="channel", y="revenue", title="Revenue by sales channel")
        st.plotly_chart(fig, use_container_width=True)
    st.subheader("Product economics")
    summary = sales.groupby("product", as_index=False).agg(
        units=("units_sold","sum"), revenue=("revenue","sum"), gross_profit=("gross_profit","sum"))
    summary["gross_margin_pct"] = 100 * summary["gross_profit"] / summary["revenue"]
    st.dataframe(summary.style.format({"revenue":"${:,.0f}","gross_profit":"${:,.0f}","gross_margin_pct":"{:.1f}%"}), use_container_width=True)
    st.markdown("**Decision use:** review product/channel demand and contribution before changing price, harvest, or product mix.")
