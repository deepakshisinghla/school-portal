import bcrypt


def hashPassword(data):
    
    salt = bcrypt.gensalt()
    
    return bcrypt.hashpw(data.encode('utf-8'), salt)
    


def checkPassword(password, password1):
    
    return bcrypt.checkpw(password.encode(), password1)


