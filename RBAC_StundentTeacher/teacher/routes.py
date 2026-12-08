from flask import Blueprint
from middleware.token_middleware import token_required
from middleware.permission import roleMiddleware
from teacher.controller import teacherLogin, findTeacher, updateStudent, findStudent, findStudentByClass, teacherLogout, refreshToken



teacherRoute = Blueprint("teacherRoute", __name__)


teacherRoute.route("/teacherLogin", methods=["POST"])(teacherLogin)

teacherRoute.route("/viewTeacherData", methods=["POST"])(token_required(roleMiddleware("view_teacher")(findTeacher))) 

teacherRoute.route("/updateStudentData", methods=["POST"])(token_required(roleMiddleware("update_student")(updateStudent)))

teacherRoute.route("/findStudent", methods=["POST"])(token_required(roleMiddleware("view_student")(findStudent)))

teacherRoute.route("/findStudentByClass", methods=["POST"])(token_required(roleMiddleware("view_allstudent")(findStudentByClass)))

teacherRoute.route("/logoutTeacher", methods=["POST"])(token_required(roleMiddleware("logout_teacher")(teacherLogout)))

teacherRoute.route("/refreshToken")(refreshToken)

