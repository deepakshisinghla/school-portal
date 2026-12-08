from config import Config
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

try:
     
    client = MongoClient(Config.mongo_url)

    client.admin.command("ping")
    
    db = client[Config.database_name]
    
except ConnectionFailure as e:
    print(f"Mongo Connection failed - {e}")
    raise
    


