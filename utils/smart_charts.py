import pandas as pd
import plotly.express as px

# -----------------------------------
# SMART CHART GENERATOR
# -----------------------------------

def generate_smart_charts(df):

    charts = []

    # -----------------------------------
    # DETECT COLUMN TYPES
    # -----------------------------------

    numeric_columns = []

    categorical_columns = []

    date_columns = []

    for col in df.columns:

        # numeric
        if pd.api.types.is_numeric_dtype(df[col]):

            if "id" not in col.lower():

                numeric_columns.append(col)

        # date
        elif "date" in col.lower():

            date_columns.append(col)

        # category
        else:

            unique_ratio = (
                df[col].nunique()
                / len(df)
            )

            if unique_ratio < 0.5:

                categorical_columns.append(col)

    # -----------------------------------
    # LINE CHART
    # -----------------------------------

    if len(date_columns) > 0:

        for num_col in numeric_columns:

            fig = px.line(

                df,

                x=date_columns[0],

                y=num_col,

                title=f"{num_col} Trend Over Time"
            )

            charts.append({

                "title": f"{num_col} Trend",

                "figure": fig,

                "insight":
                f"{num_col} trend analysis over time."
            })

    # -----------------------------------
    # BAR CHART
    # -----------------------------------

    if len(categorical_columns) > 0:

        for cat_col in categorical_columns:

            for num_col in numeric_columns:

                grouped_df = (

                    df.groupby(cat_col)[num_col]
                    .mean()
                    .reset_index()

                )

                fig = px.bar(

                    grouped_df,

                    x=cat_col,

                    y=num_col,

                    title=f"{num_col} by {cat_col}"
                )

                charts.append({

                    "title":
                    f"{num_col} by {cat_col}",

                    "figure": fig,

                    "insight":
                    f"Comparison of {num_col} across {cat_col}."
                })

    # -----------------------------------
    # HISTOGRAM
    # -----------------------------------

    for num_col in numeric_columns:

        fig = px.histogram(

            df,

            x=num_col,

            nbins=30,

            title=f"{num_col} Distribution"
        )

        charts.append({

            "title":
            f"{num_col} Distribution",

            "figure": fig,

            "insight":
            f"Distribution analysis of {num_col}."
        })

    # -----------------------------------
    # SCATTER PLOT
    # -----------------------------------

    if len(numeric_columns) >= 2:

        fig = px.scatter(

            df,

            x=numeric_columns[0],

            y=numeric_columns[1],

            title=
            f"{numeric_columns[0]} vs "
            f"{numeric_columns[1]}"
        )

        charts.append({

            "title":
            "Scatter Relationship",

            "figure": fig,

            "insight":
            "Relationship between numeric variables."
        })

    # -----------------------------------
    # HEATMAP
    # -----------------------------------

    if len(numeric_columns) > 1:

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

        charts.append({

            "title":
            "Correlation Heatmap",

            "figure": fig,

            "insight":
            "Correlation between numeric columns."
        })

    return charts