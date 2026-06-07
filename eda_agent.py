from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.2
)


def generate_eda(df: pd.DataFrame):

    # ==========================
    # Dataset Metadata
    # ==========================

    numerical_cols = df.select_dtypes(
        include=["int64", "float64"]
    ).columns.tolist()

    categorical_cols = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    summary_stats = (
        df.describe(include="all")
        .fillna("")
        .to_string()
    )

    sample_data = (
        df.head(10)
        .to_string()
    )

    # ==========================
    # Result Dictionary
    # ==========================

    eda_result = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "column_names": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "total_missing_values": int(
            df.isnull().sum().sum()
        ),
        "duplicate_rows": int(
            df.duplicated().sum()
        ),
        "data_types": (
            df.dtypes.astype(str).to_dict()
        ),
        "numerical_columns": numerical_cols,
        "categorical_columns": categorical_cols
    }

    # ==========================
    # Dataset Context
    # ==========================

    eda_data = f"""
Rows: {df.shape[0]}

Columns: {df.shape[1]}

Column Names:
{list(df.columns)}

Missing Values:
{df.isnull().sum().to_dict()}

Total Missing Values:
{int(df.isnull().sum().sum())}

Duplicate Rows:
{int(df.duplicated().sum())}

Data Types:
{df.dtypes.astype(str).to_dict()}

Numerical Columns:
{numerical_cols}

Categorical Columns:
{categorical_cols}

Summary Statistics:
{summary_stats}

Sample Dataset:
{sample_data}
"""

    # ==========================
    # Prompt
    # ==========================

    prompt = ChatPromptTemplate.from_template(
        """
You are a Senior Business Intelligence Analyst.

Analyze the dataset information below.

DATASET INFORMATION:

{eda_data}

Generate a professional EDA report.

## Dataset Overview
- Dataset structure
- Business understanding
- Dataset size assessment

## Data Quality Assessment
- Missing values
- Duplicate records
- Data type validation
- Quality score out of 10

## Numerical Analysis
- Important numerical columns
- Trends
- Business significance

## Categorical Analysis
- Important categories
- Diversity of categories
- Business implications

## Risks & Anomalies
- Outliers
- Data risks
- Quality concerns

## Business Insights
- Key findings
- Opportunities
- Risks

## Executive Summary
Provide a concise executive summary.

Return markdown format only.
"""
    )

    # ==========================
    # Run LLM
    # ==========================

    chain = prompt | llm

    response = chain.invoke(
        {
            "eda_data": eda_data
        }
    )

    # ==========================
    # Store AI Summary
    # ==========================

    eda_result["ai_summary"] = str(
        response.content
    )

    return eda_result