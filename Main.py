def calculate_ratios(current_assets, current_liabilities,
                     total_debt, equity, net_profit, revenue):

    current_ratio = current_assets / current_liabilities
    debt_equity = total_debt / equity
    profit_margin = (net_profit / revenue) * 100

    print("CREDIT RISK ANALYSIS")
    print("--------------------")
    print("Current Ratio:", round(current_ratio, 2))
    print("Debt-to-Equity:", round(debt_equity, 2))
    print("Net Profit Margin:", round(profit_margin, 2), "%")


calculate_ratios(
    current_assets=200000,
    current_liabilities=100000,
    total_debt=150000,
    equity=100000,
    net_profit=30000,
    revenue=200000
)
