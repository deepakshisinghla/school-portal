from flask import request, jsonify
from student.service import student_login, view_student, student_logout
from utills.jwthelper import refresh_token



def studentLogin():
    
    data = request.get_json()
    
    result, status = student_login(data)
    
    return result, status



def  viewStudent():

    data = request.get_json()

    result, status = view_student(data)

    return result, status



def studentLogout():
    
    data  = request.get_json()
    
    result, status = student_logout(data)

    return result, status


def refreshToken():
    
    auth_headers = request.headers.get("Authorization")
    
    if not auth_headers:
        
        return jsonify({"message": "Auth Headers missing."}), 400
    
    result, status = refresh_token(auth_headers)
    
    
    return jsonify(result), status
