import streamlit as st
import pandas as pd
import json


from agents.eda_agent import generate_eda
from agents.kpi_agent import detect_kpis
from agents.insight_agent import generate_insights
from agents.report_agent import generate_report
from agents.visualization_agent import recommend_visualizations
from agents.cleaning_agent import analyze_cleaning_requirements
from utils.dashboard_renderer import render_dashboard
from agents.dashboard_agent import (
    generate_dashboard_config
)
from agents.chat_analyst_agent import (
    ask_data_question
)
from graph.workflow import app_graph
from graph.state import BIState


st.set_page_config(
    page_title="AI BI Analyst",
    layout="wide"
)
if "cleaning_report" not in st.session_state:
    st.session_state.cleaning_report = None

if "eda_result" not in st.session_state:
    st.session_state.eda_result = None

if "kpi_result" not in st.session_state:
    st.session_state.kpi_result = None

if "insights" not in st.session_state:
    st.session_state.insights = None

if "visualization_result" not in st.session_state:
    st.session_state.visualization_result = None

if "report_result" not in st.session_state:
    st.session_state.report_result = None
    
if "dashboard_config" not in st.session_state:
    st.session_state.dashboard_config = None 
    

if "dashboard_generated" not in st.session_state:
    st.session_state.dashboard_generated = False
    
    
st.title("📊 AI Powered Business Intelligence Analyst")

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.session_state.df = df

    st.subheader("Dataset Preview")

    st.dataframe(df.head())

    # ==================================
    # LANGGRAPH PIPELINE
    # ==================================

    st.header("⚡ LangGraph Pipeline")

    if st.button(
        "Run Complete AI Workflow"
    ):

        with st.spinner(
            "Running LangGraph Workflow..."
        ):

                initial_state: BIState = {
                        "df": df,
                        "route": "",
                        "data_understanding": None,
                        "cleaning_report": None,
                        "eda_result": None,
                        "kpi_result": None,
                        "insights": None,
                        "visualization_result": None,
                        "dashboard_config": None,
                        "report_result": None
                    }
                try:
                    result = app_graph.invoke(
                        initial_state
                    )

                    st.success(
                        "Workflow Completed Successfully"
                    )

                    st.subheader("🧹 Cleaning Report")
                    st.write(
                        result["cleaning_report"]
                    )

                    st.subheader("📊 EDA Result")
                    st.write(
                        result["eda_result"]
                    )

                    st.subheader("📈 KPI Result")
                    st.write(
                        result["kpi_result"]
                    )

                    st.subheader("🧠 Insights")
                    st.write(
                        result["insights"]
                    )

                    st.subheader("📉 Visualization Result")
                    st.write(
                        result["visualization_result"]
                    )

                    st.subheader("🚀 Dashboard Config")
                    st.json(
                        result["dashboard_config"]
                    )

                    st.subheader("📄 Report Result")
                    st.write(
                        result["report_result"]
                    )

                except Exception as e:

                    st.error(
                        f"Workflow Error: {e}"
                    )
# ==================================
# Data Cleaning Agent
# ==================================

    st.header("🧹 Data Cleaning Agent")

    if st.button("Analyze Data Quality"):

        with st.spinner(
            "AI is analyzing data quality..."
        ):

            st.session_state.cleaning_report = (
                analyze_cleaning_requirements(df)
            )

    if st.session_state.cleaning_report is not None:

        st.subheader(
            "📋 Data Quality Assessment Report"
        )

        st.markdown(
            st.session_state.cleaning_report
        )    

# ==================================
# EDA Agent
# ==================================

    st.header("📊 EDA Agent")

    if st.button("Generate EDA Report"):

        with st.spinner(
            "Generating AI EDA Report..."
        ):

            st.session_state.eda_result = (
                generate_eda(df)
            )

    if st.session_state.eda_result is not None:
        eda_result = (
            st.session_state.eda_result
        )

        st.subheader("📌 Dataset Overview")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Rows", eda_result["rows"])

        with col2:
            st.metric("Columns", eda_result["columns"])

        with col3:
            st.metric(
                "Missing Values",
                eda_result["total_missing_values"]
            )

        with col4:
            st.metric(
                "Duplicate Rows",
                eda_result["duplicate_rows"]
            )

        st.subheader(
            "🤖 AI Generated EDA Report"
        )

        st.markdown(
            eda_result["ai_summary"]
        )
