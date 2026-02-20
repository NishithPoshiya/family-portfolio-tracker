import streamlit as st
import pandas as pd
import plotly.express as px
from utils import process_zerodha, process_groww, aggregate_holdings, fetch_prices, calculate_metrics

st.set_page_config(page_title="Family Portfolio Tracker", layout="wide")

st.title("📊 Family Portfolio Tracker")

st.sidebar.header("Upload Holdings CSV")

zerodha_file = st.sidebar.file_uploader("Upload Zerodha CSV")
groww_file = st.sidebar.file_uploader("Upload Groww CSV")

if zerodha_file or groww_file:

    combined_df = pd.DataFrame(columns=["symbol", "quantity", "avg_price"])

    if zerodha_file:
        zerodha_df = process_zerodha(zerodha_file)
        combined_df = pd.concat([combined_df, zerodha_df])

    if groww_file:
        groww_df = process_groww(groww_file)
        combined_df = pd.concat([combined_df, groww_df])

    combined_df = aggregate_holdings(combined_df)
    combined_df = fetch_prices(combined_df)
    combined_df = calculate_metrics(combined_df)

    total_invested = combined_df["invested"].sum()
    total_value = combined_df["current_value"].sum()
    total_pnl = combined_df["pnl"].sum()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Invested", f"₹{total_invested:,.0f}")
    col2.metric("Current Value", f"₹{total_value:,.0f}")
    col3.metric("Total P&L", f"₹{total_pnl:,.0f}")

    st.divider()

    st.subheader("📋 Combined Holdings")
    st.dataframe(combined_df, use_container_width=True)

    st.subheader("📊 Portfolio Allocation")
    fig = px.pie(
        combined_df,
        names="symbol",
        values="current_value"
    )
    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Upload at least one CSV file to begin.") 