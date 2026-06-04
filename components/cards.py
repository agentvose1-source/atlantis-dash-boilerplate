from dash import html


def AtlantisCard(title, children):
    """
    Creates a reusable Atlantis-themed card component with a header and body.
    
    Args:
        title: The title to display in the card header.
        children: The content to display in the card body.
    
    Returns:
        html.Div: A styled card component.
    """
    return html.Div(
        className="card card-round",
        children=[
            html.Div(
                className="card-header",
                children=[
                    html.Div(
                        className="card-title",
                        children=title,
                    )
                ],
            ),
            html.Div(
                className="card-body",
                children=children,
            ),
        ],
    )


def AtlantisStatCard(title, id_name):
    """
    Creates a reusable Atlantis-themed stats card for real-time numerical data.
    
    Args:
        title: The category/title label for the stat.
        id_name: The Dash component ID for the dynamic value element.
    
    Returns:
        html.Div: A styled stats card component.
    """
    return html.Div(
        className="card card-stats card-round",
        children=[
            html.Div(
                className="card-body",
                children=[
                    html.Div(
                        className="numbers",
                        children=[
                            html.P(
                                children=title,
                                className="card-category",
                            ),
                            html.H4(
                                children="Loading...",
                                id=id_name,
                                className="card-title",
                            ),
                        ],
                    )
                ],
            )
        ],
    )