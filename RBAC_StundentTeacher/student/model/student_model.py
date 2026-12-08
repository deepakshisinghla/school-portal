class Student:
    
    def __init__(self, name, classs, email, password, role, studentId, teacherName):
        
        self.name = name
        self.classs = classs
        self.email = email
        self.password = password
        self.role = role
        self.studentId = studentId
        self.teacherName = teacherName
        

    def to_dict(self):
        
        return {
            "name": self.name,
            "classs":  self.classs,
            "email": self.email,
            "password": self.password,
            "role": self.role,
            "studentId": self.studentId,
            "teacherName": self.teacherName
        }


