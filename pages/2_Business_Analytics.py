import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------------
# PAGE TITLE
# -----------------------------------

st.title("📊 Advanced Business Analytics")

# -----------------------------------
# CHECK DATASET
# -----------------------------------

if "df" not in st.session_state:

    st.warning(
        "⚠️ Please upload dataset from Home page."
    )

    st.stop()

# -----------------------------------
# LOAD DATA
# -----------------------------------

df = st.session_state["df"]

# -----------------------------------
# DETECT SALES COLUMN
# -----------------------------------

sales_column = None

sales_keywords = [
    "sales",
    "revenue",
    "profit",
    "income",
    "amount"
]

for col in df.columns:

    col_lower = col.lower()

    for keyword in sales_keywords:

        if keyword in col_lower:

            if pd.api.types.is_numeric_dtype(df[col]):

                sales_column = col
                break

# -----------------------------------
# DETECT PRODUCT COLUMN
# -----------------------------------

product_column = None

for col in df.columns:

    col_lower = col.lower()

    if (
        "product" in col_lower
        or "item" in col_lower
        or "service" in col_lower
    ):

        product_column = col
        break

# -----------------------------------
# TOP PRODUCTS
# -----------------------------------

if product_column and sales_column:

    st.subheader("🏆 Top Performing Products")

    top_products = (
        df.groupby(product_column)[sales_column]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top_products,
        x=product_column,
        y=sales_column,
        color=sales_column,
        title="Top Performing Products"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # best product
    best_product = top_products.iloc[0][product_column]

    best_sales = top_products.iloc[0][sales_column]

    st.success(
        f"🏆 Best product/service is "
        f"{best_product} with total "
        f"{sales_column} of "
        f"{round(best_sales, 2)}"
    )

# -----------------------------------
# CATEGORY ANALYSIS
# -----------------------------------

category_column = None

for col in df.columns:

    if "category" in col.lower():

        category_column = col
        break

if category_column and sales_column:

    st.markdown("---")

    st.subheader("📦 Category Performance")

    category_data = (
        df.groupby(category_column)[sales_column]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    category_fig = px.pie(
        category_data,
        names=category_column,
        values=sales_column,
        title="Category Contribution"
    )

    st.plotly_chart(
        category_fig,
        use_container_width=True
    )

    best_category = category_data.iloc[0][category_column]

    st.success(
        f"📈 Best performing category is "
        f"{best_category}"
    )

# -----------------------------------
# MONTHLY SALES TREND
# -----------------------------------

date_column = None

for col in df.columns:

    if "date" in col.lower():

        date_column = col
        break

if date_column and sales_column:

    try:

        st.markdown("---")

        st.subheader("📅 Monthly Sales Trend")

        df[date_column] = pd.to_datetime(
            df[date_column]
        )

        monthly_sales = (
            df.groupby(
                df[date_column].dt.to_period("M")
            )[sales_column]
            .sum()
            .reset_index()
        )

        monthly_sales[date_column] = (
            monthly_sales[date_column]
            .astype(str)
        )

        monthly_fig = px.line(
            monthly_sales,
            x=date_column,
            y=sales_column,
            markers=True,
            title="Monthly Sales Trend"
        )

        st.plotly_chart(
            monthly_fig,
            use_container_width=True
        )

    except:

        st.warning(
            "⚠️ Date column processing failed."
        )

# -----------------------------------
# BUSINESS RECOMMENDATIONS
# -----------------------------------

st.markdown("---")

st.header("💡 AI Business Recommendations")

recommendations = []

# sales recommendation
if sales_column:

    avg_sales = df[sales_column].mean()

    max_sales = df[sales_column].max()

    if max_sales > avg_sales * 2:

        recommendations.append(
            "🚀 Some products/services are performing extremely well. Increase marketing on these areas."
        )

# missing values
missing_values = df.isnull().sum().sum()

if missing_values > 0:

    recommendations.append(
        "⚠️ Dataset contains missing values. Better data quality can improve insights."
    )

# duplicates
duplicate_rows = df.duplicated().sum()

if duplicate_rows > 0:

    recommendations.append(
        "⚠️ Duplicate records detected. Clean data improves analytics accuracy."
    )

# show recommendations
for rec in recommendations:

    st.info(rec)

if len(recommendations) == 0:

    st.success(
        "✅ Business performance looks stable."
    )