# -*- encoding: utf-8 -*-

import os
from dotenv import load_dotenv

load_dotenv()

class Config(object):

    basedir = os.path.abspath(os.path.dirname(__file__))

    DEBUG = (os.getenv('DEBUG', 'False') == 'True')

    # Assets Management
    ASSETS_ROOT = os.getenv('ASSETS_ROOT', '/static/assets')

    # App Config - the minimal footprint
    SECRET_KEY = os.getenv('SECRET_KEY')

    # MongoDB Configuration
    MONGO_URI = os.getenv('MONGO_URI')
    #DASH_THEME = 'Atlantis'
    DASH_THEME_COLOR = 'dark'
