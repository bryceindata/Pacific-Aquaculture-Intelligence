def commercial_metrics(sales):
    revenue = float(sales["revenue"].sum())
    gp = float(sales["gross_profit"].sum())
    # Compare the final three months with the preceding three months.
    months = sorted(sales["month"].unique())
    if len(months) >= 6:
        recent = sales[sales.month.isin(months[-3:])]["revenue"].sum()
        prior = sales[sales.month.isin(months[-6:-3])]["revenue"].sum()
        change = 100 * (recent-prior) / prior if prior else 0
    else:
        change = 0
    return {"revenue":revenue,"gross_profit":gp,"gross_margin":100*gp/revenue if revenue else 0,
            "revenue_change":change}
