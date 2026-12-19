def calculate_scenario(units, price, variable_cost, capacity):
    sold = min(int(units), int(capacity))
    revenue = sold * float(price)
    cost = sold * float(variable_cost)
    contribution = revenue - cost
    return {
        "units_sold":sold, "price":float(price), "variable_cost":float(variable_cost),
        "revenue":revenue, "gross_contribution":contribution,
        "margin_pct":100*contribution/revenue if revenue else 0
    }
