
class Admin:

    def __init__(self, email, password, schoolName, adminId, role):
        
        self.email = email
        self.password = password
        self.schoolName = schoolName
        self.adminId = adminId
        self.role = role


    def to_dict(self):

        return {
            "email": self.email,
            "password": self.password, 
            "schoolName": self.schoolName,
            "adminId": self.adminId,
            "role": self.role
        }
        
        
