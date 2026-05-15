import streamlit as st
import pandas as pd
import plotly.express as px
from utils.smart_charts import generate_smart_charts
from utils.insights import generate_insights
from utils.kpi_cards import create_kpi_card
# -----------------------------------
# PAGE TITLE
# -----------------------------------

st.title("📈 Automated EDA Analysis")

# -----------------------------------
# CHECK DATASET
# -----------------------------------

if "df" not in st.session_state:

    st.warning(
        "⚠️ Please upload dataset first."
    )

    st.stop()

# -----------------------------------
# LOAD DATA
# -----------------------------------

df = st.session_state["df"]

# -----------------------------------
# FILTER SECTION
# -----------------------------------

st.sidebar.markdown("---")

st.sidebar.subheader("🎯 Dataset Filters")

filtered_df = df.copy()

# -----------------------------------
# DETECT CATEGORICAL COLUMNS
# -----------------------------------

categorical_columns = []

for col in df.columns:

    unique_ratio = (
        df[col].nunique()
        / len(df)
    )

    # low unique values = category
    if unique_ratio < 0.5:

        categorical_columns.append(col)

# -----------------------------------
# CREATE FILTERS
# -----------------------------------

for column in categorical_columns:

    unique_values = (
        df[column]
        .dropna()
        .unique()
        .tolist()
    )

    selected_values = st.sidebar.multiselect(

        f"Select {column}",

        options=unique_values,

        default=unique_values[:5]

    )

    # APPLY FILTER
    if len(selected_values) > 0:

        filtered_df = filtered_df[
            filtered_df[column]
            .isin(selected_values)
        ]

# -----------------------------------
# GENERATE INSIGHTS
# -----------------------------------

insights = generate_insights(filtered_df)

# -----------------------------------
# GENERATE SMART CHARTS
# -----------------------------------

smart_charts = generate_smart_charts(
    filtered_df
)
# -----------------------------------
# PAGE HEADER
# -----------------------------------

st.markdown("""

# 🚀 AI Powered Exploratory Data Analysis

Analyze business trends, distributions,
outliers and correlations automatically.

""")

# -----------------------------------
# EXECUTIVE SUMMARY
# -----------------------------------

st.markdown("---")

st.header("🤖 AI Executive Summary")

if insights["sales_column"] is not None:

    st.success(
        f"💰 Total Sales: "
        f"{insights['total_sales']}"
    )

    st.info(
        f"📈 Average Sales: "
        f"{insights['average_sales']}"
    )

    st.warning(
        f"🚀 Growth Trend: "
        f"{insights['growth_trend']}"
    )

    st.error(
        f"🚨 Anomalies Detected: "
        f"{insights['anomaly_count']}"
    )

# -----------------------------------
# TOP CATEGORIES
# -----------------------------------

for col, data in insights["top_categories"].items():

    st.success(
        f"🏆 Top {col}: "
        f"{data['value']} "
        f"({data['count']} records)"
    )

# -----------------------------------
# RECOMMENDATIONS
# -----------------------------------

st.subheader("💡 AI Recommendations")

for rec in insights["recommendations"]:

    st.info(rec)

# -----------------------------------
# DATASET PREVIEW
# -----------------------------------

st.markdown("---")

st.subheader("📄 Dataset Preview")

st.dataframe(
    filtered_df.head(),
    use_container_width=True
)

# -----------------------------------
# DATASET INFORMATION
# -----------------------------------

st.subheader("📊 Dataset Information")
col1, col2, col3, col4 = st.columns(4)

with col1:

    create_kpi_card(

        "Total Sales",

        insights.get(
            "total_sales",
            0
        ),

        insights.get(
            "growth_trend",
            ""
        )
    )

with col2:

    create_kpi_card(

        "Average Sales",

        insights.get(
            "average_sales",
            0
        ),

        "Business Performance"
    )

