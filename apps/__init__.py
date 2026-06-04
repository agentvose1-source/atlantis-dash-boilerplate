# -*- encoding: utf-8 -*-

from flask import Flask, request, redirect, url_for
from flask_login import current_user
from .config import Config
from dash_app import init_dashboard
from apps.extensions import login_manager

# Inject Flask magic
app = Flask(__name__)

# load Configuration
app.config.from_object( Config )

login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize the Dash app with the Flask server
app = init_dashboard(app)

#Global Security Hook
@app.before_request
def require_login():
    # 1. Define the routes that DO NOT require authentication
    # 'static' is crucial here so your login page loads its CSS and JavaScript!
    allowed_routes = [
        'login',
        'register',
        'static',
        'dash-layout',
        'dash-dependencies',
        'dash-update-component'
    ]


    # 2. If the requested endpoint is not in the allowed list AND the user isn't logged in...
    if not current_user.is_authenticated:
        if request.endpoint not in allowed_routes and '/dashboard/' not in request.path:
            # 3. Redirect them to the login page, appending their intended destination
            return redirect(url_for('login'))

# Import routing to render the pages
from apps import views
