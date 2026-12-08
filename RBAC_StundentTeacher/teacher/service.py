from teacher.repository.teacher import findTeacher, updateTeacher
from utills.password_helper import checkPassword
from utills.jwthelper import createAccessToken, createRefreshToken
from student.repository.student import updateStudent, findStudent, findStudentByClass
from datetime import datetime
from middleware.token_middleware import g



def teacher_login(data):
    
    try:
        
        email = data.get("email")
        password = data.get("password")
        
        if not email or not password:
            return {"message": "Email or Password Required"}, 400
        
        result, status =  findTeacher({"email":email})
        
        if status == 400:
            
            return result, status
        
        result = result["payload"]
        
        print("result -> ", result)
        
        checkPassword(password, result["password"])
        
        payload = {
            "email": email,
            "role": result["role"],
            "teacherId": result["teacherId"]
        }

        refreshToken_payload = {
            "email": email,
            "role": result["role"],
            "type": "refresh_token",
            "teacherId": result["teacherId"]
        }
        
        access_token = createAccessToken(payload)
        
        refresh_token = createRefreshToken(refreshToken_payload)
        
        result, status = updateTeacher(result["teacherId"], 
                                       {
                                        "lastLoginAt": datetime.utcnow(),
                                        "access_token": access_token,
                                        "refresh_token" : refresh_token,
                                        "isLoggedIn" : True
                                        })
        
        if status == 400:
            return result, status
                
        return {"message": "Teacher Logged in successfully!!", "access_token": access_token, "refresh_token": refresh_token} ,200
        
        
    except Exception as e:
        
        return {"message": f"Error logging in teacher - {e}"}, 500
    
    
   
def find_teacher(data):
    
    teacherId = data.get("teacherId")
    
    if not teacherId:
        
        return {"message": "Teacher Id required."}, 400
    
    result, status = findTeacher({"teacherId":teacherId})
    
    result["payload"].pop("password")
    
    if status == 400:
        
        return result, status
    
    
    print("result -> ", result)
    
    return result, status



def update_student(data):
    
    teacherId = g.user.get("teacherId")
        
    if not teacherId:
            
        return {"message": "Teacher Id required."}, 400
    
    resultTechear, statusTeacher = findTeacher({"teacherId":teacherId})
         
    if statusTeacher == 400:
            
        return resultTechear, statusTeacher
    
    resultTechear = resultTechear["payload"]    
    
    studentemail = data.get("email")
    
    resultStudent , statusStudent = findStudent({"email": studentemail})

    resultStudent = resultStudent["payload"]
    
    if statusStudent == 400:
                
        return resultStudent, statusStudent
    
    
    if resultTechear["classs"] != resultStudent["classs"] :
        
        return {"message": "Class donot watch!!\nYou can not modify student data."}, 400
    
    update_data = { key:value for key, value in data.items() }
    
    update_data["updatedAt"] = datetime.utcnow()
    
    print("update_data --> ", update_data)
    
    result, status = updateStudent(resultStudent["studentId"], update_data)
    
    if status == 400:
        
        return result, status
    
    
    return result, status
    
    

def find_student(data):
    
    teacherId = g.user.get("teacherId")
        
    if not teacherId:
            
        return {"message": "Teacher Id required."}, 400
    
    resultTechear, statusTeacher = findTeacher({"teacherId":teacherId})
         
    if statusTeacher == 400:
            
        return resultTechear, statusTeacher
    
    studentemail = data.get("email")
    
    resultStudent , statusStudent = findStudent({"email": studentemail})
    
    if statusStudent == 400:
                
        return resultStudent, statusStudent
    
    keys_to_remove = ["studentId", "password", "createdAt", "updatedAt"]
    
    for key in keys_to_remove:
        resultStudent["payload"].pop(key, None)
        
    print("resultStudent --> ", resultStudent["payload"])
    
    return resultStudent, statusStudent
  
    
    

def find_Student_by_class(data):
    
    classs = data.get("classs")
    
    result, status = findStudentByClass(classs)
    
    print("result2 --> ", result)
    
    if status == 400:
        
        return result, status
    
    return result, status

    
    
    
def teacher_logout(data):
    
    try:

        teacherId = data.get("teacherId")
    
        if not teacherId:
            
            return {"message": "Enter details properly."}, 400
        
        
        result, status = updateTeacher(result["teacherId"], 
                            {
                                "lastLogoutAt": datetime.utcnow(),
                                "access_token": "",
                                "refresh_token" : "",
                                "isLoggedIn" : False
                            })
        
        if status == 400:
            
            return result, status
        

        return {"message": "Loggout SuccessFull !!"}, 200

        
    except Exception as e:
        
        return {"message": f"Error logging out student - {e}"}, 500
    
    

    
