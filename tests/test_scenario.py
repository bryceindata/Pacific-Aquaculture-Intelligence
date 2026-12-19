from engines.scenario import calculate_scenario

def test_capacity_caps_sales():
    result = calculate_scenario(1200, 15, 9, 1000)
    assert result["units_sold"] == 1000
    assert result["revenue"] == 15000
    assert result["gross_contribution"] == 6000

def test_zero_revenue_margin_is_zero():
    result = calculate_scenario(0, 15, 9, 1000)
    assert result["margin_pct"] == 0
