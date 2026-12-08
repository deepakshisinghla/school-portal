/* Screens for each role. Every view is a function (container) => void */

const Views = {};

/* ---------- shared helpers ---------- */
const recordOf = (r) => (r && r.payload) || null;
const listOf = (r) => (Array.isArray(r) ? r : (r && Array.isArray(r.payload) ? r.payload : []));
const pageHead = (title, sub = "") =>
  `<header class="page-head"><h1>${esc(title)}</h1>${sub ? `<p>${esc(sub)}</p>` : ""}</header>`;

async function loadTeacherProfile(force = false) {
  if (!force) {
    try { const c = JSON.parse(sessionStorage.getItem("rbac.teacher")); if (c) return c; } catch {}
  }
  const r = await Api.request("/viewTeacherData", { body: { teacherId: currentUserId() } });
  const rec = recordOf(r);
  if (!rec) throw new Error("Teacher record not found.");
  try { sessionStorage.setItem("rbac.teacher", JSON.stringify(rec)); } catch {}
  return rec;
}

/* ---------- Principal ---------- */
Views.principalAdmins = (el) => {
  el.innerHTML = `
    ${pageHead("Create admin", "Admins add and manage the school's teachers and students.")}
    <div class="grid one">
      <section class="panel">
        <form id="admin-form" novalidate>
          ${field({ name: "schoolName", label: "School name", placeholder: "e.g. Greenfield Public School" })}
          ${field({ name: "email", label: "Admin email", type: "email", autocomplete: "off" })}
          ${field({ name: "password", label: "Temporary password", type: "password", autocomplete: "new-password", help: "Share this with the admin securely. They sign in with it." })}
          <button class="btn primary" type="submit">Create admin</button>
        </form>
      </section>
    </div>`;
  bindPasswordToggles(el);
  const form = el.querySelector("#admin-form");
  form.onsubmit = async (e) => {
    e.preventDefault();
    const d = formData(form);
    if (!d.schoolName || !d.email || !d.password) return showFormError(form, "Fill in school name, email and password.");
    showFormError(form, "");
    try {
      await withBusy(form.querySelector("[type=submit]"), "Creating…", () =>
        Api.request("/createAdmin", { body: { ...d, role: "admin" } }));
      toast(`Admin ${d.email} created`);
      form.reset();
    } catch (err) { showFormError(form, err.message); }
  };
};

/* ---------- Admin ---------- */
Views.adminOverview = (el) => {
  const s = Session.get();
  el.innerHTML = `
    ${pageHead("Welcome back", s.email)}
    <div class="tiles">
      <a class="tile" href="#/teachers" style="--role:var(--c-teacher)"><strong>Teachers</strong><span>Add a teacher, look one up, edit or remove them.</span></a>
      <a class="tile" href="#/students" style="--role:var(--c-student)"><strong>Students</strong><span>Enrol a student into a class and manage their record.</span></a>
    </div>
    <p class="note">Enrolling a student needs a teacher assigned to that class first. Create the teacher, then the student.</p>`;
};

