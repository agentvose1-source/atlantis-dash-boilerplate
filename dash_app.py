import dash
from dash import html, dcc, Input, Output, callback
import dash_bootstrap_components as dbc
from flask import request
from components.sidebar import AtlantisSidebar
from components.navigation import AtlantisTopNav

def init_dashboard(server):
    dash_app = dash.Dash(
        __name__,
        server=server,
        url_base_pathname='/dashboard/',
        use_pages=True
    )

    # 1. Define the dynamic layout function and theme color
    app_theme = server.config.get('DASH_THEME_COLOR', 'dark')

    
    def serve_layout():
        # Determine true path of user's browser
        current_path = request.path if request else ''

        #If Dash is fetching the layout via its background API,
        # we intercept it and check the Referer header instead.
        if current_path.endswith('/_dash-layout'):
            referer = request.headers.get('Referer', '')
            if '/dashboard/login'in referer:
                current_path = '/dashboard/login'
            elif '/dashboard/register' in referer:
                current_path = '/dashboard/register'


        # 2. Base components that should exist on EVERY page
        # storage_type='local' means the browser remembers this even after closing the tab!
        core_components = [
            dcc.Location(id='url', refresh=False),
            dcc.Store(id='theme-store', data=app_theme, storage_type='local'),
            html.Div(id='theme-dummy-output', style={'display': 'none'})
        ]

        # Consolidated Auth Page Layout Filter (Hides nav for both views)
        if current_path in ['/dashboard/login', '/dashboard/register']:
            return html.Div(
                className='wrapper',
                **{'data-background-color': app_theme},
                children=core_components + [
                    dash.page_container
                ]
            )
           
        # Otherwise, give them the full dashboard shell
        return html.Div(
            className='wrapper',
            **{'data-background-color': app_theme},
            children=core_components + [
               
                AtlantisSidebar(theme_color=app_theme),
               
                html.Div(
                    className='main-panel',
                    children=[
                        AtlantisTopNav(theme_color=app_theme),
                       
                        html.Div(
                            className='content',
                            children=[
                                html.Div(
                                    className='page-inner',
                                    children=[
                                        dash.page_container
                                    ]
                                )
                            ]
                        )
                    ]
                )
            ]
        )

    # 2. Assign the function itself (do not call it with parentheses!)
    # The layout assignment from Phase 4
    dash_app.layout = serve_layout

    # The Clientside Theme Injector (Body Only)
    dash_app.clientside_callback(
        """
        function(theme_value, pathname) {
            if (theme_value) {
                // Reach outside of React and paint the absolute parent tag
                document.body.setAttribute('data-background-color', theme_value);
            }
            return window.dash_clientside.no_update;
        }
        """,
        Output('theme-dummy-output', 'children'),
        Input('theme-store', 'data'),
        Input('url', 'pathname')
    )

    return dash_app.server

