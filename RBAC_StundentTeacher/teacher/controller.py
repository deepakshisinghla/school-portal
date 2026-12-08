from flask import request, jsonify
from teacher.service import teacher_login, find_teacher, update_student, find_student, find_Student_by_class, teacher_logout
from utills.jwthelper import refresh_token


def teacherLogin():
    
    data = request.get_json()

    result, status = teacher_login(data)
    
    return result, status



def findTeacher():
    
    data = request.get_json()
    
    result, status = find_teacher(data)
    
    return result, status



def updateStudent():
    
    data = request.get_json()
        
    result, status = update_student(data)
        
    return result, status
    
    
    
def findStudent():
    
    data = request.get_json()
    
    result, status = find_student(data)
    
    return result, status



def findStudentByClass():
    
    data = request.get_json()
    
    result, status = find_Student_by_class(data)
    
    print("result1 --> ", result)
    
    return result, status



def teacherLogout():
    
    data = request.get_json()

    result, status = teacher_logout(data)

    return result, status


def refreshToken():
    
    auth_headers = request.headers.get("Authorization")
    
    if not auth_headers:
        
        return jsonify({"message": "Auth Headers missing."}), 400
    
    result, status = refresh_token(auth_headers)
    
    
    return jsonify(result), status