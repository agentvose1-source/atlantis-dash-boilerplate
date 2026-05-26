from pymongo import MongoClient
from apps.config import Config


client = MongoClient(Config.MONGO_URI)
mongo_db = client['atlantis_db']