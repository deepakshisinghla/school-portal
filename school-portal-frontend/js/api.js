/* API client + session handling */

const Session = {
  KEY: "rbac.session",
  get() { try { return JSON.parse(sessionStorage.getItem(this.KEY)); } catch { return null; } },
  set(s) { try { sessionStorage.setItem(this.KEY, JSON.stringify(s)); } catch {} },
  clear() { try { sessionStorage.removeItem(this.KEY); sessionStorage.removeItem("rbac.teacher"); } catch {} },
};

function decodeJwt(token) {
  try {
    const part = token.split(".")[1].replace(/-/g, "+").replace(/_/g, "/");
    const json = decodeURIComponent(atob(part).split("").map(c => "%" + ("00" + c.charCodeAt(0).toString(16)).slice(-2)).join(""));
    return JSON.parse(json);
  } catch { return {}; }
}

const Api = {
  base() {
    let v = "";
    try { v = localStorage.getItem("rbac.apiBase") || ""; } catch {}
    return (v || CONFIG.DEFAULT_API_BASE).replace(/\/+$/, "");
  },
  setBase(v) { try { localStorage.setItem("rbac.apiBase", v.trim()); } catch {} },

  /** Core request. Resolves to parsed JSON, rejects with Error(message) that has .status */
  async request(path, { method = "POST", body, auth = true, token, _retried = false } = {}) {
    const headers = { "Content-Type": "application/json" };
    const session = Session.get();
    const bearer = token || (auth && session ? session.access : null);
    if (bearer) headers["Authorization"] = "Bearer " + bearer;

    let res;
    try {
      res = await fetch(this.base() + path, {
        method,
        headers,
        body: method === "GET" || method === "HEAD" ? undefined : JSON.stringify(body || {}),
      });
    } catch {
      const e = new Error(`Can't reach the API at ${this.base()}. Check that the server is running and that CORS is enabled.`);
      e.status = 0; throw e;
    }

    let data = null;
    const text = await res.text();
    try { data = text ? JSON.parse(text) : null; } catch { data = { message: text.slice(0, 200) }; }

    if (res.status === 401 && auth && !_retried && session && session.refresh && !token) {
      if (await this.refresh()) return this.request(path, { method, body, auth, _retried: true });
    }

    if (!res.ok) {
      const msg = (data && (data.message || data.meassage || data.error)) || `Request failed (${res.status})`;
      const e = new Error(msg); e.status = res.status; e.data = data;
      if (res.status === 401 && auth && !token) e.sessionExpired = true;
      throw e;
    }
    return data;
  },

  /** Exchange the refresh token for a new access token. Returns true on success. */
  async refresh() {
    const s = Session.get();
    if (!s || !s.refresh) return false;
    try {
      const r = await this.request("/refreshToken", { method: "GET", auth: false, token: s.refresh });
      const access = r && (r.payload || r.access_token);
      if (!access) return false;
      Session.set({ ...s, access, claims: decodeJwt(access) });
      return true;
    } catch { return false; }
  },

  async login(role, email, password) {
    const r = await this.request(CONFIG.LOGIN_ENDPOINTS[role], { body: { email, password }, auth: false });
    if (!r || !r.access_token) throw new Error("The server did not return an access token.");
    const claims = decodeJwt(r.access_token);
    Session.set({
      role: claims.role || role,
      loginRole: role,
      email,
      access: r.access_token,
      refresh: r.refresh_token || null,
      claims,
    });
    return Session.get();
  },
};

/** The id the backend put in the token for this user */
function currentUserId() {
  const c = (Session.get() || {}).claims || {};
  return c.adminId || c.teacherId || c.studId || c.stuId || c.studentId || null;
}
