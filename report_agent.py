from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle

import os


def generate_report(
    eda_result,
    kpi_result,
    insights
):

    os.makedirs(
        "outputs",
        exist_ok=True
    )

    pdf_path = (
        "outputs/AI_BI_Report.pdf"
    )

    doc = SimpleDocTemplate(
        pdf_path
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Title"],
        textColor=colors.darkblue
    )

    heading_style = ParagraphStyle(
        "HeadingStyle",
        parent=styles["Heading2"],
        textColor=colors.darkblue
    )

    content = []

    # ==================================
    # Cover Page
    # ==================================

    content.append(
        Paragraph(
            "AI-Powered Business Intelligence Report",
            title_style
        )
    )

    content.append(
        Spacer(1, 30)
    )

    content.append(
        Paragraph(
            "Generated using LangChain, LangGraph, Gemini AI and Streamlit",
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 100)
    )

    content.append(
        Paragraph(
            "Executive Analytics Report",
            styles["Heading1"]
        )
    )

    content.append(
        PageBreak()
    )

    # ==================================
    # Dataset Summary
    # ==================================

    content.append(
        Paragraph(
            "1. Dataset Overview",
            heading_style
        )
    )

    content.append(
        Paragraph(
            f"Total Rows: {eda_result.get('rows', 0)}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Total Columns: {eda_result.get('columns', 0)}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Missing Values: {eda_result.get('total_missing_values', 0)}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Duplicate Rows: {eda_result.get('duplicate_rows', 0)}",
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # ==================================
    # AI EDA Summary
    # ==================================

    content.append(
        Paragraph(
            "2. AI Exploratory Data Analysis",
            heading_style
        )
    )

    content.append(
        Paragraph(
            str(
                eda_result.get(
                    "ai_summary",
                    "No EDA Summary Available"
                )
            ),
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # ==================================
    # KPI Analysis
    # ==================================

    content.append(
        Paragraph(
            "3. KPI Analysis",
            heading_style
        )
    )

    content.append(
        Paragraph(
            str(kpi_result),
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # ==================================
    # Business Insights
    # ==================================

    content.append(
        Paragraph(
            "4. Business Insights",
            heading_style
        )
    )

    content.append(
        Paragraph(
            str(insights),
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 15)
    )

    # ==================================
    # Recommendations
    # ==================================

    content.append(
        Paragraph(
            "5. Recommendations",
            heading_style
        )
    )

    content.append(
        Paragraph(
            """
            • Improve data quality by handling missing values.<br/>
            • Monitor KPI performance regularly.<br/>
            • Track trends using dashboard visualizations.<br/>
            • Use AI-generated insights for business decisions.<br/>
            • Continuously evaluate anomalies and outliers.
            """,
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    # ==================================
    # Conclusion
    # ==================================

    content.append(
        Paragraph(
            "6. Executive Conclusion",
            heading_style
        )
    )

    content.append(
        Paragraph(
            """
            This report was automatically generated using an
            AI-Powered Business Intelligence System. The analysis
            combines Data Understanding, EDA, KPI Detection,
            Business Insights, Dashboard Analytics, and AI-based
            recommendations to support strategic decision-making.
            """,
            styles["BodyText"]
        )
    )

    doc.build(content)

    return pdf_path