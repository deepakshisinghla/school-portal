from config import Config
from database.db import db


collection_student = db[Config.student_collection]

db.collection_student.create_index({"studentId": -1})


def createStudent(data):
    
    try:
        
        collection_student.insert_one(data)
        
        return {"message": "Student Created Successfully!!"}, 200
        
    except Exception as e:
        
        return {"message": f"Failed to create Student - {e}"}, 400
    
    

def updateStudent(code, data):
    
    try:
        
        collection_student.update_one({"studentId": code}, {"$set": data})
        
        return {"message": "Student Updated Successfully!!"}, 200
        
    except Exception as e:
        
        return {"message": f"Error updating Student - {e}"}, 400
    
    
    
def updateAll(code, data):
    
    try:
        
        collection_student.update_many({"studentId": code}, {"$set": data})
        
        return {"message": "Student Updated Successfully!!"}, 200
        
    except Exception as e:
        
        return {"message": f"Error updating Student - {e}"}, 400
        

    
def findStudent(code):
    
    try:
        
        result =  collection_student.find_one(code, {"_id":0})
        
        return {"message": "Student details found Successfully!!", "payload": result}, 200
        
    except Exception as e:
        
        return {"message": f"Error finding Student - {e}"}, 400


def findAllStudent():
    
    try:
            
        result = list(collection_student.find({}, {"_id": 0}, sort=[("studentId", -1)]))
        
        return {"message": "Student details found Successfully",  "payload": result},  200
            
    except Exception as e:
            
        return {"message": f"Error finding Student - {e}"}, 400
    


def deleteStudent(code):
    
    try:
            
        collection_student.delete_one({"studentId": code})
        
        return {"message": "Student details deleted Successfully"},  200
            
    except Exception as e:
            
        return {"message": f"Error deleting Student - {e}"}, 400


def deleteAll():
    
    try:
        
        collection_student.delete_many({})
        
        return {"message": "Student deleted Successfully"},  200
        
    except Exception as e:
        
        return {"message": f"Error deleting Records- {e}"}, 400



def findStudentByClass(classs):
    
    try:
        
        result = list(collection_student.find(classs))
        
        return result 
    
    except Exception as e :
        
        return {"message": f"Error finding Student - {e}"}, 400 
    



