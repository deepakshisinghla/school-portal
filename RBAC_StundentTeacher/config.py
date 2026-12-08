from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    mongo_url = os.getenv("mongoUrl")
    secret_key = os.getenv("secretKey")
    admin_collection = os.getenv("adminCollection")
    teacher_collection = os.getenv("teacherCollection")
    hod_collection = os.getenv("hodCollection")
    student_collection = os.getenv("studentCollection")
    database_name = os.getenv("databaseName")
    school_short_name = os.getenv("schoolShortName")
    
