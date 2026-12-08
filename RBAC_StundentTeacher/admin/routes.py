from flask import Blueprint
from admin.controller import adminLogin, createAdmin, principleLogin, adminCreateTeacher, adminUpdateTeacher, adminDeleteTeacher, adminViewTeacher, adminCreateStudent, adminUpdateStudent, adminDeleteStudent, adminViewStudent, adminLogout, refreshToken
from middleware.permission import roleMiddleware
from middleware.token_middleware import token_required

adminRoute = Blueprint("adminRoute", __name__)

principleRoute = Blueprint("principleRoute", __name__)


principleRoute.route("/principleLogin", methods=["POST"])(principleLogin)

adminRoute.route("/createAdmin", methods=["POST"])(token_required(roleMiddleware("create_admin")(createAdmin)))

adminRoute.route("/adminLogin",methods=["POST"])(adminLogin)

adminRoute.route("/adminCreateTeacher", methods=["POST"])(token_required(roleMiddleware("create_teacher")(adminCreateTeacher)))

adminRoute.route("/adminUpdateTeacher", methods=["POST"])(token_required(roleMiddleware("update_teacher")(adminUpdateTeacher)))

adminRoute.route("/adminDeleteTeacher", methods=["POST"])(token_required(roleMiddleware("delete_teacher")(adminDeleteTeacher)))

adminRoute.route("/adminViewTeacher", methods=["POST"])(token_required(roleMiddleware("view_teacher")(adminViewTeacher)))

adminRoute.route("/adminCreateStudent", methods=["POST"])(token_required(roleMiddleware("create_student")(adminCreateStudent)))

adminRoute.route("/adminUpdateStudent", methods=["POST"])(token_required(roleMiddleware("update_student")(adminUpdateStudent)))

adminRoute.route("/adminDeleteStudent", methods=["POST"])(token_required(roleMiddleware("delete_student")(adminDeleteStudent)))

adminRoute.route("/adminViewStudent", methods=["POST"])(token_required(roleMiddleware("view_student")(adminViewStudent)))

adminRoute.route("/adminLogout", methods=["POST"])(token_required(roleMiddleware("logout_admin")(adminLogout)))

adminRoute.route("/refreshToken")(refreshToken)

