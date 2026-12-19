
import streamlit as st

st.set_page_config(
    page_title="Credit Risk Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("Credit Risk Analysis Dashboard")
st.write("Financial ratio calculator and educational risk assessment")

st.header("Enter Company Financial Information")

col1, col2 = st.columns(2)

with col1:
    current_assets = st.number_input("Current Assets", min_value=0.0, value=200000.0)
    current_liabilities = st.number_input("Current Liabilities", min_value=0.0, value=100000.0)
    total_debt = st.number_input("Total Debt", min_value=0.0, value=150000.0)
    equity = st.number_input("Shareholders' Equity", min_value=0.01, value=100000.0)

with col2:
    revenue = st.number_input("Revenue", min_value=0.01, value=200000.0)
    net_profit = st.number_input("Net Profit", value=30000.0)
    ebit = st.number_input("EBIT", value=50000.0)
    interest = st.number_input("Interest Expense", min_value=0.01, value=10000.0)

if st.button("Calculate Financial Ratios"):
    current_ratio = current_assets / current_liabilities if current_liabilities else None
    debt_equity = total_debt / equity
    profit_margin = (net_profit / revenue) * 100
    interest_coverage = ebit / interest

    st.header("Financial Analysis")

    if current_ratio is not None:
        st.metric("Current Ratio", round(current_ratio, 2))
    else:
        st.warning("Current ratio cannot be calculated because current liabilities are zero.")

    st.metric("Debt-to-Equity", round(debt_equity, 2))
    st.metric("Net Profit Margin", f"{profit_margin:.2f}%")
    st.metric("Interest Coverage", round(interest_coverage, 2))

    score = 0

    score += 25 if current_ratio is not None and current_ratio >= 2 else 15 if current_ratio is not None and current_ratio >= 1 else 5
    score += 25 if debt_equity <= 1 else 15 if debt_equity <= 2 else 5
    score += 25 if interest_coverage >= 3 else 15 if interest_coverage >= 1.5 else 5
    score += 25 if profit_margin >= 15 else 15 if profit_margin >= 5 else 5

    risk = (
        "Lower Indicative Risk" if score >= 80
        else "Moderate Indicative Risk" if score >= 50
        else "Higher Indicative Risk"
    )

    st.subheader("Educational Risk Assessment")
    st.metric("Indicative Score", f"{score}/100")
    st.write("Risk Category:", risk)

    st.info("This is an educational model, not a validated bank credit rating. Actual lending decisions require broader financial and qualitative analysis.")
