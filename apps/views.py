# -*- encoding: utf-8 -*-


# Flask modules
from flask import render_template, redirect, url_for, request, flash
from flask_login import login_required, login_user, logout_user, current_user
from jinja2 import TemplateNotFound
from werkzeug.security import generate_password_hash, check_password_hash


# App modules
from apps import app
from apps.database import mongo_db
from apps.models import User

# ==========================================
# 1. EXPLICIT, PROTECTED CORE ROUTES
# ==========================================
@app.route('/')
def index():
    return redirect('dashboard/')

@app.route('/login')
def login():
    if current_user.is_authenticated:
        return redirect('dashboard/'),
    return redirect('dashboard/login')

@app.route('/logout')
def logout():
    logout_user()
    return redirect('dashboard/login')

@app.route('/register')
def register():
    if current_user.is_authenticated:
        return redirect('/dashboard/')
    return redirect('/dashboard/register')
   


@app.route('/widgets')
@login_required
def widgets():
    return render_template('home/widgets.html')

# ==========================================
# 2. CATCH-ALL FALLBACK (For template exploration)
# ==========================================
@app.route('/<path>')
@login_required
def catch_all(path):
    try:
        # Keep the original segment logic for sidebar highlighting
        segment = get_segment(request)
       
        # Serve the file from app/templates/home/
        return render_template('home/' + path, segment=segment)
       
    except TemplateNotFound:
        return render_template('home/page-404.html'), 404

# Helper function from the original template
def get_segment(request):
    try:
        segment = request.path.split('/')[-1]
        if segment == '':
            segment = 'index'
        return segment    
    except:
        return None  

# ==========================================
# 3. EXPLICIT ERROR HANDLER
# ==========================================
@app.errorhandler(404)
def not_found_error(error):
    return render_template('home/page-404.html'), 404