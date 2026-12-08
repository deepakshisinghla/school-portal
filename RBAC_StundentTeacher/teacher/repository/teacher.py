from config import Config
from database.db import db


collection_teacher = db[Config.teacher_collection]

db.collection_teacher.create_index({"teacherId": -1})


def createTeacher(data):
    
    try:
        
        collection_teacher.insert_one(data)
        
        return {"message": "Teacher Created Successfully!!"}, 200
        
    except Exception as e:
        
        return {"message": f"Failed to create Teacher - {e}"}, 400
    
    

def updateTeacher(code, data):
    
    try:
        
        collection_teacher.update_one({"teacherId": code}, {"$set": data})
        
        return {"message": "Teacher Updated Successfully!!"}, 200
        
    except Exception as e:
        
        return {"message": f"Error updating teacher - {e}"}, 400
    
    
    
def updateAll(code, data):
    
    try:
        
        collection_teacher.update_many({"teacherId": code}, {"$set": data})
        
        return {"message": "Teacher Updated Successfully!!"}, 200
        
    except Exception as e:
        
        return {"message": f"Error updating teacher - {e}"}, 400
        

    
def findTeacher(payload):
    
    try:
        
        result =  collection_teacher.find_one(payload, {"_id":0, "access_token":0, "refresh_token":0})
        
        if not result :
            
            return {"message": "Teacher not found"}, 404
        
        return {"message": "Teacher details found Successfully!!", "payload": result}, 200
        
    except Exception as e:
        
        return {"message": f"Error finding teacher - {e}"}, 400



def findAllTeacher():
    
    try:
            
        result = list(collection_teacher.find({}, {"_id" : 0}, sort=[("adminId", -1)]))
        
        return {"message": "Teacher details found Successfully",  "payload": result},  200
            
    except Exception as e:
            
        return {"message": f"Error finding teacher - {e}"}, 400
    


def deleteTeacher(code):
    
    try:
            
        collection_teacher.delete_one({"teacherId": code})
        
        return {"message": "Teacher details deleted Successfully"},  200
            
    except Exception as e:
            
        return {"message": f"Error deleting teacher - {e}"}, 400


def deleteAll():
    
    try:
        
        collection_teacher.delete_many({})
        
        return {"message": "Teacher deleted Successfully"},  200
        
    except Exception as e:
        
        return {"message": f"Error deleting Records- {e}"}, 400


