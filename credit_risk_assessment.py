
def assess_credit_risk(current_ratio, debt_equity, 
                       interest_coverage, profit_margin):

    score = 0

    # Liquidity assessment
    if current_ratio >= 2:
        score += 25
    elif current_ratio >= 1:
        score += 15
    else:
        score += 5

    # Debt assessment
    if debt_equity <= 1:
        score += 25
    elif debt_equity <= 2:
        score += 15
    else:
        score += 5

    # Interest coverage assessment
    if interest_coverage >= 3:
        score += 25
    elif interest_coverage >= 1.5:
        score += 15
    else:
        score += 5

    # Profitability assessment
    if profit_margin >= 15:
        score += 25
    elif profit_margin >= 5:
        score += 15
    else:
        score += 5

    if score >= 80:
        risk = "Lower Indicative Risk"
    elif score >= 50:
        risk = "Moderate Indicative Risk"
    else:
        risk = "Higher Indicative Risk"

    print("CREDIT RISK ASSESSMENT")
    print("----------------------")
    print("Score:", score, "/ 100")
    print("Risk Category:", risk)
    print("Note: Educational estimate, not a credit rating.")

    return score, risk


# Sample financial information
assess_credit_risk(
    current_ratio=2.0,
    debt_equity=0.8,
    interest_coverage=4.0,
    profit_margin=18.0
)
