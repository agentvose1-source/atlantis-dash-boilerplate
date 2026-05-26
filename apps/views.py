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
@app.route('/dashboard')
#@login_required
def index():
    # Explicitly sets the active sidebar segment
    return render_template('home/index.html', segment='index')
@app.route('/register', methods=['GET', 'POST'])

def register():
    # If already logged in, bounce them to the dashboard
    if current_user.is_authenticated:
        return render_template('home/index.html', segment='index')
       
    if request.method == 'POST':
        nickname = request.form.get('nickname')
        username = request.form.get('username')
        password = request.form.get('password')
        email = request.form.get('email')
        
        #print(nickname, username, password, email)  # Debugging line
       
        # 1. Check if user already exists in MongoDB
        existing_user = mongo_db.users.find_one({'username': username})
        if existing_user:
            flash('Username already exists. Please choose another.')
            #return redirect(url_for('register'))
            return render_template('home/login.html')
           
        # 2. Hash the password and save to MongoDB
        hashed_password = generate_password_hash(password)
        mongo_db.users.insert_one({
            'nickname': nickname,
            'username': username,
            'password': hashed_password,
            'email': email
        })
        flash('Registration successful! Please log in.')
       
        # 3. Send them to login
        #return redirect(url_for('index'))
        return render_template('home/login.html')
       
    # GET request: Render the Atlantis registration template
    return render_template('home/register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return render_template('home/index.html', segment='index')
       
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
       
        # 1. Look up the user in MongoDB
        user_data = mongo_db.users.find_one({'username': username})
       
        # 2. If user exists and password matches the hash
        if user_data and check_password_hash(user_data['password'], password):
            user = User(user_data)
            login_user(user)
            #return render_template('home/index.html', segment='index')
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('index'))
        else:
            flash('Invalid username or password')
            print("whoops")
           
    # GET request: Render the Atlantis login template
    return render_template('layouts/base-fullscreen.html')
   
@app.route('/logout')
def logout():
    logout_user()
    return render_template('home/page-blank.html', segment='index')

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