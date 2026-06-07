from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.2
)


def analyze_cleaning_requirements(df):

    cleaning_info = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "column_names": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "total_missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "data_types": df.dtypes.astype(str).to_dict()
    }

    prompt = ChatPromptTemplate.from_template(
        """
        You are a Senior Data Quality Consultant,
        Data Cleaning Expert, and Analytics Engineer.

        Your responsibility is to evaluate the quality
        of the dataset before it is used for business
        intelligence, analytics, machine learning,
        or reporting.

        ==================================================
        DATASET INFORMATION
        ==================================================

        {data}

        ==================================================
        SECTION 1: DATA QUALITY ASSESSMENT
        ==================================================

        Analyze:

        - Overall dataset quality
        - Data completeness
        - Data consistency
        - Data reliability
        - Data usability

        Provide a quality score out of 10.

        ==================================================
        SECTION 2: MISSING VALUE ANALYSIS
        ==================================================

        Analyze:

        - Missing value distribution
        - Severity level
        - Columns affected
        - Business impact

        Recommend:

        - Remove rows
        - Remove columns
        - Mean imputation
        - Median imputation
        - Mode imputation
        - Advanced imputation

        Explain why.

        ==================================================
        SECTION 3: DUPLICATE DATA ANALYSIS
        ==================================================

        Analyze:

        - Duplicate record count
        - Impact on reporting
        - Impact on KPIs
        - Impact on machine learning

        Recommend corrective actions.

        ==================================================
        SECTION 4: DATA TYPE VALIDATION
        ==================================================

        Review:

        - Numerical columns
        - Categorical columns
        - Date columns
        - Text columns

        Identify:

        - Incorrect data types
        - Potential conversion issues
        - Data format inconsistencies

        ==================================================
        SECTION 5: DATA QUALITY RISKS
        ==================================================

        Identify:

        - High-risk issues
        - Medium-risk issues
        - Low-risk issues

        Explain how these issues
        can affect business decisions.

        ==================================================
        SECTION 6: CLEANING RECOMMENDATIONS
        ==================================================

        Provide a step-by-step cleaning plan.

        Example:

        Step 1:
        Handle missing values

        Step 2:
        Remove duplicates

        Step 3:
        Correct data types

        Step 4:
        Detect outliers

        Step 5:
        Standardize formatting

        ==================================================
        SECTION 7: BUSINESS IMPACT
        ==================================================

        Explain:

        - Impact on dashboards
        - Impact on reporting
        - Impact on KPI tracking
        - Impact on forecasting
        - Impact on executive decisions

        ==================================================
        OUTPUT FORMAT
        ==================================================

        Return a professional markdown report.

        Use:

        # Headings
        ## Subheadings
        - Bullet Points

        Focus on business impact,
        data quality, and actionable recommendations.
        """
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "data": str(cleaning_info)
        }
    )

    text = str(
        response.content
    )

    return text
    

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