def calculate_financial_ratios(data):

    current_ratio = data["current_assets"] / data["current_liabilities"]

    debt_equity = data["total_debt"] / data["equity"]

    net_profit_margin = (
        data["net_profit"] / data["revenue"]
    ) * 100

    interest_coverage = (
        data["ebit"] / data["interest_expense"]
    )

    print("\nFINANCIAL ANALYSIS")
    print("----------------------")
    print("Current Ratio:", round(current_ratio, 2))
    print("Debt-to-Equity:", round(debt_equity, 2))
    print("Net Profit Margin:", round(net_profit_margin, 2), "%")
    print("Interest Coverage:", round(interest_coverage, 2))


sample_data = {
    "current_assets": 200000,
    "current_liabilities": 100000,
    "total_debt": 150000,
    "equity": 100000,
    "net_profit": 30000,
    "revenue": 200000,
    "ebit": 50000,
    "interest_expense": 10000
}

calculate_financial_ratios(sample_data)