function peopleManager(cfg) {
  return (el) => {
    const L = cfg.label;
    el.innerHTML = `
      ${pageHead(cfg.title, cfg.sub)}
      <div class="grid two">
        <section class="panel">
          <h2>Add ${L}</h2>
          <form id="create-form" novalidate>
            ${field({ name: "name", label: "Full name" })}
            ${field({ name: "email", label: "Email", type: "email" })}
            ${field({ name: "classs", label: "Class", placeholder: "e.g. 10-A" })}
            ${field({ name: "password", label: "Password", type: "password", autocomplete: "new-password" })}
            <button class="btn primary" type="submit">Add ${L}</button>
          </form>
        </section>
        <section class="panel">
          <h2>Find ${L}</h2>
          <form id="find-form" class="inline-form" novalidate>
            <div class="field grow">
              <label for="q">Email or ${L} ID</label>
              <input id="q" name="q" required placeholder="${cfg.idExample}" autocomplete="off">
            </div>
            <button class="btn" type="submit">Find</button>
          </form>
          <div id="result" aria-live="polite">${emptyState(`No ${L} selected`, `Search by email or ${L} ID to see their card.`)}</div>
        </section>
      </div>`;
    bindPasswordToggles(el);
    const result = el.querySelector("#result");

    const filterFor = (q) => (q.includes("@") ? { email: q } : { [cfg.idKey]: q });

    function showRecord(rec) {
      result.innerHTML = idCard(rec, {
        role: cfg.role,
        actions: `<button class="btn" data-edit>Edit</button><button class="btn danger-outline" data-del>Delete</button>`,
      });
      result.querySelector("[data-edit]").onclick = () => edit(rec);
      result.querySelector("[data-del]").onclick = () => remove(rec);
    }

    async function lookup(q) {
      result.innerHTML = `<div class="loading">Searching…</div>`;
      try {
        const r = await Api.request(cfg.viewPath, { body: filterFor(q) });
        const rec = recordOf(r);
        if (!rec) { result.innerHTML = emptyState(`No ${L} found`, `Check the spelling of "${q}" and try again.`); return null; }
        showRecord(rec); return rec;
      } catch (err) {
        result.innerHTML = emptyState("Couldn't load", err.message); return null;
      }
    }

    el.querySelector("#find-form").onsubmit = (e) => {
      e.preventDefault();
      const q = el.querySelector("#q").value.trim();
      if (q) lookup(q);
    };

    const createForm = el.querySelector("#create-form");
    createForm.onsubmit = async (e) => {
      e.preventDefault();
      const d = formData(createForm);
      if (!d.name || !d.email || !d.classs || !d.password) return showFormError(createForm, "Fill in name, email, class and password.");
      showFormError(createForm, "");
      try {
        await withBusy(createForm.querySelector("[type=submit]"), "Adding…", () => Api.request(cfg.createPath, { body: d }));
        toast(`${d.name} added`);
        createForm.reset();
        el.querySelector("#q").value = d.email;
        lookup(d.email);
      } catch (err) { showFormError(createForm, err.message); }
    };

    function edit(rec) {
      openModal({
        title: `Edit ${L}`,
        body: field({ name: "name", label: "Full name", value: rec.name }) +
              field({ name: "email", label: "Email", type: "email", value: rec.email }) +
              field({ name: "classs", label: "Class", value: rec.classs }),
        onConfirm: async (d) => {
          await Api.request(cfg.updatePath, { body: { [cfg.idKey]: rec[cfg.idKey], ...d } });
          toast(`${d.name || L} updated`);
          const fresh = await lookup(d.email || rec.email);
          if (!fresh) showRecord({ ...rec, ...d });
        },
      });
    }

    function remove(rec) {
      openModal({
        title: `Delete ${rec.name || L}?`,
        body: `<p>This permanently removes ${esc(rec.name || "this " + L)} (${esc(rec.email)}). It can't be undone.</p>`,
        confirmLabel: `Delete ${L}`, danger: true,
        onConfirm: async () => {
          await Api.request(cfg.deletePath, { body: { [cfg.idKey]: rec[cfg.idKey] } });
          toast(`${rec.name || L} deleted`);
          result.innerHTML = emptyState(`${rec.name || L} deleted`, `Search again to find another ${L}.`);
        },
      });
    }
  };
}

Views.adminTeachers = peopleManager({
  label: "teacher", role: "teacher", idKey: "teacherId", title: "Teachers",
  sub: "Each class has one teacher. Students are enrolled under their class teacher.",
  idExample: "teacher@school.edu or SCH-TEA-001",
  createPath: "/adminCreateTeacher", updatePath: "/adminUpdateTeacher",
  deletePath: "/adminDeleteTeacher", viewPath: "/adminViewTeacher",
});

Views.adminStudents = peopleManager({
  label: "student", role: "student", idKey: "studentId", title: "Students",
  sub: "Enrol students into a class. The class teacher is filled in automatically.",
  idExample: "student@school.edu or SCH-STU-00000001",
  createPath: "/adminCreateStudent", updatePath: "/adminUpdateStudent",
  deletePath: "/adminDeleteStudent", viewPath: "/adminViewStudent",
});

/* ---------- Teacher ---------- */
Views.teacherProfile = async (el) => {
  el.innerHTML = pageHead("My profile") + `<div class="loading">Loading…</div>`;
  try {
    const rec = await loadTeacherProfile(true);
    el.innerHTML = pageHead("My profile", `You teach class ${rec.classs}.`) + `<div class="grid one narrow">${idCard(rec, { role: "teacher" })}</div>`;
  } catch (err) {
    el.innerHTML = pageHead("My profile") + emptyState("Couldn't load your profile", err.message);
  }
};

