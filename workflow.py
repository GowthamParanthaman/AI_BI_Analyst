from langgraph.graph import (
    StateGraph,
    END
)

from graph.state import BIState

# ==========================
# Agents
# ==========================

from agents.data_understanding_agent import (
    understand_dataset
)

from agents.cleaning_agent import (
    analyze_cleaning_requirements
)

from agents.eda_agent import (
    generate_eda
)

from agents.kpi_agent import (
    detect_kpis
)

from agents.insight_agent import (
    generate_insights
)

from agents.visualization_agent import (
    recommend_visualizations
)

from agents.dashboard_agent import (
    generate_dashboard_config
)

from agents.report_agent import (
    generate_report
)

# ==========================
# Supervisor Node
# ==========================

def supervisor_node(
    state: BIState
):

    print(
        "\n🚀 Running Supervisor Node"
    )

    df = state["df"]

    if df.isnull().sum().sum() > 0:

        state["route"] = "cleaning"

    else:

        state["route"] = "eda"

    print(
        f"✅ Route Selected: {state['route']}"
    )

    return state


# ==========================
# Data Understanding Node
# ==========================

def data_understanding_node(
    state: BIState
):

    print(
        "\n🚀 Running Data Understanding Node"
    )

    state["data_understanding"] = (
        understand_dataset(
            state["df"]
        )
    )

    print(
        "✅ Data Understanding Completed"
    )

    return state


# ==========================
# Cleaning Node
# ==========================

def cleaning_node(
    state: BIState
):

    print(
        "\n🚀 Running Cleaning Node"
    )

    state["cleaning_report"] = (
        analyze_cleaning_requirements(
            state["df"]
        )
    )

    print(
        "✅ Cleaning Node Completed"
    )

    return state


# ==========================
# EDA Node
# ==========================

def eda_node(
    state: BIState
):

    print(
        "\n🚀 Running EDA Node"
    )

    state["eda_result"] = (
        generate_eda(
            state["df"]
        )
    )

    print(
        "✅ EDA Node Completed"
    )

    return state


# ==========================
# KPI Node
# ==========================

def kpi_node(
    state: BIState
):

    print(
        "\n🚀 Running KPI Node"
    )

    state["kpi_result"] = (
        detect_kpis(
            state["df"]
        )
    )

    print(
        "✅ KPI Node Completed"
    )

    return state


# ==========================
# Insight Node
# ==========================

def insight_node(
    state: BIState
):

    print(
        "\n🚀 Running Insight Node"
    )

    state["insights"] = (
        generate_insights(
            state["df"],
            state["kpi_result"]
        )
    )

    print(
        "✅ Insight Node Completed"
    )

    return state


# ==========================
# Visualization Node
# ==========================

def visualization_node(
    state: BIState
):

    print(
        "\n🚀 Running Visualization Node"
    )

    state["visualization_result"] = (
        recommend_visualizations(
            state["df"]
        )
    )

    print(
        "✅ Visualization Node Completed"
    )

    return state


# ==========================
# Dashboard Node
# ==========================

def dashboard_node(
    state: BIState
):

    print(
        "\n🚀 Running Dashboard Node"
    )

    state["dashboard_config"] = (
        generate_dashboard_config(
            state["df"]
        )
    )

    print(
        "✅ Dashboard Node Completed"
    )

    return state


# ==========================
# Report Node
# ==========================

def report_node(
    state: BIState
):

    print(
        "\n🚀 Running Report Node"
    )

    state["report_result"] = (
        generate_report(
            state["eda_result"],
            state["kpi_result"],
            state["insights"]
        )
    )

    print(
        "✅ Report Node Completed"
    )

    return state


# ==========================
# Build Graph
# ==========================

workflow = StateGraph(
    BIState
)

workflow.add_node(
    "supervisor",
    supervisor_node
)

workflow.add_node(
    "data_understanding",
    data_understanding_node
)

workflow.add_node(
    "cleaning",
    cleaning_node
)

workflow.add_node(
    "eda",
    eda_node
)

workflow.add_node(
    "kpi",
    kpi_node
)

workflow.add_node(
    "insights",
    insight_node
)

workflow.add_node(
    "visualizations",
    visualization_node
)

workflow.add_node(
    "dashboard",
    dashboard_node
)

workflow.add_node(
    "report",
    report_node
)

# ==========================
# Entry Point
# ==========================

workflow.set_entry_point(
    "supervisor"
)

# ==========================
# Supervisor -> Data Understanding
# ==========================

workflow.add_edge(
    "supervisor",
    "data_understanding"
)

# ==========================
# Conditional Routing
# ==========================

workflow.add_conditional_edges(
    "data_understanding",
    lambda state: state["route"],
    {
        "cleaning": "cleaning",
        "eda": "eda"
    }
)

# ==========================
# Main Flow
# ==========================

workflow.add_edge(
    "cleaning",
    "eda"
)

workflow.add_edge(
    "eda",
    "kpi"
)

workflow.add_edge(
    "kpi",
    "insights"
)

workflow.add_edge(
    "insights",
    "visualizations"
)

workflow.add_edge(
    "visualizations",
    "dashboard"
)

workflow.add_edge(
    "dashboard",
    "report"
)

workflow.add_edge(
    "report",
    END
)

# ==========================
# Compile Graph
# ==========================

app_graph = workflow.compile()