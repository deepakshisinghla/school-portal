from flask import request, jsonify
from admin.service import create_admin, admin_login, login_principle, create_teacher, logoutAdmin, create_student
from student.repository.student import createStudent, updateStudent, deleteStudent, updateAll, findAllStudent, findStudent
from teacher.repository.teacher import updateTeacher, updateAll, deleteTeacher, deleteAll, findAllTeacher, findTeacher
from teacher.repository.hod import createHod, updateHOD, updateAll, deleteHOD, deleteAll, findAllHOD, findHOD
from utills.jwthelper import refresh_token



def principleLogin():
    
    data = request.get_json()
    
    result, status = login_principle(data)
    
    return jsonify(result), status


def createAdmin():
    
    data = request.get_json()
    
    result, status = create_admin(data)

    return jsonify(result), status



def adminLogin():
    
    data = request.get_json()
    
    result, status = admin_login(data) 
    
    return jsonify(result), status



def adminCreateStudent():
    
    data = request.get_json()
    
    result, status = create_student(data)
    
    return jsonify(result), status



def adminUpdateStudent():
    
    data = request.get_json()
    
    result, status = updateStudent(data)
    
    return jsonify(result), status



def adminDeleteStudent():
    
    data = request.get_json()
    
    result, status = deleteStudent(data)
    
    return jsonify(result), status



def adminViewStudent():
    
    data = request.get_json()
    
    result, status = findStudent(data)
    
    return jsonify(result), status


def adminCreateTeacher():
    
    data = request.get_json()
    
    result, status = create_teacher(data)
    
    return jsonify(result), status


def adminUpdateTeacher():
    
    data = request.get_json()

    result, status = updateTeacher(data)
    
    return jsonify(result), status


def adminViewTeacher():
    
    data = request.get_json()
    
    print("data -> ", data)
    
    result, status = findTeacher(data)
    
    return jsonify(result), status


def adminDeleteTeacher():
    
    data = request.get_json()
        
    result, status = deleteTeacher(data)
        
    return jsonify(result), status
    

def adminLogout():
    
    data = request.get_json()
    
    result, status = logoutAdmin(data)
    
    return jsonify(result), status
    
    
def refreshToken():
    
    auth_headers = request.headers.get("Authorization")
    
    if not auth_headers:
        
        return jsonify({"message": "Auth Headers missing."}), 400
    
    result, status = refresh_token(auth_headers)
    
    
    return jsonify(result), status
    
