import streamlit as st
import pandas as pd
import plotly.express as px

bom_data = pd.read_csv("bom_data.csv")
bom_data["Variance"] = (
    bom_data["Actual_Cost"] - bom_data["Budgeted_Cost"]
)

bom_data["Variance_%"] = (
    bom_data["Variance"] / bom_data["Budgeted_Cost"]
) * 100
category_stats = (
    bom_data.groupby("Category")["Variance_%"]
    .agg(["mean", "std"])
    .reset_index()
)

bom_data = bom_data.merge(category_stats, on="Category", how="left")
bom_data["Anomaly"] = (
    bom_data["Variance_%"] >
    bom_data["mean"] + 2 * bom_data["std"]
)
st.title("BOM Cost & Budget Variance Dashboard")

total_budget = bom_data["Budgeted_Cost"].sum()
total_actual = bom_data["Actual_Cost"].sum()

total_variance = total_actual - total_budget

total_variance_pct = (total_variance / total_budget) * 100

col1, col2, col3 = st.columns(3)

col1.metric("Total Budget", f"₹{total_budget:,.2f}")
col2.metric("Total Actual", f"₹{total_actual:,.2f}")
col3.metric("Total Variance %", f"{total_variance_pct:.2f}%")

st.subheader("Variance by Category")

category_variance = (
    bom_data.groupby("Category")["Variance"]
    .sum()
    .reset_index()
)

st.bar_chart(
    category_variance.set_index("Category")
)

st.subheader("Monthly Variance")

monthly_variance = (
    bom_data.groupby("Month")["Variance"]
    .sum()
    .reset_index()
)

st.line_chart(
    monthly_variance.set_index("Month")
)

st.subheader("Flagged Anomaly Parts")

anomalies = bom_data[bom_data["Anomaly"] == True]

st.dataframe(
    anomalies[
        [
            "Part_ID",
            "Part_Name",
            "Category",
            "Sub-system",
            "Supplier",
            "Budgeted_Cost",
            "Actual_Cost",
            "Variance",
            "Variance_%"
        ]
    ],
    use_container_width=True
)




















