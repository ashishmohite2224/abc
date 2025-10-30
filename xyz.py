import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="Investment Portfolio Overview",
    page_icon="💰",
    layout="wide"
)

# -------------------------------
# APP TITLE
# -------------------------------
st.title("💹 Investment Portfolio Dashboard")
st.markdown("""
This dashboard visualizes a **low to moderate risk investment portfolio** with diversified asset classes.  
You can explore the **allocation, risk, returns**, and **tenure** interactively.
""")

# -------------------------------
# DATA
# -------------------------------
data = {
    "Asset Class": [
        "Saving/Fixed Deposit",
        "Recurring Deposit",
        "Post Office Schemes (MIS, NIS etc.)",
        "Public Provident Fund",
        "Senior Citizen Saving Scheme",
        "Government Bonds",
        "Corporate Bonds/NCDs",
        "Debt Mutual Funds",
        "Hybrid/Balanced Mutual Funds",
        "Gold ETF/Sovereign Gold Bonds",
        "Real Estate",
        "Dividend-Paying Blue Chip Stocks",
        "REITs (Real Estate Investment Trusts)",
        "Tax-Free Bonds"
    ],
    "Risk Level": [
        "Very Low", "Very Low", "Low", "Low", "Low", "Low",
        "Low-Mo