# ==================================
# KPI Agent
# ==================================

    st.header("📈 KPI Agent")

    if st.button("Generate KPI Analysis"):

        with st.spinner(
            "Analyzing Business KPIs..."
        ):

            st.session_state.kpi_result = (
                detect_kpis(df)
            )

    if st.session_state.kpi_result is not None:

        st.subheader("📊 KPI Analysis Report")

        st.markdown(
            st.session_state.kpi_result
        )
# ==================================
# Insight Agent
# ==================================

    st.header("🧠 Insight Agent")

    if "kpi_result" in st.session_state:

        if st.button("Generate Business Insights"):

            with st.spinner(
                "Generating Business Insights..."
            ):

                st.session_state.insights = (
                    generate_insights(
                        df,
                        st.session_state.kpi_result
                    )
                )

    if st.session_state.insights is not None:

        st.subheader(
            "💡 Strategic Business Insights"
        )

        st.markdown(
            st.session_state.insights
        )
# ==================================
# Visualization Agent
# ==================================

    st.header("📊 Visualization Agent")

    if st.button(
        "Generate Visualization Recommendations"
    ):

        with st.spinner(
            "Generating Visualization Recommendations..."
        ):

            st.session_state.visualization_result = (
                recommend_visualizations(df)
            )

    if st.session_state.visualization_result is not None:

        st.subheader(
            "📈 Visualization Recommendations"
        )

        st.markdown(
            st.session_state.visualization_result
        )
        
# ==================================
# AI Dashboard Agent
# ==================================

    st.header("🚀 AI Dashboard Agent")

    st.markdown(
        """
        Generate an executive dashboard automatically
        using dataset analysis and intelligent chart selection.
        """
    )

    col1, col2 = st.columns(2)

    with col1:

        generate_dashboard = st.button(
            "🚀 Generate Dashboard",
            use_container_width=True
        )

    with col2:

        clear_dashboard = st.button(
            "🗑️ Clear Dashboard",
            use_container_width=True
        )

    # ==================================
    # Clear Dashboard
    # ==================================

    if clear_dashboard:

        st.session_state.dashboard_config = None

        st.success(
            "Dashboard cleared successfully."
        )

    # ==================================
    # Generate Dashboard
    # ==================================

    if generate_dashboard:

        with st.spinner(
            "Generating Executive Dashboard..."
        ):

            try:

                dashboard_config = (
                    generate_dashboard_config(df)
                )

                st.session_state.dashboard_config = (
                    dashboard_config
                )

                st.success(
                    "Dashboard generated successfully."
                )

            except Exception as e:

                st.error(
                    f"Dashboard generation failed: {e}"
                )

    # ==================================
    # Render Dashboard
    # ==================================

    if st.session_state.dashboard_config:

        st.divider()

        st.subheader(
            "📊 Generated Dashboard"
        )

        render_dashboard(
            df,
            st.session_state.dashboard_config
        )

        # Debug Panel

        with st.expander(
            "🔍 Dashboard Configuration"
        ):

            st.json(
                st.session_state.dashboard_config
            )     
#=====================
# Better Report Agent
#=====================

st.header("📄 Report Agent")
st.subheader("Debug Info")

st.write(
    "EDA Result:",
    st.session_state.get("eda_result")
)

st.write(
    "KPI Result:",
    st.session_state.get("kpi_result")
)

st.write(
    "Insights:",
    st.session_state.get("insights")
)

if (
    st.session_state.eda_result is not None
    and st.session_state.kpi_result is not None
    and st.session_state.insights is not None
):

    if st.button(
        "Generate Final Report"
    ):

        with st.spinner(
            "Generating Final Executive Report..."
        ):

            st.session_state.report_result = (
                generate_report(
                    st.session_state.eda_result,
                    st.session_state.kpi_result,
                    st.session_state.insights
                )
            )

if st.session_state.report_result:

    st.success(
        "Report Generated Successfully"
    )

    with open(
        st.session_state.report_result,
        "rb"
    ) as pdf_file:

        st.download_button(
            label="📥 Download PDF Report",
            data=pdf_file,
            file_name="AI_BI_Report.pdf",
            mime="application/pdf"
        )
        
# ==================================
# AI Data Chat Agent
# ==================================
    
    # ==================================
# AI Data Chat Agent
# ==================================

st.header("💬 AI Data Chat")

question = st.text_input(
    "Ask a question about your dataset"
)

if st.button("Ask AI Analyst"):

        if question:

            with st.spinner("Analyzing data..."):

                try:

                    answer = ask_data_question(
                        st.session_state.df,
                        question
                    )

                    st.success(
                        "Analysis Complete"
                    )

                    st.markdown(
                        answer
                    )

                except Exception as e:

                    st.error(
                        f"Chat Agent Error: {e}"
                    )