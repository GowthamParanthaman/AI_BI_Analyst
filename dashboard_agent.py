# agents/dashboard_agent.py

import pandas as pd


def generate_dashboard_config(
    df: pd.DataFrame
):
    """
    Generate dashboard configuration automatically
    from dataset structure.
    """

    # ==================================
    # Column Detection
    # ==================================

    numerical_columns = (
        df.select_dtypes(
            include=["int64", "float64"]
        )
        .columns
        .tolist()
    )

    categorical_columns = (
        df.select_dtypes(
            include=["object", "category"]
        )
        .columns
        .tolist()
    )

    datetime_columns = (
        df.select_dtypes(
            include=["datetime64[ns]"]
        )
        .columns
        .tolist()
    )

    # ==================================
    # KPI Selection
    # ==================================

    primary_kpis = numerical_columns[:4]

    # ==================================
    # Chart Recommendations
    # ==================================

    charts = []

    # ------------------------------
    # Bar Chart
    # ------------------------------

    if (
        len(categorical_columns) > 0
        and len(numerical_columns) > 0
    ):

        charts.append(
            {
                "chart_type": "bar",
                "title": f"{numerical_columns[0]} by {categorical_columns[0]}",
                "x": categorical_columns[0],
                "y": numerical_columns[0]
            }
        )

    # ------------------------------
    # Scatter Chart
    # ------------------------------

    if len(numerical_columns) >= 2:

        charts.append(
            {
                "chart_type": "scatter",
                "title": f"{numerical_columns[0]} vs {numerical_columns[1]}",
                "x": numerical_columns[0],
                "y": numerical_columns[1]
            }
        )

    # ------------------------------
    # Histogram
    # ------------------------------

    if len(numerical_columns) > 0:

        charts.append(
            {
                "chart_type": "histogram",
                "title": f"{numerical_columns[0]} Distribution",
                "x": numerical_columns[0]
            }
        )

    # ------------------------------
    # Box Plot
    # ------------------------------

    if len(numerical_columns) > 0:

        charts.append(
            {
                "chart_type": "box",
                "title": f"{numerical_columns[0]} Outlier Analysis",
                "y": numerical_columns[0]
            }
        )

    # ------------------------------
    # Correlation Heatmap
    # ------------------------------

    if len(numerical_columns) >= 2:

        charts.append(
            {
                "chart_type": "heatmap",
                "title": "Correlation Matrix"
            }
        )

    # ------------------------------
    # Line Chart
    # ------------------------------

    if (
        len(datetime_columns) > 0
        and len(numerical_columns) > 0
    ):

        charts.append(
            {
                "chart_type": "line",
                "title": f"{numerical_columns[0]} Trend",
                "x": datetime_columns[0],
                "y": numerical_columns[0]
            }
        )

    # ==================================
    # Dataset Summary
    # ==================================

    dataset_summary = {

        "rows":
        int(df.shape[0]),

        "columns":
        int(df.shape[1]),

        "missing_values":
        int(
            df.isnull()
            .sum()
            .sum()
        ),

        "duplicate_rows":
        int(
            df.duplicated()
            .sum()
        )
    }

    # ==================================
    # Final Dashboard Config
    # ==================================

    dashboard_config = {

        "dashboard_title":
        "Executive Business Dashboard",

        "dashboard_type":
        "AI Powered Dashboard",

        "dataset_summary":
        dataset_summary,

        "primary_kpis":
        primary_kpis,

        "numerical_columns":
        numerical_columns,

        "categorical_columns":
        categorical_columns,

        "datetime_columns":
        datetime_columns,

        "recommended_charts":
        charts

    }

    return dashboard_config