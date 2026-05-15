import streamlit as st
import pandas as pd

from fpdf import FPDF

from utils.insights import generate_insights

# -----------------------------------
# PAGE TITLE
# -----------------------------------

st.title("AI Generated Business Reports")

# -----------------------------------
# CHECK DATASET
# -----------------------------------

if "df" not in st.session_state:

    st.warning(
        "Please upload dataset first."
    )

    st.stop()

# -----------------------------------
# LOAD DATA
# -----------------------------------

df = st.session_state["df"]

# -----------------------------------
# GENERATE INSIGHTS
# -----------------------------------

insights = generate_insights(df)

# -----------------------------------
# PAGE HEADER
# -----------------------------------

st.markdown("""

# Professional AI Business Report Generator

Generate detailed business intelligence reports automatically.

""")

# -----------------------------------
# EXECUTIVE SUMMARY
# -----------------------------------

st.markdown("---")

st.header("Executive Summary")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Rows",
        insights["rows"]
    )

with col2:

    st.metric(
        "Columns",
        insights["columns"]
    )

with col3:

    st.metric(
        "Missing Values",
        insights["missing_values"]
    )

# -----------------------------------
# SALES INSIGHTS
# -----------------------------------

if insights["sales_column"] is not None:

    st.markdown("---")

    st.subheader("Business Performance")

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "Total Sales",
            insights["total_sales"]
        )

    with c2:

        st.metric(
            "Average Sales",
            insights["average_sales"]
        )

    with c3:

        st.metric(
            "Highest Sales",
            insights["highest_sales"]
        )

    with c4:

        st.metric(
            "Lowest Sales",
            insights["lowest_sales"]
        )

    st.success(
        f"Growth Trend: "
        f"{insights['growth_trend']}"
    )

    st.error(
        f"Anomalies Detected: "
        f"{insights['anomaly_count']}"
    )

# -----------------------------------
# TOP CATEGORIES
# -----------------------------------

st.markdown("---")

st.subheader("Top Categories")

for col, data in insights["top_categories"].items():

    st.success(
        f"{col} -> "
        f"{data['value']} "
        f"({data['count']} records)"
    )

# -----------------------------------
# AI RECOMMENDATIONS
# -----------------------------------

st.markdown("---")

st.subheader("AI Recommendations")

for rec in insights["recommendations"]:

    st.info(rec)

# -----------------------------------
# DATASET PREVIEW
# -----------------------------------

st.markdown("---")

st.subheader("Dataset Preview")

st.dataframe(
    df.head(),
    use_container_width=True
)

# -----------------------------------
# NUMERIC COLUMNS
# -----------------------------------

numeric_columns = insights["numeric_columns"]

# -----------------------------------
# GENERATE PDF
# -----------------------------------

st.markdown("---")

if st.button("Generate AI Report"):

    try:

        pdf = FPDF()

        pdf.add_page()

        # -----------------------------------
        # TITLE
        # -----------------------------------

        pdf.set_font(
            "Arial",
            "B",
            20
        )

        pdf.cell(
            200,
            10,
            "AI Business Analytics Report",
            ln=True,
            align="C"
        )

        pdf.ln(10)

        # -----------------------------------
        # EXECUTIVE SUMMARY
        # -----------------------------------

        pdf.set_font(
            "Arial",
            "B",
            16
        )

        pdf.cell(
            200,
            10,
            "Executive Summary",
            ln=True
        )

        pdf.set_font(
            "Arial",
            "",
            12
        )

        pdf.multi_cell(

            0,

            10,

            f"Rows: {insights['rows']}\n"
            f"Columns: {insights['columns']}\n"
            f"Missing Values: {insights['missing_values']}"
        )

        pdf.ln(5)

        # -----------------------------------
        # BUSINESS INSIGHTS
        # -----------------------------------

        if insights["sales_column"] is not None:

            pdf.set_font(
                "Arial",
                "B",
                16
            )

            pdf.cell(
                200,
                10,
                "Business Insights",
                ln=True
            )

            pdf.set_font(
                "Arial",
                "",
                12
            )

            pdf.multi_cell(

                0,

                10,

                f"Total Sales: {insights['total_sales']}\n"
                f"Average Sales: {insights['average_sales']}\n"
                f"Highest Sales: {insights['highest_sales']}\n"
                f"Lowest Sales: {insights['lowest_sales']}\n"
                f"Growth Trend: {insights['growth_trend']}\n"
                f"Anomalies Detected: {insights['anomaly_count']}"
            )

        pdf.ln(5)

        # -----------------------------------
        # TOP CATEGORIES
        # -----------------------------------

        pdf.set_font(
            "Arial",
            "B",
            16
        )

        pdf.cell(
            200,
            10,
            "Top Categories",
            ln=True
        )

        pdf.set_font(
            "Arial",
            "",
            12
        )

        for col, data in insights["top_categories"].items():

            pdf.multi_cell(

                0,

                10,

                f"{col} -> "
                f"{data['value']} "
                f"({data['count']} records)"
            )

        pdf.ln(5)

        # -----------------------------------
        # RECOMMENDATIONS
        # -----------------------------------

        pdf.set_font(
            "Arial",
            "B",
            16
        )

        pdf.cell(
            200,
            10,
            "AI Recommendations",
            ln=True
        )

        pdf.set_font(
            "Arial",
            "",
            12
        )

        for rec in insights["recommendations"]:

            pdf.multi_cell(
                0,
                10,
                f"- {rec}"
            )

        pdf.ln(5)

        # -----------------------------------
        # DETAILED ANALYSIS
        # -----------------------------------

        pdf.set_font(
            "Arial",
            "B",
            16
        )

        pdf.cell(
            200,
            10,
            "Detailed Numeric Analysis",
            ln=True
        )

        pdf.set_font(
            "Arial",
            "",
            12
        )

        for column in numeric_columns:

            avg_value = round(
                df[column].mean(),
                2
            )

            max_value = round(
                df[column].max(),
                2
            )

            min_value = round(
                df[column].min(),
                2
            )

            std_value = round(
                df[column].std(),
                2
            )

            pdf.multi_cell(

                0,

                10,

                f"{column}\n"
                f"Average: {avg_value}\n"
                f"Highest: {max_value}\n"
                f"Lowest: {min_value}\n"
                f"Standard Deviation: {std_value}\n"
            )

        # -----------------------------------
        # SAVE REPORT
        # -----------------------------------

        report_name = "AI_Business_Report.pdf"

        pdf.output(report_name)

        st.success(
            "AI Report Generated Successfully"
        )

        # -----------------------------------
        # DOWNLOAD BUTTON
        # -----------------------------------

        with open(report_name, "rb") as file:

            st.download_button(

                label="Download AI Report",

                data=file,

                file_name=report_name,

                mime="application/pdf"
            )

    except Exception as e:

        st.error(
            f"Error generating report: {e}"
        )