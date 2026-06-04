# -*- encoding: utf-8 -*-

import  os
import logging
from logging.handlers import RotatingFileHandler

# 1. Import the fully configured Flask+Dash app from your factory
from apps import app

# # ==========================================
# # 2. LOGGER INJECTIONS
# # ==========================================
# # You can keep your Atlantis template logging logic right here.
# # This ensures it wraps around both Flask and Dash.
# if not app.debug:
#     # Example: Set up a file handler for production logs
#     if not os.path.exists('logs'):
#         os.mkdir('logs')
#     file_handler = RotatingFileHandler('logs/dashboard.log', maxBytes=10240, backupCount=10)
#     file_handler.setFormatter(logging.Formatter(
#         '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
#     ))
#     file_handler.setLevel(logging.INFO)
#     app.logger.addHandler(file_handler)
#     app.logger.setLevel(logging.INFO)
#     app.logger.info('Atlantis Dash UI startup')

# ==========================================
# 3. THE IGNITION SWITCH
# ==========================================
if __name__ == "__main__":
    # Standard Flask run command.
    # Because Dash is injected into Flask, this single command runs both!
    app.run(host='0.0.0.0', port=5000, debug=True)