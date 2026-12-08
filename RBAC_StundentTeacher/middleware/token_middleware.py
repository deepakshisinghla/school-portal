from functools import wraps
from flask import request, jsonify, g
from utills.jwthelper import verifyAccessToken
# from jwt import ExpiredSignatureError, InvalidTokenError
# from repositories.user_repository import find_by_email

def token_required(func):
    
    @wraps(func)
    def wrapper(*args, **Kwargs):
        
        auth_header = request.headers.get("Authorization")
        
        if not auth_header:
            return jsonify({"message": "Authorization Header Missing"}), 401
        
        token = auth_header.split()[1]
        
        # if not token :
        #     return jsonify({"message": "Invalid Token"}), 401
        
        try:
        
            payload = verifyAccessToken(token)
            
            g.user = payload
            
            # if payload["role"] == "admin" :
            
            #     g.user = payload
                
            # else:
                
            #     user = find_by_email(payload["email"])
            #     g.user = user
            
            
        # except ExpiredSignatureError:
        #     return jsonify({"message": "Token has expired"}), 401


        # except InvalidTokenError:
        #     return jsonify({"message": "Invalid token"}), 401
           
            
        except Exception as e:
            
            print(f"Token Error - {e}")
            
            return jsonify({"message":"Token Error"}), 401
        
        
        return func(*args, **Kwargs)
    
    return wrapper