from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.2
)


def understand_dataset(
    df: pd.DataFrame
):
    summary = (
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

    DATA TYPES

    {df.dtypes.astype(str).to_dict()}

    MISSING VALUES

    {df.isnull().sum().to_dict()}

    DUPLICATE ROWS

    {df.duplicated().sum()}

    DATA SUMMARY

    {df.describe(include="all").fillna("").to_string()}
    
    SAMPLE DATA

    {df.head(10).to_string()}
    """

    prompt = f"""
You are a Senior Business Intelligence Consultant.

Analyze the dataset and generate a professional business understanding report.

Provide the following sections:

# Dataset Purpose

Explain what this dataset is likely used for.

# Business Domain

Identify the business domain.

Examples:
- Sales
- Finance
- HR
- Marketing
- Healthcare
- Education
- Manufacturing

# Key Metrics

Identify the most important metrics.

# Key Dimensions

Identify important dimensions.

Examples:
- Region
- Product
- Customer
- Date
- Department

# Data Quality Assessment

Analyze:

- Missing values
- Duplicates
- Potential quality issues

# Business Opportunities

Identify opportunities for improvement.

# Business Risks

Identify potential risks.

# Recommended Analysis

Recommend:

- KPI Analysis
- Trend Analysis
- Customer Analysis
- Profitability Analysis
- Forecasting
- Segmentation

# Potential Target Variable

Identify the most likely target variable
for prediction or business decision making.

Examples:

- Revenue
- Profit
- Salary
- Customer Churn
- Placement Status
- Sales

Dataset Information:

{dataset_info}

Return a professional report in markdown format.
"""

    try:

        response = llm.invoke(
            prompt
        )

        return response.content

    except Exception as e:

        return (
            f"Data Understanding Agent Error: {e}"
        )

    response = llm.invoke(prompt)

    if isinstance(response.content, list):

        text = ""

        for item in response.content:

            if isinstance(item, dict):

                text += item.get(
                    "text",
                    ""
                )

    else:

        text = str(
            response.content
        )

    return text