from flask import Blueprint
from middleware.permission import roleMiddleware
from middleware.token_middleware  import token_required
from student.controller import studentLogin, viewStudent, studentLogout


studentRoute = Blueprint("studentRoute", __name__)


studentRoute.route("/studentLogin", methods=["POST"])((studentLogin))

studentRoute.route("/viewStudentdata", methods=["POST"])(token_required(roleMiddleware("view_student")(viewStudent)))

studentRoute.route("/logoutStudent", methods=["POST"])(token_required(roleMiddleware("logout_student")(studentLogout)))

# studentRoute.route("/refreshToken")(refreshToken)

