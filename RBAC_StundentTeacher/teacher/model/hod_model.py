
class HOD:
    
    def __init__(self, name, classs, email, password, role, hodId):
        
        self.name = name
        self.classs = classs
        self.email = email
        self.password = password
        self.role = role
        self.hodId = hodId
        

    def to_dict(self):
        
        return {
            "name": self.name,
            "classs":  self.classs,
            "email": self.email,
            "password": self.password,
            "role": self.role,
            "hodId": self.hodId
        }


