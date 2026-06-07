from typing import TypedDict, Any, Optional


class BIState(TypedDict):
    df: Any
    route: Any
    
    data_understanding: Optional[Any]

    cleaning_report: Optional[Any]

    eda_result: Optional[Any]

    kpi_result: Optional[Any]

    insights: Optional[Any]

    visualization_result: Optional[Any]

    dashboard_config: Optional[Any]

    report_result: Optional[Any]