# =====================================================
# SESSION 3 - CSV UPLOAD & DATA DISPLAY
# =====================================================

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Coaching Explorer",
    page_icon="📊"
)

st.title("📊 Coaching Data Explorer")

# =====================================================
# FILE UPLOAD
# =====================================================

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

rows_to_show = st.number_input(
    "Rows To Display",
    min_value=5,
    max_value=50,
    value=10
)

if uploaded_file is None:

    st.info("Please upload a CSV file.")

else:

    df = pd.read_csv(uploaded_file)

    # =================================================
    # REQUIRED COLUMNS CHECK
    # =================================================

    required = {
        "batch",
        "attendance_pct",
        "fees_paid"
    }

    missing_cols = required - set(df.columns)

    if len(missing_cols) > 0:

        st.error(
            f"Missing Columns: {', '.join(missing_cols)}"
        )

        st.stop()

    # =================================================
    # BASIC INFO
    # =================================================

    st.subheader("Dataset Preview")

    st.write(df.head(rows_to_show))

    st.write(
        f"Rows: {df.shape[0]}"
    )

    st.write(
        f"Columns: {df.shape[1]}"
    )

    # =================================================
    # FILTERS
    # =================================================

    st.sidebar.header("Filters")

    batch_filter = st.sidebar.selectbox(
        "Batch",
        [
            "All",
            "Morning",
            "Evening",
            "Weekend"
        ]
    )

    min_attendance = st.sidebar.slider(
        "Minimum Attendance %",
        50,
        100,
        50
    )

    fees_filter = st.sidebar.radio(
        "Fees Paid",
        ["All", "Yes", "No"]
    )

    filtered = df.copy()

    mask = (
        filtered["attendance_pct"]
        >= min_attendance
    )

    if batch_filter != "All":

        mask = mask & (
            filtered["batch"]
            == batch_filter
        )

    if fees_filter != "All":

        mask = mask & (
            filtered["fees_paid"]
            == fees_filter
        )

    filtered = filtered.loc[mask]

    # =================================================
    # SHOW FILTERED DATA
    # =================================================

    st.subheader(
        "Filtered Students"
    )

    st.write(filtered)

    st.success(
        f"Showing {len(filtered)} of {len(df)} students"
    )