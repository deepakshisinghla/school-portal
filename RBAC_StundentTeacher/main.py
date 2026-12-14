from flask import Flask
from flask_cors import CORS
from admin.routes import adminRoute, principleRoute
from teacher.routes import teacherRoute
from student.routes import studentRoute

app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app)  # Enables CORS for all routes and origins

@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


app.register_blueprint(adminRoute)
app.register_blueprint(principleRoute)
app.register_blueprint(teacherRoute)
app.register_blueprint(studentRoute)


if __name__=="__main__":
    app.run(debug=True)
    
    
    
    