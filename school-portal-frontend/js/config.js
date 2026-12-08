/* Edit DEFAULT_API_BASE if your Flask server runs somewhere else.
   Users can also change it on the sign-in screen (stored in localStorage). */
window.CONFIG = {
  DEFAULT_API_BASE: "http://127.0.0.1:5000",

  // Role -> login endpoint (matches your Flask routes)
  LOGIN_ENDPOINTS: {
    principle: "/principleLogin",
    admin: "/adminLogin",
    teacher: "/teacherLogin",
    student: "/studentLogin",
  },

  ROLES: {
    principle: { label: "Principal", hint: "Creates school admins", color: "var(--c-principle)" },
    admin:     { label: "Admin",     hint: "Manages teachers and students", color: "var(--c-admin)" },
    teacher:   { label: "Teacher",   hint: "Views and updates their class", color: "var(--c-teacher)" },
    student:   { label: "Student",   hint: "Views their own record", color: "var(--c-student)" },
  },
};
