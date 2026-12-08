from functools import wraps
from flask import request, jsonify, g


ROLE_PERMISSIONS = {
    
     "principle" : [
        "create_admin", 
        "delete_admin",
        "update_admin"
    ],
    
    "admin": [
        
        "create_teacher",
        "update_teacher",
        "delete_teacher",
        "view_teacher",
        
        "create_student",
        "update_student",
        "delete_student",
        "view_student",
        "logout_admin"
    ],
    
    "teacher": [
        
        "update_student",
        "view_student",
        "view_allstudent",
          
        "view_teacher" ,
        "update_teacher",
        
        "teacher_login",
        "logout_teacher"
    ],

    "student": [
        
        "student_login",
        "view_student",
        "logout_student"
        
    ]
    
}

def roleMiddleware(permission):
    
    def decorator(func):
        
        @wraps(func)
        def wrapper(*args, **Kwargs):
            
            logged_in_User = g.user["role"]
            
            permissions = ROLE_PERMISSIONS.get(logged_in_User, [])
            
            if permission not in permissions:
                
                return jsonify({"message": "Permission Denied"}), 403
            
            return func(*args, **Kwargs)
        
        return wrapper
    
    return decorator
    


