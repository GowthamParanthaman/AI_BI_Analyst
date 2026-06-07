import plotly.express as px


def create_bar_chart(df, x_col, y_col):

    fig = px.bar(
        df,
        x=x_col,
        y=y_col
    )

    return fig


def create_line_chart(df, x_col, y_col):

    fig = px.line(
        df,
        x=x_col,
        y=y_col
    )

    return fig


def create_pie_chart(df, names_col, values_col):

    fig = px.pie(
        df,
        names=names_col,
        values=values_col
    )

    return fig


def create_histogram(df, column):

    fig = px.histogram(
        df,
        x=column
    )

    return fig


def create_scatter_chart(df, x_col, y_col):

    fig = px.scatter(
        df,
        x=x_col,
        y=y_col
    )

    return fig


def create_box_plot(df, column):

    fig = px.box(
        df,
        y=column
    )

    return fig


def create_correlation_heatmap(df):

    numerical_df = df.select_dtypes(
        include=["int64", "float64"]
    )

    if numerical_df.shape[1] < 2:
        return None

    fig = px.imshow(
        numerical_df.corr()
    )

    return fig