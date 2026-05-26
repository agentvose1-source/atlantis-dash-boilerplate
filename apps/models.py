from flask_login import UserMixin
from apps.extensions import login_manager
from bson import ObjectId
from apps.database import mongo_db

class User(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data['_id'])
        self.username = user_data.get('username')
        self.password = user_data.get('password')
        self.email = user_data.get('email')

@login_manager.user_loader
def load_user(user_id):
    user_data = mongo_db.users.find_one({'_id': ObjectId(user_id)})
    if user_data:
        return User(user_data)
    return None
