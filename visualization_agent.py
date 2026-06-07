from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.2
)


def recommend_visualizations(
    df: pd.DataFrame
):

    numerical_columns = (
        df.select_dtypes(
            include=["int64", "float64"]
        )
        .columns.tolist()
    )

    categorical_columns = (
        df.select_dtypes(
            include=["object", "category"]
        )
        .columns.tolist()
    )

    missing_values = (
        df.isnull()
        .sum()
        .to_dict()
    )

    duplicate_rows = int(
        df.duplicated().sum()
    )

    summary_stats = (
        df.describe(
            include="all"
        )
        .fillna("")
        .to_string()
    )

    dataset_info = f"""
DATASET OVERVIEW

Rows: {df.shape[0]}
Columns: {df.shape[1]}

COLUMN NAMES

{list(df.columns)}

NUMERICAL COLUMNS

{numerical_columns}

CATEGORICAL COLUMNS

{categorical_columns}

MISSING VALUES

{missing_values}

DUPLICATE ROWS

{duplicate_rows}

SUMMARY STATISTICS

{summary_stats}

SAMPLE DATA

{df.head(10).to_string()}
"""

    prompt = ChatPromptTemplate.from_template(
        """
You are a Senior BI Consultant,
Data Visualization Architect,
and Executive Dashboard Designer.

Analyze the dataset information.

DATASET INFORMATION

{dataset_info}

=================================================
TASK 1: DATASET UNDERSTANDING
=================================================

Identify:

- Business Domain
- Dataset Purpose
- Key Metrics
- Key Dimensions
- Business Goals

=================================================
TASK 2: KPI RECOMMENDATIONS
=================================================

Recommend:

- Primary KPIs
- Secondary KPIs
- Executive KPIs

Explain:

- Why each KPI matters
- Business value
- Recommended KPI card

=================================================
TASK 3: VISUALIZATION RECOMMENDATIONS
=================================================

Recommend the BEST charts.

For EACH chart provide:

Chart Name:
Chart Type:
X-Axis:
Y-Axis:
Purpose:
Expected Insight:

Allowed Charts:

- KPI Cards
- Bar Chart
- Line Chart
- Scatter Plot
- Histogram
- Box Plot
- Pie Chart
- Heatmap

Recommend between 5 and 10 charts.

=================================================
TASK 4: DASHBOARD DESIGN
=================================================

Design an executive dashboard.

Example:

Row 1:
KPI Cards

Row 2:
Revenue Trend | Profit Trend

Row 3:
Category Analysis | Regional Analysis

Row 4:
Customer Insights

=================================================
TASK 5: EXECUTIVE INSIGHTS
=================================================

Provide:

- Top Opportunities
- Key Risks
- Strategic Recommendations

=================================================
RULES
=================================================

- Use ONLY dataset columns.
- Do NOT invent fields.
- Focus on business decisions.
- Return markdown format.
"""
    )

    try:

        chain = prompt | llm

        response = chain.invoke(
            {
                "dataset_info": dataset_info
            }
        )

        return str(
            response.content
        )

    except Exception as e:

        return (
            f"Visualization Agent Error: {e}"
        )