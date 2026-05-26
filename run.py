# -*- encoding: utf-8 -*-


from flask_minify  import Minify
from apps.extensions import login_manager

from apps import app

DEBUG = app.config['DEBUG'] 

if not DEBUG:
    Minify(app=app, html=True, js=False, cssless=False)

app.logger.info('DEBUG            = ' + str( DEBUG )                 )
app.logger.info('Page Compression = ' + 'FALSE' if DEBUG else 'TRUE' )
app.logger.info('ASSETS_ROOT      = ' + app.config['ASSETS_ROOT']    )

login_manager.init_app(app)
login_manager.login_view = 'login'

if __name__ == "__main__":
    app.run()