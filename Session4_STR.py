# =====================================================
# SESSION 4 - DATA VISUALIZATION IN STREAMLIT
# =====================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# =====================================================
# CREATE DATA IF CSV NOT PRESENT
# =====================================================

@st.cache_data
def load_data():

    np.random.seed(42)

    months = pd.date_range(
        start="2024-01-01",
        periods=24,
        freq="MS"
    )

    rows = []

    for month in months:

        for block in ["A", "B", "C", "D"]:

            base = np.random.randint(
                1800,
                2600
            )

            if month.month in [4, 5, 6]:
                base += 300

            units = base + np.random.normal(
                0,
                80
            )

            bill = units * 7.5

            rows.append([
                month,
                block,
                round(units, 2),
                round(bill, 2)
            ])

    df = pd.DataFrame(
        rows,
        columns=[
            "month",
            "block",
            "units_kwh",
            "bill_inr"
        ]
    )

    return df


df = load_data()

# =====================================================
# TITLE
# =====================================================

st.title("⚡ Society Power Dashboard")

st.write(df.head())

# =====================================================
# LINE CHART OPTIONS
# =====================================================

column = st.selectbox(
    "Choose Column",
    ["units_kwh", "bill_inr"]
)

view_mode = st.radio(
    "Show",
    ["All Blocks", "One Block"]
)

# =====================================================
# PLOTLY LINE CHART
# =====================================================

if view_mode == "One Block":

    block = st.selectbox(
        "Select Block",
        sorted(df["block"].unique())
    )

    chart_df = df[
        df["block"] == block
    ]

    fig = px.line(
        chart_df,
        x="month",
        y=column,
        color="block",
        title=f"{column} Trend - Block {block}",
        labels={
            "month": "Month",
            column: column
        }
    )

else:

    fig = px.line(
        df,
        x="month",
        y=column,
        color="block",
        title=f"{column} Trend - All Blocks",
        labels={
            "month": "Month",
            column: column
        }
    )

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================================
# NATIVE STREAMLIT CHARTS
# =====================================================

st.subheader(
    "Total Units by Block"
)

block_totals = (
    df.groupby("block")["units_kwh"]
    .sum()
)

st.bar_chart(block_totals)

st.subheader(
    "Society Monthly Units"
)

monthly_totals = (
    df.groupby("month")["units_kwh"]
    .sum()
)

st.area_chart(monthly_totals)

# =====================================================
# FINAL DASHBOARD BAR CHART
# =====================================================

st.subheader(
    "Plotly Block Comparison"
)

bar_df = (
    df.groupby("block")["units_kwh"]
    .sum()
    .reset_index()
)

bar_df = bar_df.sort_values(
    by="units_kwh",
    ascending=False
)

bar_fig = px.bar(
    bar_df,
    x="block",
    y="units_kwh",
    color="block",
    title="Total Units by Block",
    labels={
        "block": "Block",
        "units_kwh": "Total Units"
    },
    color_discrete_map={
        "A": "#1f77b4",
        "B": "#ff7f0e",
        "C": "#2ca02c",
        "D": "#d62728"
    }
)

st.plotly_chart(
    bar_fig,
    use_container_width=True
)

st.success(
    "Dashboard Loaded Successfully!"
)