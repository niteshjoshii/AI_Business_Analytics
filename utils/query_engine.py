import pandas as pd
import plotly.express as px

# -----------------------------------
# NLP QUERY ENGINE
# -----------------------------------

def process_query(query, df):

    query = query.lower()

    response = {}

    # -----------------------------------
    # DETECT NUMERIC COLUMNS
    # -----------------------------------

    numeric_columns = []

    for col in df.columns:

        if pd.api.types.is_numeric_dtype(df[col]):

            numeric_columns.append(col)

    # -----------------------------------
    # DETECT CATEGORICAL COLUMNS
    # -----------------------------------

    categorical_columns = []

    for col in df.columns:

        unique_ratio = (
            df[col].nunique()
            / len(df)
        )

        if unique_ratio < 0.5:

            categorical_columns.append(col)

    # -----------------------------------
    # TOP ANALYSIS
    # -----------------------------------

    if "top" in query:

        if len(categorical_columns) > 0 and len(numeric_columns) > 0:

            category_col = categorical_columns[0]

            numeric_col = numeric_columns[0]

            grouped_df = (

                df.groupby(category_col)[numeric_col]
                .sum()
                .reset_index()

            )

            grouped_df = grouped_df.sort_values(

                by=numeric_col,

                ascending=False

            ).head(5)

            fig = px.bar(

                grouped_df,

                x=category_col,

                y=numeric_col,

                title=f"Top {category_col} by {numeric_col}"
            )

            response["type"] = "chart"

            response["message"] = (
                f"Showing top "
                f"{category_col} by {numeric_col}."
            )

            response["data"] = grouped_df

            response["figure"] = fig

            return response

    # -----------------------------------
    # AVERAGE ANALYSIS
    # -----------------------------------

    if "average" in query or "mean" in query:

        averages = {}

        for col in numeric_columns:

            averages[col] = round(
                df[col].mean(),
                2
            )

        response["type"] = "text"

        response["message"] = averages

        return response

    # -----------------------------------
    # CORRELATION ANALYSIS
    # -----------------------------------

    if "correlation" in query:

        correlation = (
            df[numeric_columns]
            .corr()
        )

        fig = px.imshow(

            correlation,

            text_auto=True,

            color_continuous_scale="Blues",

            title="Correlation Heatmap"
        )

        response["type"] = "chart"

        response["message"] = (
            "Showing correlation heatmap."
        )

        response["figure"] = fig

        return response

    # -----------------------------------
    # TREND ANALYSIS
    # -----------------------------------

    if "trend" in query:

        if len(numeric_columns) > 0:

            num_col = numeric_columns[0]

            fig = px.line(

                df,

                y=num_col,

                title=f"{num_col} Trend"
            )

            response["type"] = "chart"

            response["message"] = (
                f"Showing trend analysis for "
                f"{num_col}."
            )

            response["figure"] = fig

            return response

    # -----------------------------------
    # DEFAULT RESPONSE
    # -----------------------------------

    response["type"] = "text"

    response["message"] = (
        "Query not understood."
    )

    return response
