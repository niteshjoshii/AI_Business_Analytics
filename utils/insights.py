import pandas as pd

# -----------------------------------
# GENERATE BUSINESS INSIGHTS
# -----------------------------------

def generate_insights(df):

    insights = {}

    # -----------------------------------
    # BASIC INFO
    # -----------------------------------

    insights["rows"] = df.shape[0]

    insights["columns"] = df.shape[1]

    insights["missing_values"] = (
        df.isnull().sum().sum()
    )

    # -----------------------------------
    # NUMERIC COLUMNS
    # -----------------------------------

    numeric_columns = []

    for col in df.columns:

        if pd.api.types.is_numeric_dtype(df[col]):

            if "id" not in col.lower():

                numeric_columns.append(col)

    insights["numeric_columns"] = numeric_columns

    # -----------------------------------
    # SALES COLUMN DETECTION
    # -----------------------------------

    sales_column = None

    possible_sales_columns = [

        "sales",
        "revenue",
        "income",
        "profit",
        "amount",
        "price"
    ]

    for col in numeric_columns:

        col_lower = col.lower()

        for keyword in possible_sales_columns:

            if keyword in col_lower:

                sales_column = col
                break

    insights["sales_column"] = sales_column

    # -----------------------------------
    # SALES INSIGHTS
    # -----------------------------------

    if sales_column is not None:

        insights["total_sales"] = round(
            df[sales_column].sum(),
            2
        )

        insights["average_sales"] = round(
            df[sales_column].mean(),
            2
        )

        insights["highest_sales"] = round(
            df[sales_column].max(),
            2
        )

        insights["lowest_sales"] = round(
            df[sales_column].min(),
            2
        )

        # trend
        if len(df[sales_column]) > 1:

            first_value = (
                df[sales_column]
                .iloc[0]
            )

            last_value = (
                df[sales_column]
                .iloc[-1]
            )

            if last_value > first_value:

                insights["growth_trend"] = (
                    "Positive Growth"
                )

            else:

                insights["growth_trend"] = (
                    "Declining Trend"
                )

        # anomalies
        avg_value = (
            df[sales_column]
            .mean()
        )

        std_value = (
            df[sales_column]
            .std()
        )

        upper_limit = (
            avg_value +
            (2 * std_value)
        )

        anomalies = df[
            df[sales_column]
            > upper_limit
        ]

        insights["anomaly_count"] = len(anomalies)

    # -----------------------------------
    # TOP CATEGORIES
    # -----------------------------------

    categorical_columns = []

    for col in df.columns:

        unique_ratio = (
            df[col].nunique()
            / len(df)
        )

        if unique_ratio < 0.5:

            categorical_columns.append(col)

    insights["top_categories"] = {}

    for col in categorical_columns:

        try:

            top_value = (
                df[col]
                .value_counts()
                .idxmax()
            )

            top_count = (
                df[col]
                .value_counts()
                .max()
            )

            insights["top_categories"][col] = {

                "value": top_value,

                "count": int(top_count)
            }

        except:
            pass

    # -----------------------------------
    # AI RECOMMENDATIONS
    # -----------------------------------

    recommendations = []

    if sales_column is not None:

        recommendations.append(
            f"Focus on improving {sales_column} performance."
        )

    if insights["missing_values"] > 0:

        recommendations.append(
            "Dataset contains missing values. Clean data recommended."
        )

    if insights.get("anomaly_count", 0) > 0:

        recommendations.append(
            "Anomalies detected. Business review recommended."
        )

    insights["recommendations"] = recommendations

    return insights