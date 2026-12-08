import jwt, datetime
from datetime import timedelta
from admin.repository import findAdmin
from teacher.repository.teacher import findTeacher
from config import Config

SECRET_KEY = Config.secret_key



def createAccessToken(payload):
    
    payload["exp"] = datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
    
    access_token = jwt.encode(
        payload, 
        SECRET_KEY,
        algorithm="HS256"
    )
    
    return access_token



def verifyAccessToken(token):
    
    result = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=['HS256']
    )
    
    return result



def createRefreshToken(payload):
    
    payload["exp"] = datetime.datetime.utcnow() + datetime.timedelta(days=5)
    
    refresh_token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm="HS256"
    )

    return refresh_token
    
    

def verifyRefreshToken(token):

    result = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=['HS256']
    )
    
    return result



def refresh_token(auth_headers):
   
    refresh_token = auth_headers.split(" ")[1]
    
    if not refresh_token:
        
        return {"message": "Invalid refresh Token"}, 404
    
    token = verifyRefreshToken(refresh_token)
    
    
    if token.type != 'refresh':
        
        return {"message": "No refresh token"}, 404
    
    
    
    if token.role == "admin":
        
        result, status = findAdmin(token.adminId)
        
        if status == 400:
            
            return result, status
        
        
        if result["refreshToken"] != refresh_token:
            
            return {"message": "Invalid refresh token."}, 401
        
        
        payload = {
            "role": "admin",
            "email": result["email"]
        }
        
        access_token = createAccessToken(payload)

        return {"message": "refresh token created successfully !!", "payload": access_token}, 200
    
    
    
    if token.role == "teacher": 
        
        result, status = findTeacher(token.teacherId)
        
        if status == 400:
            
            return result, status
        
        
        if result["refreshToken"] != refresh_token:
                    
            return {"message": "Invalid refresh token."}, 401
                
                
        payload = {
            "email": result["email"],
            "role": result["role"],
            "teacherId": result["teacherId"]
        }
        
        access_token = createAccessToken(payload)

        return {"message": "refresh token created successfully !!", "payload": access_token}, 200
    
     
    if token.role == "student": 
            
        result, status = findTeacher(token.studentId)
        
        if status == 400:
            
            return result, status
        
        
        if result["refreshToken"] != refresh_token:
                    
            return {"message": "Invalid refresh token."}, 401
                
                
        payload = {
            "email": result["email"],
            "role": result["role"],
            "studentId": result["studentId"]
        }
        
        access_token = createAccessToken(payload)

        return {"message": "refresh token created successfully !!", "payload": access_token}, 200       

    
    

