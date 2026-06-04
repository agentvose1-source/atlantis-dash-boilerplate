import dash_html_components as html
import dash_bootstrap_components as dbc


def AtlantisSidebar(theme_color='dark'):
    """
    Returns the sidebar component for the Atlantis Bootstrap theme.
    """
    sidebar = html.Div(
        className="sidebar sidebar-style-2",
        #**{'data-background-color': theme_color},
        children=[
            html.Div(
                className="sidebar-wrapper scrollbar scrollbar-inner",
                children=[
                    html.Div(
                        className="sidebar-content",
                        children=[
                            dbc.Nav(
                                vertical=True,
                                className="nav nav-primary",
                                children=[
                                    dbc.NavLink(
                                        "Dashboard",
                                        href="/",
                                        className="nav-link",
                                    ),
                                    dbc.NavLink(
                                        "Options Chain",
                                        href="/options-chain",
                                        className="nav-link",
                                    ),
                                    dbc.NavLink(
                                        "Portfolio",
                                        href="/portfolio",
                                        className="nav-link",
                                    ),
                                ],
                            )
                        ],
                    )
                ],
            )
        ],
    )
    return sidebar