function studentRows(list) {
  return list.map((s) => `
    <tr>
      <td><span class="mini-avatar">${esc(initials(s.name))}</span>${esc(s.name)}</td>
      <td>${esc(s.email)}</td>
      <td>${esc(s.classs)}</td>
      <td class="right"><button class="btn small" data-edit="${esc(s.email)}" data-name="${esc(s.name)}">Edit name</button></td>
    </tr>`).join("");
}

function editStudentName(email, name, done) {
  openModal({
    title: "Edit student",
    body: `<p class="help-top">${esc(email)}</p>` + field({ name: "name", label: "Full name", value: name }),
    onConfirm: async (d) => {
      await Api.request("/updateStudentData", { body: { email, name: d.name } });
      toast("Student updated");
      done && done();
    },
  });
}

Views.teacherClass = async (el) => {
  el.innerHTML = pageHead("My class") + `<div class="loading">Loading students…</div>`;
  try {
    const t = await loadTeacherProfile();
    const r = await Api.request("/findStudentByClass", { body: { classs: t.classs } });
    const list = listOf(r);
    const render = () => {
      el.innerHTML = pageHead(`Class ${t.classs}`, `${list.length} ${list.length === 1 ? "student" : "students"} enrolled.`) +
        (list.length
          ? `<div class="table-wrap"><table>
              <thead><tr><th>Name</th><th>Email</th><th>Class</th><th><span class="sr">Actions</span></th></tr></thead>
              <tbody>${studentRows(list)}</tbody></table></div>`
          : emptyState("No students yet", "Ask an admin to enrol students into this class."));
      el.querySelectorAll("[data-edit]").forEach((b) => (b.onclick = () => editStudentName(b.dataset.edit, b.dataset.name, () => Views.teacherClass(el))));
    };
    render();
  } catch (err) {
    el.innerHTML = pageHead("My class") + emptyState("Couldn't load students", err.message);
  }
};

Views.teacherFind = (el) => {
  el.innerHTML = `
    ${pageHead("Find a student", "Look up a student in your class by email.")}
    <div class="grid one narrow">
      <section class="panel">
        <form id="find-form" class="inline-form" novalidate>
          <div class="field grow"><label for="q">Student email</label><input id="q" name="q" type="email" required placeholder="student@school.edu"></div>
          <button class="btn" type="submit">Find</button>
        </form>
        <div id="result" aria-live="polite">${emptyState("No student selected", "Enter an email to see the student's card.")}</div>
      </section>
    </div>`;
  const result = el.querySelector("#result");
  async function lookup(email) {
    result.innerHTML = `<div class="loading">Searching…</div>`;
    try {
      const r = await Api.request("/findStudent", { body: { email } });
      const rec = recordOf(r);
      if (!rec) { result.innerHTML = emptyState("No student found", `Nobody is registered with ${email}.`); return; }
      result.innerHTML = idCard(rec, { role: "student", actions: `<button class="btn" data-edit>Edit name</button>` });
      result.querySelector("[data-edit]").onclick = () => editStudentName(rec.email, rec.name, () => lookup(email));
    } catch (err) { result.innerHTML = emptyState("Couldn't load", err.message); }
  }
  el.querySelector("#find-form").onsubmit = (e) => {
    e.preventDefault();
    const v = el.querySelector("#q").value.trim();
    if (v) lookup(v);
  };
};

/* ---------- Student ---------- */
Views.studentProfile = async (el) => {
  el.innerHTML = pageHead("My record") + `<div class="loading">Loading…</div>`;
  try {
    const r = await Api.request("/viewStudentdata", { body: { studId: currentUserId() } });
    const rec = recordOf(r);
    if (!rec) throw new Error("Your student record wasn't found.");
    el.innerHTML = pageHead("My record", `Class ${rec.classs}`) + `<div class="grid one narrow">${idCard(rec, { role: "student" })}</div>`;
  } catch (err) {
    el.innerHTML = pageHead("My record") + emptyState("Couldn't load your record", err.message);
  }
};
