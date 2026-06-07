import streamlit as st
import pandas as pd

from utils.chart_utils import (
    create_bar_chart,
    create_line_chart,
    create_pie_chart,
    create_histogram,
    create_scatter_chart,
    create_box_plot,
    create_correlation_heatmap
)


def render_dashboard(
    df: pd.DataFrame,
    dashboard_config: dict
):

    # ==================================
    # Dashboard Header
    # ==================================

    st.markdown(
        f"# {dashboard_config.get('dashboard_title', 'Executive Dashboard')}"
    )

    st.caption(
        f"""
Rows: {df.shape[0]:,}
|
Columns: {df.shape[1]:,}
|
Dashboard Type:
{dashboard_config.get('dashboard_type', 'Business Dashboard')}
"""
    )

    st.divider()

    # ==================================
    # KPI SECTION
    # ==================================

    st.markdown(
        "## 📊 Executive KPI Overview"
    )

    kpis = dashboard_config.get(
        "primary_kpis",
        []
    )

    numeric_kpis = [
        col
        for col in kpis
        if col in df.columns
        and pd.api.types.is_numeric_dtype(
            df[col]
        )
    ]

    if len(numeric_kpis) > 0:

        cols = st.columns(
            min(
                len(numeric_kpis),
                4
            )
        )

        for i, kpi in enumerate(
            numeric_kpis[:4]
        ):

            value = (
                df[kpi]
                .fillna(0)
                .sum()
            )

            cols[i].metric(
                label=kpi,
                value=f"{value:,.2f}"
            )

    else:

        st.info(
            "No KPI metrics available."
        )

    st.divider()

    # ==================================
    # CHARTS SECTION
    # ==================================

    st.markdown(
        "## 📈 Business Dashboard"
    )

    charts = dashboard_config.get(
        "recommended_charts",
        []
    )

    if not charts:

        st.warning(
            "No charts available."
        )

        return

    col1, col2 = st.columns(2)

    for idx, chart in enumerate(
        charts
    ):

        container = (
            col1
            if idx % 2 == 0
            else col2
        )

        with container:

            try:

                chart_type = chart.get(
                    "chart_type"
                )

                chart_title = chart.get(
                    "title",
                    "Untitled Chart"
                )

                chart_purpose = chart.get(
                    "purpose",
                    ""
                )

                x = chart.get("x")
                y = chart.get("y")

                st.markdown(
                    f"### {chart_title}"
                )

                if chart_purpose:

                    st.caption(
                        chart_purpose
                    )

                fig = None

                # ======================
                # BAR
                # ======================

                if chart_type == "bar":

                    fig = create_bar_chart(
                        df,
                        x,
                        y
                    )

                # ======================
                # LINE
                # ======================

                elif chart_type == "line":

                    fig = create_line_chart(
                        df,
                        x,
                        y
                    )

                # ======================
                # PIE
                # ======================

                elif chart_type == "pie":

                    fig = create_pie_chart(
                        df,
                        x,
                        y
                    )

                # ======================
                # HISTOGRAM
                # ======================

                elif chart_type == "histogram":

                    fig = create_histogram(
                        df,
                        x
                    )

                # ======================
                # SCATTER
                # ======================

                elif chart_type == "scatter":

                    fig = create_scatter_chart(
                        df,
                        x,
                        y
                    )

                # ======================
                # BOX
                # ======================

                elif chart_type == "box":

                    fig = create_box_plot(
                        df,
                        y
                    )

                # ======================
                # HEATMAP
                # ======================

                elif chart_type == "heatmap":

                    fig = (
                        create_correlation_heatmap(
                            df
                        )
                    )

                # ======================
                # UNKNOWN
                # ======================

                else:

                    st.warning(
                        f"Unsupported chart type: {chart_type}"
                    )

                if fig is not None:

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

            except Exception as e:

                st.error(
                    f"""
Chart Failed

Title:
{chart.get('title')}

Error:
{str(e)}
"""
                )

    st.divider()

    # ==================================
    # EXECUTIVE SUMMARY
    # ==================================

    executive_summary = (
        dashboard_config.get(
            "executive_summary",
            ""
        )
    )

    if executive_summary:

        st.markdown(
            "## 🧠 Executive Summary"
        )

        st.info(
            executive_summary
        )

    # ==================================
    # RECOMMENDATIONS
    # ==================================

    recommendations = (
        dashboard_config.get(
            "recommendations",
            []
        )
    )

    if recommendations:

        st.markdown(
            "## 🚀 Strategic Recommendations"
        )

        for rec in recommendations:

            st.success(
                rec
            )

    # ==================================
    # DEBUG PANEL
    # ==================================

    with st.expander(
        "🔍 Dashboard Configuration"
    ):

        st.json(
            dashboard_config
        )