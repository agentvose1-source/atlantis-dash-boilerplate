import dash
from dash import html, dcc, Input, Output, State, callback
import dash_bootstrap_components as dbc
from flask_login import login_user
from werkzeug.security import check_password_hash

# Access our Flask-based user models and database
from apps.models import User
from apps.database import mongo_db

dash.register_page(__name__, path='/login')

def layout():
    return html.Div(
        className='container-fluid d-flex align-items-center justify-content-center',
        style={'minHeight': '100vh'},
        children=[
            html.Div(
                style={'width': '100%', 'maxWidth': '400px'},
                children=[
                    # The Atlantis Login Card
                    html.Div(
                        className='card card-round',
                        children=[
                            html.Div(
                                className='card-body',
                                children=[
                                    html.Div(
                                        className='text-center mb-4',
                                        children=[
                                            html.H3("Login", className='fw-bold', style={'color': '#fff'}),
                                            html.P("Sign in to your account")
                                        ]
                                    ),
                                    # Error Message Alert (Hidden by default)
                                    dbc.Alert(
                                        id='login-error',
                                        color='danger',
                                        is_open=False,
                                        duration=4000
                                    ),
                                    # Username Input
                                    html.Div(
                                        className='form-group',
                                        children=[
                                            html.Label("Username"),
                                            dbc.Input(id='login-username', type='text', placeholder='Enter Username')
                                        ]
                                    ),
                                    # Password Input
                                    html.Div(
                                        className='form-group mb-4',
                                        children=[
                                            html.Label("Password"),
                                            dbc.Input(id='login-password', type='password', placeholder='Enter Password')
                                        ]
                                    ),
                                    # Action Button
                                    html.Div(
                                        className='form-action',
                                        children=[
                                            dbc.Button(
                                                'Sign In',
                                                id='login-button',
                                                color='primary',
                                                className='btn-block fw-bold'
                                            ),
                                            html.Div([
                                                html.Span("Need an account? ", className='text-muted small'),
                                                html.A("Sign Up", href="/dashboard/register", className='small fw-bold')
                                            ])
                                        ]
                                    )
                                ]
                            )
                        ]
                    ),
                    # Redirect location tracker
                    dcc.Location(id='login-redirect', refresh=True)
                ]
            )
        ]
    )

@callback(
    Output('login-redirect', 'href'),
    Output('login-error', 'children'),
    Output('login-error', 'is_open'),
    Input('login-button', 'n_clicks'),
    State('login-username', 'value'),
    State('login-password', 'value'),
    prevent_initial_call=True
)
def handle_login(n_clicks, username, password):
    if not username or not password:
        return dash.no_update, "Please enter both credentials.", True

    # 1. Lookup user in MongoDB
    user_data = mongo_db.users.find_one({'username': username})

    # 2. Verify
    if user_data and check_password_hash(user_data['password'], password):
        user = User(user_data)
        login_user(user) # <--- THIS LOGS THE USER INTO FLASK GLOBALLY
        return '/dashboard/', "", False
   
    return dash.no_update, "Invalid username or password.", True