with col3:

    create_kpi_card(

        "Anomalies",

        insights.get(
            "anomaly_count",
            0
        ),

        "Needs Attention"
    )

with col4:

    create_kpi_card(

        "Rows",

        insights["rows"],

        "Dataset Size"
    )
# NUMERIC COLUMNS
# -----------------------------------

numeric_columns = []

for col in filtered_df.columns:

    if pd.api.types.is_numeric_dtype(
        filtered_df[col]
    ):

        if "id" not in col.lower():

            numeric_columns.append(col)

# -----------------------------------
# NO NUMERIC COLUMNS
# -----------------------------------

if len(numeric_columns) == 0:

    st.error(
        "❌ No numeric columns found."
    )

    st.stop()

# -----------------------------------
# AUTOMATED EDA
# -----------------------------------

st.markdown("---")

st.header("📈 Automated Business Analysis")

for column in numeric_columns:

    st.markdown("---")

    st.subheader(f"📊 Analysis of {column}")

    # KPI CARDS

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "Average",
            round(
                filtered_df[column].mean(),
                2
            )
        )

    with c2:

        st.metric(
            "Maximum",
            round(
                filtered_df[column].max(),
                2
            )
        )

    with c3:

        st.metric(
            "Minimum",
            round(
                filtered_df[column].min(),
                2
            )
        )

    with c4:

        st.metric(
            "Std Deviation",
            round(
                filtered_df[column].std(),
                2
            )
        )

   

    # -----------------------------------
# SMART VISUALIZATIONS
# -----------------------------------

st.markdown("---")

st.header("🧠 Smart Visualizations")

for chart in smart_charts:

    st.subheader(chart["title"])

    st.plotly_chart(

        chart["figure"],

        use_container_width=True
    )

    st.info(chart["insight"])
    # -----------------------------------
    # AI INSIGHTS
    # -----------------------------------

    st.subheader("🤖 Column Insights")

    avg_value = filtered_df[column].mean()

    max_value = filtered_df[column].max()

    min_value = filtered_df[column].min()

    std_value = filtered_df[column].std()

    st.write(
        f"✅ Average {column}: "
        f"{round(avg_value, 2)}"
    )

    st.write(
        f"📈 Highest {column}: "
        f"{round(max_value, 2)}"
    )

    st.write(
        f"📉 Lowest {column}: "
        f"{round(min_value, 2)}"
    )

    st.write(
        f"📊 Standard deviation: "
        f"{round(std_value, 2)}"
    )

    # -----------------------------------
    # TREND DETECTION
    # -----------------------------------

    if len(filtered_df[column]) > 1:

        first_value = (
            filtered_df[column]
            .iloc[0]
        )

        last_value = (
            filtered_df[column]
            .iloc[-1]
        )

        if last_value > first_value:

            st.success(
                f"🚀 {column} shows increasing trend."
            )

        else:

            st.warning(
                f"⚠️ {column} shows declining trend."
            )

# -----------------------------------
# CORRELATION HEATMAP
# -----------------------------------

if len(numeric_columns) > 1:

    st.markdown("---")

    st.subheader("🔥 Correlation Heatmap")

    correlation = (
        filtered_df[numeric_columns]
        .corr()
    )

    heatmap = px.imshow(

        correlation,

        text_auto=True,

        color_continuous_scale="Blues",

        title="Correlation Between Numeric Features"
    )

    st.plotly_chart(
        heatmap,
        use_container_width=True
    )

# -----------------------------------
# FINAL SUMMARY
# -----------------------------------

st.markdown("---")

st.subheader("📌 Final EDA Summary")

st.success(
    "✅ Automated EDA completed successfully."
)

st.write(
    f"Dataset contains "
    f"{filtered_df.shape[0]} rows "
    f"and {filtered_df.shape[1]} columns."
)

st.write(
    f"Detected "
    f"{len(numeric_columns)} numeric columns "
    f"for analysis."
)