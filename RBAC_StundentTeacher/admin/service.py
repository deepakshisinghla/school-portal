from flask import request
from datetime import datetime
from admin.model.admin_model import Admin
from teacher.model.teacher_model import Teacher
from admin.repository import adminCreate, updateadmin
from utills.uniqueCode import create_uniqueId
from utills.jwthelper import createAccessToken, createRefreshToken
from admin.repository import findAdmin
from teacher.repository.teacher import createTeacher, findTeacher
from student.model.student_model import Student
from student.repository.student import createStudent
from utills.password_helper import hashPassword

def login_principle(data):
    
    email = data.get("email")
    password = data.get("password")
    
    if not email or not password:
        return {"message":"Email or Password Required."}, 400
    
    payload = {
        "role": "principle",
        "email" : email
    }
    
    access_token = createAccessToken(payload)
    
    return {"message": "Principle Looked In successfully!!", "access_token":access_token}, 200


def create_admin(data):
    
    try:
        
        data = request.get_json()
            
        email = data.get("email")
        password = data.get("password")
        schoolName = data.get("schoolName")
        role = data.get("role")
    
        uniqueCode  = create_uniqueId(role)
    
        admin = Admin(email, password,schoolName, uniqueCode, role)
        
        
        result, status =  adminCreate(admin.to_dict())
        
        if status == 200:
            
            return result, status
        
        elif status == 400:
            
            return result, status
        
        
    except Exception as e:
        
        return {"meassage": f"Error creating Admin - {e}"}, 500


def admin_login(data):
    
    data = request.get_json()
    
    email = data.get("email")
    password = data.get("password")
    
    if not email or not password:
        
        return {"message": "Email or Password Required"}, 400

    
    admin_response, status = findAdmin({"email": email})
    
    admin_data = admin_response["payload"]
    
    if not admin_data:
        
        return {"message": "Admin not found"}, 500
    
    payload = {
        "role": "admin",
        "email": email,
        "adminId": admin_data["adminId"]
    }
    
    payload_refreshToken = {

        "role": "admin",
        "email": email,
        "type": "refresh"
    }

    access_token = createAccessToken(payload)
    
    refresh_token = createRefreshToken(payload_refreshToken)
    
    result, status = updateadmin(admin_data["adminId"], {
        
                        "access_token": access_token,
                        "refresh_token": refresh_token,
                        "lastLoginAt": datetime.utcnow(),
                        "isLoggedIn" : True

                    })
    
    if status == 400:
        
        return result, status
    
    
    return {"message": "Admin Logged In sucessfully", "access_token": access_token, "refresh_token": refresh_token}, 200
    
    


def create_teacher(data):
    
    # try:
        
        email = data.get('email') 
        password = data.get("password")
        classs = data.get("classs")
        name = data.get("name")
        role = "teacher"
        
        required_fileds = ["email", "password", "classs", "name"]
        
        missing_fileds = [field for field in required_fileds if not data.get(field)]
        
       
        if len(missing_fileds) != 0:
            
            return {"message": f"Fileds require - {missing_fileds} "}, 400
        
        
        teacherId = create_uniqueId(role)
        
        hashed_password = hashPassword(password)
        
        teacher = Teacher(name, classs, email, hashed_password, role, teacherId)
        
        teacher_data  = teacher.to_dict()
        
        teacher_data["createdAt"] = datetime.utcnow()
        
        result, status = createTeacher(teacher_data)
        
        if status == 200:
            
            return result, status
        
        elif status == 400:
            
            return result, status

        
    # except Exception as e:
        
    #     return {"message": f"Error Creating Teacher - {e}"}, 500
    

def create_student(data):
    
    try:
        
        email = data.get("email") 
        password = data.get("password")
        classs = data.get("classs")
        name = data.get("name")
        role = "student"        
        
        required_fileds = ["email", "password", "classs", "name"]
        
        missing_fileds = [field for field in required_fileds if not data.get(field)]
        
        if len(missing_fileds) != 0:
                    
            return {"message": f"Fileds require - {missing_fileds}"}, 400
                
        
        studentId = create_uniqueId(role)
        
        hashed_password = hashPassword(password)
        
        resultTeacher, statusTeacher = findTeacher({"classs":classs})
        
        if statusTeacher == 400:
            
            return resultTeacher, statusTeacher
        
        resultTeacher = resultTeacher["payload"]
        
        teacherName = resultTeacher["name"]
                
        student = Student(name, classs, email, hashed_password, role, studentId, teacherName)
        
        student_data = student.to_dict()

        student_data["createdAt"] = datetime.utcnow()
           
        result, status = createStudent(student_data)
        
        if status == 200:
            
            return result, status
        
        elif status == 400:
            
            return result, status    
        
        
    except Exception as e:
        
        return {"message": f"Error Creating Teacher - {e}"}, 500
    
    
    
def logoutAdmin(data):
    
    adminId = data.get("adminId")
    
    if not adminId:

        return {"message": "Details not entered correctly !!"}, 400
    
    
    result, status =  updateadmin(adminId, {
                        "access_token": "",
                        "refresh_token": "",
                        "lastLogoutAt": datetime.utcnow(),
                        "isLoggedIn" : False
                    })
    
    if status == 400:
        
        return result, status


    return {"message": "Admin logged out sucessfully !!"}, 200


    