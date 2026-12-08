class Teacher:
    
    def __init__(self, name, classs, email, password, role, teacherId):
        self.name = name
        self.classs = classs
        self.email = email
        self.password = password
        self.role = role
        self.teacherId = teacherId
        

    def to_dict(self):
        
        return {
            "name": self.name,
            "classs":  self.classs,
            "email": self.email,
            "password": self.password,
            "role": self.role,
            "teacherId": self.teacherId
        }


