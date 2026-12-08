from config import Config
from  admin.repository import findAll, collection_admin
from teacher.repository.teacher import findAllTeacher
from student.repository.student import findAllStudent


# def createAdminCode():
    
#     schoolName = Config.school_short_name
    
#     uniqueCode = schoolName+"-"+"ADM"+"-"+"001"
    
#     return uniqueCode


# def createTeacherCode():
    
#     pass



def createUniqueCode(code):
    
    schoolName = Config.school_short_name
    
    uniqueCode = schoolName+"-"+code+"-"+"001"
    
    return uniqueCode



def create_uniqueId(role):
    
    
    if role == "admin":
        
        result, status = findAll()
        
        code = result["payload"][0]["adminId"]
        
        if len(code) == 0 :
            
            uniqueCode =  createUniqueCode("ADM")
            
            return uniqueCode 
        
        number =  int(code[-3:]) + 1
        
        uniqueCode = code[:-3] + f"{number:03d}"
        
        return uniqueCode
    
    
    
    if role == "teacher":
        
        result, status = findAllTeacher()
        
        if not result["payload"]: 
            
            uniqueCode = createUniqueCode("TEA")
                        
            return uniqueCode
        
        code = result["payload"][0]["teacherId"]
        
        number =  int(code[-3:]) + 1
        
        uniqueCode = code[:-3] + f"{number:03d}"        
        
        return uniqueCode
    
    
    
    if role == "student":  
        
        result, status = findAllStudent()
        
        if not result["payload"]: 
                    
            uniqueCode = createUniqueCode("STU")
                        
            return uniqueCode
        
        code = result["payload"][0]["studentId"]
        
        number =  int(code[-3:]) + 1
        
        uniqueCode = code[:-3] + f"{number:08d}"        
        
        return uniqueCode
    


    
    if role == "hod":
        
        result, status = findAllStudent()
        
        code = result["payload"][0]["adminId"]
        
        if len(code) == 0:
            
            uniqueCode = createUniqueCode("hod")
            
            return uniqueCode
        
        number =  int(code[-3:]) + 1
        
        uniqueCode = code[:-3] + f"{number:02d}"        
        
        return uniqueCode
    
    
    
