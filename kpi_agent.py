from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.2
)


def detect_kpis(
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

    dataset_info = f"""
Rows: {df.shape[0]}
Columns: {df.shape[1]}

Column Names:
{list(df.columns)}

Data Types:
{df.dtypes.astype(str).to_dict()}

Numerical Columns:
{numerical_columns}

Categorical Columns:
{categorical_columns}

Summary Statistics:
{df.describe(include='all').fillna('').to_string()}

Sample Data:
{df.head(10).to_string()}
"""

    prompt = ChatPromptTemplate.from_template(
        """
You are a Senior Business Intelligence Analyst,
KPI Consultant,
and Executive Dashboard Specialist.

DATASET INFORMATION

{dataset_info}

Generate a KPI Analysis Report.

## Dataset Understanding

Explain:
- Business domain
- Dataset purpose
- Business objective

## Primary KPIs

Identify the most important KPIs.

For each KPI provide:

- KPI Name
- Business Importance
- Formula (if applicable)
- Executive Impact

## Revenue KPIs

Identify revenue-related KPIs.

## Profitability KPIs

Identify profit-related KPIs.

## Customer KPIs

Identify customer-related KPIs.

## Operational KPIs

Identify operational KPIs.

## Dashboard KPIs

Recommend the TOP 5 KPIs that should appear
on an executive dashboard.

## Business Recommendations

Provide actionable recommendations.

## Executive Summary

Provide a concise executive summary.

Rules:

- Use only available dataset information.
- Do not invent columns.
- Mention assumptions.
- Return markdown format.
"""
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "dataset_info": dataset_info
        }
    )

    return str(
        response.content
    )