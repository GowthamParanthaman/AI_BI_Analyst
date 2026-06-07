from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.2
)


def generate_insights(
    df: pd.DataFrame,
    kpi_data
):

    dataset_context = f"""
Rows: {df.shape[0]}
Columns: {df.shape[1]}

Column Names:
{list(df.columns)}

Numerical Columns:
{
df.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()
}

Categorical Columns:
{
df.select_dtypes(
    include=["object", "category"]
).columns.tolist()
}
"""

    prompt = ChatPromptTemplate.from_template(
        """
You are a Senior Business Intelligence Consultant,
Business Analyst,
and Strategy Advisor.

DATASET INFORMATION

{dataset_context}

KPI ANALYSIS

{kpis}

Generate a professional executive insight report.

## Executive Summary

Provide a concise business overview.

## Key Insights

Identify the most important findings.

## Opportunities

Identify growth opportunities.

## Risks

Identify business risks and concerns.

## Strategic Recommendations

Provide actionable recommendations.

## Executive Action Plan

Provide 3-5 next actions leadership should take.

Rules:

- Be business focused.
- Use KPI results.
- Avoid generic statements.
- Use markdown headings.
- Use bullet points.
- Keep recommendations actionable.
"""
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "dataset_context": dataset_context,
            "kpis": str(kpi_data)
        }
    )

    return str(
        response.content
    )