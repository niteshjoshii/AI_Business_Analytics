import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

from sklearn.linear_model import LinearRegression

# -----------------------------------
# PAGE TITLE
# -----------------------------------

st.title("📈 AI Sales Forecasting")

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
# FORECASTING
# -----------------------------------

if sales_column:

    st.success(
        f"✅ Forecasting based on {sales_column}"
    )

    try:

        # create index
        df["Index"] = np.arange(len(df))

        X = df[["Index"]]

        y = df[sales_column]

        # train model
        model = LinearRegression()

        model.fit(X, y)

        # future prediction
        future_index = np.arange(
            len(df),
            len(df) + 30
        ).reshape(-1, 1)

        predictions = model.predict(
            future_index
        )

        # future dataframe
        future_df = pd.DataFrame({

            "Future_Day": range(1, 31),

            "Predicted_Sales": predictions

        })

        # -----------------------------------
        # FORECAST CHART
        # -----------------------------------

        forecast_fig = px.line(
            future_df,
            x="Future_Day",
            y="Predicted_Sales",
            markers=True,
            title="📈 Future Sales Prediction"
        )

        st.plotly_chart(
            forecast_fig,
            use_container_width=True
        )

        # -----------------------------------
        # GROWTH ANALYSIS
        # -----------------------------------

        st.subheader("🤖 Forecast Insights")

        predicted_growth = (
            (
                predictions[-1] - y.iloc[-1]
            )
            / y.iloc[-1]
        ) * 100

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Predicted Sales",
                round(predictions[-1], 2)
            )

        with col2:

            st.metric(
                "Expected Growth %",
                round(predicted_growth, 2)
            )

        # -----------------------------------
        # GROWTH STATUS
        # -----------------------------------

        if predicted_growth > 0:

            st.success(
                "🚀 Business growth trend is positive."
            )

            st.info(
                "Business is expected to grow in future based on current trend."
            )

        else:

            st.warning(
                "⚠️ Growth trend looks weak."
            )

            st.info(
                "Current business trend may require optimization."
            )

    except Exception as e:

        st.error(f"❌ Forecasting Error: {e}")

else:

    st.warning(
        "⚠️ No sales/revenue column detected."
    )