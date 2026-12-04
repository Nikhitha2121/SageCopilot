
import plotly.express as px


def create_visualization(result):
    if result.empty:
        return None, "No data available"

    numeric_columns = result.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = result.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    if not numeric_columns:
        return None, "No numerical data available for visualization"

    
    if "date_time" in result.columns and numeric_columns:
        result = result.copy()
        result["date_time"] = __import__("pandas").to_datetime(
            result["date_time"], errors="coerce"
        )
        result = result.dropna(subset=["date_time"])

        if not result.empty:
            fig = px.line(
                result,
                x="date_time",
                y=numeric_columns[0],
                title=f"{numeric_columns[0]} over time"
            )
            return fig, "Line Chart"


    if categorical_columns:
        x_column = categorical_columns[0]
        y_column = numeric_columns[0]

        fig = px.bar(
            result,
            x=x_column,
            y=y_column,
            title=f"{y_column} by {x_column}",
            text_auto=True
        )

        return fig, "Bar Chart"

    if len(numeric_columns) >= 2:
        fig = px.scatter(
            result,
            x=numeric_columns[0],
            y=numeric_columns[1],
            title="Relationship between numerical values"
        )

        return fig, "Scatter Plot"

    if len(result) > 1:
        fig = px.bar(
            result,
            x=result.index,
            y=numeric_columns[0],
            title=f"Analysis of {numeric_columns[0]}"
        )

        return fig, "Bar Chart"

    return None, "Only one aggregated value available; chart not required"
