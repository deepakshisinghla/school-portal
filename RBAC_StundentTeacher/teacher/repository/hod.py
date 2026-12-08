from config import Config
from database.db import db


collection_hod = db[Config.hod_collection]

db.collection_hod.create_index({"uniqueCode": -1})


def createHod(data):
    
    try:
        
        collection_hod.insert_one(data)
        
        return {"message": "HOD Created Successfully!!"}, 200
        
    except Exception as e:
        
        return {"message": f"Failed to create HOD - {e}"}, 400
    
    

def updateHOD(code, data):
    
    try:
        
        collection_hod.update_one({"uniqueCode": code}, {"$set": data})
        
        return {"message": "HOD Updated Successfully!!"}, 200
        
    except Exception as e:
        
        return {"message": f"Error updating HOD - {e}"}, 400
    
    
    
def updateAll(code, data):
    
    try:
        
        collection_hod.update_many({"uniqueCode": code}, {"$set": data})
        
        return {"message": "HOD Updated Successfully!!"}, 200
        
    except Exception as e:
        
        return {"message": f"Error updating HOD - {e}"}, 400
        

    
def findHOD(code):
    
    try:
        
        result =  collection_hod.find_one({"uniqueCode": code})
        
        return {"message": "HOD details found Successfully!!", "payload": result}, 200
        
    except Exception as e:
        
        return {"message": f"Error finding HOD - {e}"}, 400


def findAllHOD():
    
    try:
            
        result = list(collection_hod.find({}, {"_id": 0}, sort = [("hodId", -1)]))
        
        return {"message": "HOD details found Successfully",  "payload": result},  200
            
    except Exception as e:
            
        return {"message": f"Error finding HOD - {e}"}, 400
    


def deleteHOD(code):
    
    try:
            
        collection_hod.delete_one({"uniqueCode": code})
        
        return {"message": "HOD details deleted Successfully"},  200
            
    except Exception as e:
            
        return {"message": f"Error deleting HOD - {e}"}, 400


def deleteAll():
    
    try:
        
        collection_hod.delete_many({})
        
        return {"message": "HOD deleted Successfully"},  200
        
    except Exception as e:
        
        return {"message": f"Error deleting Records- {e}"}, 400


