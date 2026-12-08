from student.repository.student import findStudent, updateStudent
from utills.password_helper import checkPassword
from utills.jwthelper import createAccessToken, createRefreshToken
from datetime import datetime



def student_login(data):
    
    try:
        
        email = data.get("email")
        password = data.get("password")
        
        required_fields = [email, password]
        
        missing_fields = [field for field in required_fields if not field]
        
        if len(missing_fields) != 0:
            
            return {"message": f"Fields required - {missing_fields}"}, 400
    
        result, status = findStudent({"email":email})
        
        if status == 400:
            
            return result, status
        
        checkPassword(password, result["password"])
        
        payload = {
            "studId": result["studId"],
            "email": email,
            "role": result["role"]
        }
        
        payload_refreshToken = {
            "studId": result["studId"],
            "email": email,
            "role": result["role"],
            "type": "refreshToken"
        }
        
        
        access_token = createAccessToken(payload)
        
        refresh_token = createRefreshToken(payload_refreshToken)
        
        result, status = updateStudent(result["studId"], 
                            {
                                "lastLoginAt": datetime.utcnow(),
                                "access_token": access_token, 
                                "refresh_token": refresh_token,
                                "isLoggedIn": True
                            })
        
        if status == 400:
            
            return result, status
        
        return {"message": "Student Logined Successfully!!", "access_token": access_token, "refresh_token": refresh_token}, 200
            
    except Exception as e:
        
        return {"message": f"Error logging in student - {e}"}, 500
    
    

def view_student(data):
    
    try:
        
        studId = data.get("studId")
    
        if not studId:
            
            return {"message": "Enter details properly."}, 400
        
        result, status =  findStudent({"studId": studId})
        
        if status == 400:
            
            return result, status
        
        return result, status
    
    
    except Exception as e:
        
        return {"message": f"Error displaying student data - {e}"}, 500
    
    
    
def  student_logout(data):
    
    try:
        
        studId = data.get("studId")
            
        if not studId:
                    
            return {"message": "Enter details properly."}, 400
            
            
        result, status = findStudent({"studId":studId})
        
        if status == 400:
            
            return result, status
        
        result, status = updateStudent(result["studId"], {
                                "lastLogoutAt": datetime.utcnow(),
                                "access_token": "", 
                                "refresh_token": "",
                                "isLoggedIn": False
                                })
        
        if status == 400:
            
            return result, status

        
        return {"message": "Loggout SuccessFull !!"}, 200
        
        
    except Exception as e:
        
        return {"message": f"Error Logging out student - {e}"}, 500
    
   
    
