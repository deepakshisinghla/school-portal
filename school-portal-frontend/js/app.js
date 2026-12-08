/* Shell: sign-in screen, role-based navigation, router, session timer */

/* Mirrors ROLE_PERMISSIONS in middleware/permission.py: what each role can open */
const NAV = {
  principle: [{ id: "admins", label: "Create admin", view: Views.principalAdmins }],
  admin: [
    { id: "overview", label: "Overview", view: Views.adminOverview },
    { id: "teachers", label: "Teachers", view: Views.adminTeachers },
    { id: "students", label: "Students", view: Views.adminStudents },
  ],
  teacher: [
    { id: "profile", label: "My profile", view: Views.teacherProfile },
    { id: "class", label: "My class", view: Views.teacherClass },
    { id: "find", label: "Find student", view: Views.teacherFind },
  ],
  student: [{ id: "profile", label: "My record", view: Views.studentProfile }],
};

const app = document.getElementById("app");
let timerHandle = null;

/* ---------- sign in ---------- */
function renderLogin(notice = "") {
  clearInterval(timerHandle);
  let chosen = "admin";
  try { chosen = localStorage.getItem("rbac.lastRole") || "admin"; } catch {}
  app.innerHTML = `
    <main class="login">
      <section class="login-side">
        <h1>School portal</h1>
        <p>Choose how you sign in.</p>
        <div class="role-cards" role="radiogroup" aria-label="Sign in as">
          ${Object.entries(CONFIG.ROLES).map(([key, r]) => `
            <button type="button" class="role-card" role="radio" aria-checked="${key === chosen}" data-role="${key}" style="--role:${r.color}">
              <span class="slot" aria-hidden="true"></span>
              <span class="role-name">${esc(r.label)}</span>
              <span class="role-hint">${esc(r.hint)}</span>
            </button>`).join("")}
        </div>
      </section>
      <section class="login-form">
        <form id="login" novalidate>
          <h2>Sign in as <span id="role-label"></span></h2>
          ${notice ? `<div class="form-error" role="alert">${esc(notice)}</div>` : ""}
          ${field({ name: "email", label: "Email", type: "email", autocomplete: "username" })}
          ${field({ name: "password", label: "Password", type: "password", autocomplete: "current-password" })}
          <button class="btn primary wide" type="submit">Sign in</button>
          <details class="server">
            <summary>Server address</summary>
            <div class="field"><label for="api">API base URL</label>
              <input id="api" value="${esc(Api.base())}" spellcheck="false"></div>
          </details>
        </form>
      </section>
    </main>`;
  bindPasswordToggles(app);
  const form = app.querySelector("#login");
  const label = app.querySelector("#role-label");
  const select = (key) => {
    chosen = key;
    label.textContent = CONFIG.ROLES[key].label;
    label.style.setProperty("--role", CONFIG.ROLES[key].color);
    app.querySelectorAll(".role-card").forEach((c) => c.setAttribute("aria-checked", c.dataset.role === key));
    try { localStorage.setItem("rbac.lastRole", key); } catch {}
  };
  app.querySelectorAll(".role-card").forEach((c) => (c.onclick = () => select(c.dataset.role)));
  select(chosen);

  form.onsubmit = async (e) => {
    e.preventDefault();
    const d = formData(form);
    if (!d.email || !d.password) return showFormError(form, "Enter your email and password.");
    Api.setBase(app.querySelector("#api").value || CONFIG.DEFAULT_API_BASE);
    showFormError(form, "");
    try {
      await withBusy(form.querySelector("[type=submit]"), "Signing in…", () => Api.login(chosen, d.email, d.password));
      location.hash = "#/" + NAV[Session.get().role === "principle" ? "principle" : Session.get().role][0].id;
      route();
    } catch (err) { showFormError(form, err.message); }
  };
}

/* ---------- shell ---------- */
function renderShell(session, activeId) {
  const roleKey = session.role in NAV ? session.role : session.loginRole;
  const meta = CONFIG.ROLES[roleKey];
  app.innerHTML = `
    <div class="shell" style="--role:${meta.color}">
      <aside class="sidebar">
        <div class="brand">School portal</div>
        <nav aria-label="Main">
          ${NAV[roleKey].map((n) => `<a href="#/${n.id}" ${n.id === activeId ? 'aria-current="page"' : ""}>${esc(n.label)}</a>`).join("")}
        </nav>
        <div class="who">
          <span class="role-pill">${esc(meta.label)}</span>
          <span class="who-email">${esc(session.email)}</span>
          <span class="timer" id="timer" title="Your session expires automatically"></span>
          <button class="btn ghost small" id="logout">Sign out</button>
        </div>
      </aside>
      <main id="view" class="content" tabindex="-1"></main>
    </div>`;
  document.getElementById("logout").onclick = () => signOut();
  startTimer(session);
  return document.getElementById("view");
}

function startTimer(session) {
  clearInterval(timerHandle);
  const tick = async () => {
    const s = Session.get(); if (!s) return;
    const el = document.getElementById("timer"); if (!el) return;
    const left = (s.claims.exp || 0) - Math.floor(Date.now() / 1000);
    if (left <= 0) {
      if (!(await Api.refresh())) return signOut("Your session expired. Sign in again.", false);
      return;
    }
    el.textContent = `Session ${Math.floor(left / 60)}:${String(left % 60).padStart(2, "0")}`;
    el.classList.toggle("warn", left < 120);
  };
  tick(); timerHandle = setInterval(tick, 1000);
}

async function signOut(notice = "", callServer = true) {
  const s = Session.get();
  if (s && callServer) {
    const id = currentUserId();
    const call = { admin: ["/adminLogout", { adminId: id }], teacher: ["/logoutTeacher", { teacherId: id }], student: ["/logoutStudent", { studId: id }] }[s.role];
    if (call) { try { await Api.request(call[0], { body: call[1] }); } catch {} } // best effort: always sign out locally
  }
  Session.clear();
  location.hash = "#/login";
  renderLogin(notice);
}

/* ---------- router ---------- */
async function route() {
  const session = Session.get();
  const page = (location.hash.replace(/^#\//, "") || "").split("?")[0];
  if (!session) return renderLogin();
  const roleKey = session.role in NAV ? session.role : session.loginRole;
  const items = NAV[roleKey];
  const current = items.find((n) => n.id === page) || items[0];
  if (current.id !== page) { location.hash = "#/" + current.id; return; }
  const view = renderShell(session, current.id);
  try { await current.view(view); }
  catch (err) {
    if (err.sessionExpired) return signOut("Your session expired. Sign in again.", false);
    view.innerHTML = emptyState("Something went wrong", err.message);
  }
}

window.addEventListener("hashchange", route);
// Any view's API call that fails with an expired session ends up here too
window.addEventListener("unhandledrejection", (e) => {
  if (e.reason && e.reason.sessionExpired) { e.preventDefault(); signOut("Your session expired. Sign in again.", false); }
});
route();
