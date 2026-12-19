def build_recommendations():
    # Illustrative rule-based recommendations. Replace thresholds and assumptions with validated producer data.
    return [
        {
            "id":"NBA-001","priority":"High priority","title":"Align harvest planning with demand",
            "what_happened":"The demonstration dataset includes months where planned harvest exceeds confirmed orders.",
            "explanation":"Potential demand softness, buyer order timing, or a mismatch between the harvest plan and sales pipeline. Confirm with channel sell-through and buyer forecasts.",
            "action":"Reconcile the next harvest plan with confirmed orders, a rolling demand forecast, processing capacity, and shelf-life constraints. Stage or defer discretionary volume only where biologically and operationally appropriate.",
            "financial":"Estimate avoided processing, storage, spoilage and discount costs, less any rescheduling costs. Quantify after producer costs and order data are loaded.",
            "environmental":"Potentially less wasted production and lower avoidable resource use; no environmental benefit should be claimed without measuring inputs and outcomes.",
            "measure":"Track forecast error, order coverage, sell-through, unsold volume, spoilage, contribution per harvested unit, and any relevant environmental inputs over the next review cycle."
        },
        {
            "id":"NBA-002","priority":"High priority","title":"Review product and channel margin",
            "what_happened":"Product and channel contribution varies in the synthetic sales data.",
            "explanation":"Differences may reflect price realization, processing yield, freight, discounts, product mix, or customer terms.",
            "action":"Build a SKU-by-channel contribution view and test targeted price, pack-size, or customer-term changes before applying broad increases.",
            "financial":"Model incremental contribution as the change in realized price and volume less variable cost, discounts, freight and processing. Do not assume price increases preserve volume.",
            "environmental":"Better product/channel matching may reduce unsold stock and avoidable waste; validate through waste and yield records.",
            "measure":"Track realized net price, units, gross contribution per unit, repeat orders, customer retention, and spoilage by SKU and channel."
        },
        {
            "id":"NBA-003","priority":"Medium priority","title":"Test a value-added product pilot",
            "what_happened":"The demo contains no verified customer preference data for alternative formats.",
            "explanation":"A value-added format may better fit customer needs or channel requirements, but demand and processing economics are unproven.",
            "action":"Interview a small set of buyers and test a limited, pre-sold batch of portioned, frozen, dried, or other suitable formats. Confirm food-safety, labeling, processing and cold-chain requirements.",
            "financial":"Estimate pilot contribution after processing yield, packaging, labor, certification, distribution and customer acquisition costs.",
            "environmental":"Measure byproduct utilization, processing energy, packaging, cold-chain losses and waste per saleable kilogram.",
            "measure":"Track buyer conversion, repeat purchase, realized margin, yield, returns, waste per kg and product quality feedback."
        },
        {
            "id":"NBA-004","priority":"Medium priority","title":"Validate environmental and operational signals",
            "what_happened":"The synthetic sensor series includes variation that can be reviewed for unusual patterns.",
            "explanation":"Sensor drift, weather, site conditions, equipment issues or genuine environmental change could contribute. The data alone cannot establish cause.",
            "action":"Check calibration and data completeness, compare with site-specific operating thresholds, and have qualified staff investigate sustained deviations.",
            "financial":"Estimate monitoring and response costs against potential avoided downtime or loss only after a validated incident and baseline are available.",
            "environmental":"Supports earlier investigation and more reliable environmental records; it does not itself prove reduced impact.",
            "measure":"Track sensor uptime, calibration checks, alert precision, response time, incident closure and relevant site-specific environmental indicators."
        }
    ]
