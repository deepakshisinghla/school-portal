/* Small UI helpers: escaping, toasts, modals, form utilities */

const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

const initials = (name = "") =>
  name.trim().split(/\s+/).slice(0, 2).map((p) => p[0] || "").join("").toUpperCase() || "?";

function toast(message, type = "ok") {
  const el = document.createElement("div");
  el.className = "toast " + type;
  el.textContent = message;
  document.getElementById("toasts").appendChild(el);
  setTimeout(() => el.remove(), type === "err" ? 6000 : 3500);
}

function formData(form) {
  const out = {};
  new FormData(form).forEach((v, k) => { out[k] = typeof v === "string" ? v.trim() : v; });
  return out;
}

function showFormError(form, message) {
  let box = form.querySelector(".form-error");
  if (!box) {
    box = document.createElement("div");
    box.className = "form-error"; box.setAttribute("role", "alert");
    form.prepend(box);
  }
  box.textContent = message || "";
  box.hidden = !message;
}

/** Disable a button + show progress text while an async job runs */
async function withBusy(btn, label, job) {
  const original = btn.textContent;
  btn.disabled = true; btn.textContent = label;
  try { return await job(); }
  finally { btn.disabled = false; btn.textContent = original; }
}

function openModal({ title, body, confirmLabel = "Save changes", danger = false, onConfirm }) {
  const root = document.getElementById("modal-root");
  const prevFocus = document.activeElement;
  root.innerHTML = `
    <div class="modal-backdrop">
      <form class="modal" role="dialog" aria-modal="true" aria-labelledby="modal-title">
        <h2 id="modal-title">${esc(title)}</h2>
        <div class="modal-body">${body}</div>
        <div class="modal-actions">
          <button type="button" class="btn ghost" data-close>Cancel</button>
          <button type="submit" class="btn ${danger ? "danger" : "primary"}">${esc(confirmLabel)}</button>
        </div>
      </form>
    </div>`;
  const form = root.querySelector("form");
  const close = () => { root.innerHTML = ""; document.removeEventListener("keydown", onKey); prevFocus && prevFocus.focus && prevFocus.focus(); };
  const onKey = (e) => { if (e.key === "Escape") close(); };
  document.addEventListener("keydown", onKey);
  root.querySelector("[data-close]").onclick = close;
  root.querySelector(".modal-backdrop").addEventListener("mousedown", (e) => { if (e.target.classList.contains("modal-backdrop")) close(); });
  const first = form.querySelector("input, select, button[type=submit]");
  first && first.focus();
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const submit = form.querySelector("[type=submit]");
    try {
      await withBusy(submit, "Working…", () => onConfirm(formData(form)));
      close();
    } catch (err) {
      showFormError(form, err.message);
    }
  });
  return { close };
}

function field({ name, label, type = "text", value = "", required = true, placeholder = "", autocomplete = "off", help = "" }) {
  const id = "f-" + name + "-" + Math.random().toString(36).slice(2, 7);
  const pw = type === "password";
  return `
    <div class="field">
      <label for="${id}">${esc(label)}</label>
      <div class="${pw ? "pw-wrap" : ""}">
        <input id="${id}" name="${esc(name)}" type="${type}" value="${esc(value)}" ${required ? "required" : ""}
          placeholder="${esc(placeholder)}" autocomplete="${autocomplete}">
        ${pw ? `<button type="button" class="pw-toggle" data-pw aria-label="Show password">Show</button>` : ""}
      </div>
      ${help ? `<p class="help">${esc(help)}</p>` : ""}
    </div>`;
}

/** Wire up show/hide buttons inside a container */
function bindPasswordToggles(scope = document) {
  scope.querySelectorAll("[data-pw]").forEach((b) => {
    b.onclick = () => {
      const input = b.parentElement.querySelector("input");
      const show = input.type === "password";
      input.type = show ? "text" : "password";
      b.textContent = show ? "Hide" : "Show";
      b.setAttribute("aria-label", show ? "Hide password" : "Show password");
    };
  });
}

/** Render a profile as a school ID card */
function idCard(rec, { role, extra = [], actions = "" } = {}) {
  const meta = CONFIG.ROLES[role] || { label: role, color: "var(--c-admin)" };
  const idKey = { teacher: "teacherId", student: "studentId", admin: "adminId" }[role];
  const rows = [
    ["Email", rec.email],
    rec.classs != null && ["Class", rec.classs],
    idKey && rec[idKey] && [role === "student" ? "Student ID" : "Teacher ID", rec[idKey]],
    rec.teacherName && ["Class teacher", rec.teacherName],
    rec.schoolName && ["School", rec.schoolName],
    ...extra,
  ].filter(Boolean);
  return `
    <article class="idcard" style="--role:${meta.color}">
      <div class="idcard-top"><span class="slot" aria-hidden="true"></span><span>${esc(meta.label)}</span></div>
      <div class="idcard-body">
        <div class="avatar" aria-hidden="true">${esc(initials(rec.name || rec.email))}</div>
        <h3>${esc(rec.name || rec.email || "Unnamed")}</h3>
        <dl>${rows.map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("")}</dl>
        ${actions ? `<div class="idcard-actions">${actions}</div>` : ""}
      </div>
    </article>`;
}

const emptyState = (title, text) => `<div class="empty"><strong>${esc(title)}</strong><p>${esc(text)}</p></div>`;
