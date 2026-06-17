import sys
from pymongo import MongoClient


class Database:

    def __init__(self):
        try:
            self.client = MongoClient("mongodb://localhost:27017/")
            self.db = self.client["banque"]
            self.client.server_info()
        except Exception as e:
            print(f"❌ Erreur de connexion à MongoDB : {e}")
            sys.exit(1)