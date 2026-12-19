import streamlit as st
from engines.scenario import calculate_scenario

def render_scenario_simulator():
    st.header("Financial decision-making & scenario simulator")
    st.write("Adjust assumptions to compare a baseline with a proposed commercial scenario.")
    st.caption("All starting values are illustrative. Model is simplified gross contribution, not a full profit-and-loss forecast.")
    with st.sidebar:
        st.subheader("Scenario inputs")
    c1,c2 = st.columns(2)
    with c1:
        units = st.number_input("Expected units sold", 100, 100000, 10000, 100)
        price = st.number_input("Selling price per unit ($)", 1.0, 500.0, 15.0, 0.5)
        variable_cost = st.number_input("Variable cost per unit ($)", 0.5, 500.0, 9.0, 0.5)
    with c2:
        capacity = st.number_input("Available saleable capacity (units)", 100, 100000, 12000, 100)
        sales_change = st.slider("Demand change scenario (%)", -60, 60, -10)
        price_change = st.slider("Proposed price change (%)", -30, 30, 0)
        cost_change = st.slider("Variable cost change (%)", -30, 60, 0)
    baseline = calculate_scenario(units, price, variable_cost, capacity)
    proposed_units = max(0, int(units * (1 + sales_change/100)))
    proposed_price = price * (1 + price_change/100)
    proposed_cost = variable_cost * (1 + cost_change/100)
    proposed = calculate_scenario(proposed_units, proposed_price, proposed_cost, capacity)
    st.subheader("Baseline vs proposed")
    a,b,c = st.columns(3)
    a.metric("Baseline revenue", f"${baseline['revenue']:,.0f}")
    b.metric("Proposed revenue", f"${proposed['revenue']:,.0f}", f"${proposed['revenue']-baseline['revenue']:,.0f}")
    c.metric("Proposed gross contribution", f"${proposed['gross_contribution']:,.0f}",
             f"${proposed['gross_contribution']-baseline['gross_contribution']:,.0f}")
    st.dataframe([
        {"Metric":"Units sold (capacity-capped)","Baseline":baseline["units_sold"],"Proposed":proposed["units_sold"]},
        {"Metric":"Selling price / unit","Baseline":baseline["price"],"Proposed":proposed["price"]},
        {"Metric":"Variable cost / unit","Baseline":baseline["variable_cost"],"Proposed":proposed["variable_cost"]},
        {"Metric":"Revenue","Baseline":baseline["revenue"],"Proposed":proposed["revenue"]},
        {"Metric":"Gross contribution","Baseline":baseline["gross_contribution"],"Proposed":proposed["gross_contribution"]},
        {"Metric":"Gross contribution margin (%)","Baseline":baseline["margin_pct"],"Proposed":proposed["margin_pct"]},
    ], use_container_width=True)
    st.info("Interpretation: use the simulator to test hypotheses, not to make automatic harvest or pricing decisions. Add demand elasticity, fixed costs, spoilage, processing yield, logistics and buyer commitments as real data becomes available.")
