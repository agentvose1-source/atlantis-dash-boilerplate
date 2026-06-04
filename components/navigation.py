import dash_html_components as html
import dash_bootstrap_components as dbc


def AtlantisTopNav(theme_color='dark'):
    """
    Returns the top navigation bar for the Atlantis Bootstrap theme.
    """
    top_nav = html.Div(
        className="main-header",
        #**{'data-background-color': theme_color},
        children=[
            html.Div(
                className="logo-header",
                children=[
                    html.A(
                        "Atlantis UI",
                        href="/",
                        className="brand",
                    )
                ],
            ),
            html.Div(
                className="navbar navbar-header navbar-expand-lg",
                children=[
                    dbc.Nav(
                        className="ms-auto",
                        children=[
                            dbc.NavItem(
                                dbc.NavLink("Settings", href="/settings")
                            ),
                            html.A(
                                "Logout",
                                href="/logout",
                                className="nav-link"
                            ),
                        ],
                    )
                ],
            ),
        ],
    )
    return top_nav