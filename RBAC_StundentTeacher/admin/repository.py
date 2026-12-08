from config import Config
from database.db import db


collection_admin = db[Config.admin_collection]

db.collection_admin.create_index({"adminId": -1})


def adminCreate(data):
    
    try:
        
        collection_admin.insert_one(data)
        
        return {"message": "Admin created!"}, 200
        
    except Exception as e:
        
        return {"message": "Error Inserting data."}, 400
    
  
  
def updateadmin(code, updated_data):
    
    try:
        
        collection_admin.update_one({"adminId": code}, {"$set": updated_data})
        
        return {"message": "Admin Updated!"}, 200
        
    except Exception as e:
        
        return {"message": "Error Updating data."}, 400



def findAll():
    
    try:
        
        admin_result = list(collection_admin.find({}, {"_id": 0}, sort = [("adminId", -1)]))
        
        return {"message": "Admin Details found Successfully",  "payload": admin_result},  200
        
    except Exception as e:
        
        return {"message": "Error finding data."}, 400


def findAdmin(code):
    
    try:
            
        result = collection_admin.find_one(code)
        
        return {"message": "Admin Details found Successfully",  "payload": result},  200
        
    except Exception as e:
        
        return {"message": "Error finding data."}, 400
    
