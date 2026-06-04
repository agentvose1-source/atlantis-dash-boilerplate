import dash
from dash import html, dcc, Input, Output, State, callback
import dash_bootstrap_components as dbc
from werkzeug.security import generate_password_hash

# Access our database configurations
from apps.database import mongo_db

dash.register_page(__name__, path='/register')

def layout():
    return html.Div(
        className='container-fluid d-flex align-items-center justify-content-center',
        style={'minHeight': '100vh'},
        children=[
            html.Div(
                style={'width': '100%', 'maxWidth': '450px'},
                children=[
                    html.Div(
                        className='card card-round',
                        children=[
                            html.Div(
                                className='card-body',
                                children=[
                                    html.Div(
                                        className='text-center mb-4',
                                        children=[
                                            html.H3("Register", className='fw-bold'),
                                            html.P("Create your template account", className='text-muted')
                                        ]
                                    ),
                                    # Status & Error Messaging
                                    dbc.Alert(id='reg-message', is_open=False, duration=5000),
                                    
                                    # Nickname Input
                                    html.Div(
                                        className='form-group',
                                        children=[
                                            html.Label("Nickname"),
                                            dbc.Input(id='reg-nickname', type='text', placeholder='Enter NickName')
                                        ]
                                    ),
                                    # Username Input
                                    html.Div(
                                        className='form-group',
                                        children=[
                                            html.Label("Username"),
                                            dbc.Input(id='reg-username', type='text', placeholder='Enter Username')
                                        ]
                                    ),
                                    # Email Input
                                    html.Div(
                                        className='form-group',
                                        children=[
                                            html.Label("Email"),
                                            dbc.Input(id='reg-email', type='email', placeholder='Enter Email')
                                        ]
                                    ),
                                    # Password Input
                                    html.Div(
                                        className='form-group mb-4',
                                        children=[
                                            html.Label("Password"),
                                            dbc.Input(id='reg-password', type='password', placeholder='Enter Password')
                                        ]
                                    ),
                                    # Actions
                                    html.Div(
                                        className='form-action d-flex align-items-center justify-content-between',
                                        children=[
                                            dbc.Button(
                                                'Submit',
                                                id='reg-button',
                                                color='success',
                                                className='fw-bold px-4'
                                            ),
                                            html.Div([
                                                html.Span("Already have an account? ", className='text-muted small'),
                                                html.A("Login", href="/dashboard/login", className='small fw-bold')
                                            ])
                                        ]
                                    )
                                ]
                            )
                        ]
                    ),
                    # Redirect location tracker
                    dcc.Location(id='reg-redirect', refresh=True)
                ]
            )
        ]
    )

@callback(
    Output('reg-redirect', 'href'),
    Output('reg-message', 'children'),
    Output('reg-message', 'is_open'),
    Output('reg-message', 'color'),
    Input('reg-button', 'n_clicks'),
    State('reg-nickname', 'value'),
    State('reg-username', 'value'),
    State('reg-email', 'value'),
    State('reg-password', 'value'),
    prevent_initial_call=True
)
def handle_registration(n_clicks, nickname, username, email, password):
    # 1. Validation check for empty fields
    if not all([nickname, username, email, password]):
        return dash.no_update, "All fields are required.", True, "danger"

    # 2. Check if username already exists in MongoDB
    existing_user = mongo_db.users.find_one({'username': username})
    if existing_user:
        return dash.no_update, "Username already exists. Please choose another.", True, "danger"

    # 3. Hash password and insert user document
    hashed_password = generate_password_hash(password)
    mongo_db.users.insert_one({
        'nickname': nickname,
        'username': username,
        'password': hashed_password,
        'email': email
    })

    # 4. Registration success -> Forward them right to the login screen
    return '/dashboard/login', "Registration successful! Redirecting to login...", True, "success"