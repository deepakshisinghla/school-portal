# School Portal – frontend

Plain HTML/CSS/JS frontend for the Flask RBAC (Principal / Admin / Teacher / Student) backend. No build step, no dependencies.

## Run it

1. Start your Flask backend (`python main.py`, default `http://127.0.0.1:5000`).
2. Serve this folder:
   ```
   cd school-portal-frontend
   python -m http.server 8080
   ```
3. Open http://localhost:8080 and sign in.

If your API runs elsewhere, change `DEFAULT_API_BASE` in `js/config.js`, or use **Server address** on the sign-in screen.

## What each role gets

| Role | Screens | Endpoints used |
|---|---|---|
| Principal | Create admin | `/principleLogin`, `/createAdmin` |
| Admin | Teachers and Students: add, find (by email or ID), edit, delete | `/adminLogin`, `/adminCreateTeacher`, `/adminViewTeacher`, `/adminUpdateTeacher`, `/adminDeleteTeacher`, `/adminCreateStudent`, `/adminViewStudent`, `/adminUpdateStudent`, `/adminDeleteStudent`, `/adminLogout` |
| Teacher | My profile, My class (table, edit name), Find student | `/teacherLogin`, `/viewTeacherData`, `/findStudentByClass`, `/findStudent`, `/updateStudentData`, `/logoutTeacher` |
| Student | My record | `/studentLogin`, `/viewStudentdata`, `/logoutStudent` |

Navigation mirrors `ROLE_PERMISSIONS` in `middleware/permission.py`. The JWT is decoded client-side only to read the role and ID; the server still enforces every permission.

Also included: automatic access-token refresh via `/refreshToken`, a session countdown, password show/hide, delete confirmations, dark mode, and a mobile layout.

## Files

```
index.html
css/styles.css
js/config.js   API URL, role labels
js/api.js      fetch client, JWT session, refresh
js/ui.js       toasts, modals, form helpers, ID card
js/views.js    all screens
js/app.js      sign-in, shell, router
```

## Backend changes this frontend needs

I did not edit your backend. These are the changes required for the frontend to work end to end.

**Required for anything to work**
1. **CORS.** `pip install flask-cors`, then in `main.py`: `from flask_cors import CORS` and `CORS(app)`.
2. **Register the student blueprint.** `main.py` never registers `studentRoute`; add `from student.routes import studentRoute` and `app.register_blueprint(studentRoute)`.
3. **Student login.** In `student/routes.py`, `/studentLogin` is wrapped in `token_required`, so nobody can log in. Use `studentRoute.route("/studentLogin", methods=["POST"])(studentLogin)`. In `student/service.py`, read `result["payload"]` (not `result`), and use one key consistently: the token carries `studId`, the DB field is `studentId`.

**Browsers can't send a body on GET**
4. Make `/adminViewTeacher` and `/adminLogout` accept `POST` (`methods=["POST"]`). The frontend sends POST with a JSON body.

**Calls that currently crash or never match**
5. `admin/controller.py` calls `updateTeacher(data)`, `deleteTeacher(data)`, `updateStudent(data)` and `deleteStudent(data)` with one argument; the repositories need `(id, data)`. The frontend sends `{teacherId, ...fields}` and `{studentId, ...fields}`, so pass `data["teacherId"]` / `data["studentId"]` as the id.
6. The repositories query `teaId` and `stuId`, but documents store `teacherId` and `studentId`. Update/delete never match until these agree.
7. `findStudentByClass`: pass `{"classs": classs}` to `find(...)`, exclude `_id` and `password`, and return `{"payload": list}, 200` (the service currently unpacks a bare list into `result, status`). The frontend sends `{"classs": "10-A"}`.
8. `findStudent` returns the password hash; add `"password": 0` to its projection.

**Security (not frontend-related, but worth fixing before real use)**
9. `/principleLogin` accepts any email and password. `admin_login` never checks the password. `teacher_login` calls `checkPassword` but ignores the result. `create_admin` stores the password in plain text (hash it like teachers and students).
