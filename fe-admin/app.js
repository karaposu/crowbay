// filepath: fe-admin/app.js
// Crowdjump — Operator's Seat (staff dashboard). Vanilla JS, no build step.
// A sibling of fe/ (the member client): it REUSES fe/app.js's api() fetch
// wrapper + /auth/refresh retry + localStorage token plumbing, but diverges on
// audience (staff, not members): login + /auth/me capability gating (NO public
// register), and an ops-console shell instead of the chat UI.
//
// This is the build-stack scaffold (pre-build item 2): login -> /auth/me ->
// a capability-gated shell. The Board / Inbox panes are the v1 build (route R4)
// that plugs into #content. Design: fe/devdocs/dashboard_ascii_design.md +
// devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/finding.md.

"use strict";

const API_BASE = localStorage.getItem("cj_api") || "http://localhost:8000";

const state = {
  access: localStorage.getItem("cj_access"),
  refresh: localStorage.getItem("cj_refresh"),
  me: null,
  section: null,
};

const $ = (id) => document.getElementById(id);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

// --- API client (mirror of fe/app.js's api()) -------------------------------

async function api(path, { method = "GET", body, raw = false } = {}) {
  const doFetch = () =>
    fetch(API_BASE + path, {
      method,
      headers: {
        "Content-Type": "application/json",
        ...(state.access ? { Authorization: `Bearer ${state.access}` } : {}),
      },
      body: body === undefined ? undefined : JSON.stringify(body),
    });

  let resp;
  try {
    resp = await doFetch();
    if (resp.status === 401 && state.refresh && path !== "/auth/refresh") {
      const ok = await tryRefresh();
      if (!ok) { logout(); throw { status: 401, detail: "Session expired — log in again" }; }
      resp = await doFetch();
    }
  } catch (e) {
    if (e && e.status) throw e;
    throw { status: 0, detail: "backend unreachable — is the API running on " + API_BASE + "?" };
  }

  if (!resp.ok) {
    let detail = resp.statusText;
    try {
      const d = (await resp.json()).detail;
      detail = Array.isArray(d)
        ? d.map((e) => `${(e.loc || []).filter((x) => x !== "body").join(".")}: ${e.msg}`).join("; ")
        : String(d);
    } catch (_) { /* keep statusText */ }
    throw { status: resp.status, detail };
  }
  return raw ? resp : resp.json();
}

async function tryRefresh() {
  try {
    const r = await fetch(API_BASE + "/auth/refresh", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ refresh_token: state.refresh }),
    });
    if (!r.ok) return false;
    setTokens(await r.json());
    return true;
  } catch (_) {
    return false;
  }
}

function setTokens(pair) {
  state.access = pair.access_token;
  state.refresh = pair.refresh_token;
  localStorage.setItem("cj_access", state.access);
  localStorage.setItem("cj_refresh", state.refresh);
}

function toast(text) {
  const t = document.createElement("div");
  t.className = "toast";
  t.textContent = text;
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 4000);
}

// --- auth (login only — staff are invited, never self-registered) -----------

async function login() {
  const email = $("email").value.trim();
  const password = $("password").value;
  $("login-error").textContent = "";
  try {
    setTokens(await api("/auth/login", { method: "POST", body: { email, password } }));
    await afterAuth();
  } catch (e) {
    $("login-error").textContent = e.detail;
  }
}

function logout() {
  localStorage.removeItem("cj_access");
  localStorage.removeItem("cj_refresh");
  state.access = state.refresh = state.me = null;
  $("app").classList.add("hidden");
  $("noaccess").classList.add("hidden");
  $("login").classList.remove("hidden");
}

async function afterAuth() {
  let me;
  try {
    me = await api("/auth/me");
  } catch (e) {
    $("login-error").textContent = e.detail;
    return;
  }
  state.me = me;
  $("login").classList.add("hidden");

  // No-access state: a logged-in user without the baseline capability is not
  // staff. Show "no access", not a blank console (pre-build item 5).
  if (!can("view_dashboard")) {
    $("app").classList.add("hidden");
    $("noaccess").classList.remove("hidden");
    return;
  }
  $("noaccess").classList.add("hidden");
  renderShell();
}

// --- capability gating (the UI reads /auth/me capabilities, not roles) ------

function can(cap) {
  return !!state.me && Array.isArray(state.me.capabilities) && state.me.capabilities.includes(cap);
}

// The FULL sidebar IA (per the founder's decision — keep every section, even
// where the backend isn't built yet; those render a "backend pending" placeholder
// and wire in when the endpoint lands). Each section gates on a capability; the
// founder (admin) holds all → sees everything. `bind` = the endpoint a real pane
// uses; `pending` = the missing backend (placeholder until it lands).
const NAV = [
  { group: null,       items: [
    { key: "board", label: "Board", cap: "view_dashboard", bind: "GET /admin/overview" },
    { key: "inbox", label: "Inbox", cap: "view_dashboard", bind: "the 3 /admin/worklist/* fetches" },
  ] },
  { group: "ENTITIES", items: [
    { key: "users", label: "Users", cap: "view_dashboard",
      bind: "GET /admin/users (list) → GET /admin/users/{id} (detail)" },
    { key: "tasks", label: "Tasks", cap: "view_dashboard",
      bind: "GET /admin/tasks (list) → GET /admin/tasks/{id} (detail)" },
  ] },
  { group: "PLATFORM", items: [
    { key: "money", label: "Money / Treasury", cap: "add_funds", bind: "GET /admin/overview + POST /wallet/faucet" },
    { key: "staff", label: "Staff & Roles", cap: "view_dashboard",
      pending: "no invite/role endpoint yet (will gate on invite_staff once built)" },
  ] },
];

// The Inbox lanes (typed) and the capability each needs. Disputes is kept but
// pending (no dispute entity/endpoint yet — it'll gate on resolve_dispute later).
const INBOX_LANES = [
  { key: "verdicts",    label: "Verdicts",    cap: "verify_proof" },
  { key: "extractions", label: "Extractions", cap: "extract_attribute" },
  { key: "releases",    label: "Releases",    cap: "release_payment" },
  { key: "disputes",    label: "Disputes",    cap: "view_dashboard", pending: true },
];

function renderShell() {
  $("app").classList.remove("hidden");
  const me = state.me;
  $("who").textContent = me.email || `#${me.id}`;
  // No `role` on /auth/me yet (pre-build item 12) — derive a label from caps.
  $("rolechip").textContent = me.is_operator
    ? (can("add_funds") && can("verify_proof") ? "admin" : "staff")
    : "—";

  // sidebar — only the sections the session has the capability for
  const sb = $("sidebar");
  sb.innerHTML = "";
  for (const grp of NAV) {
    const visible = grp.items.filter((it) => can(it.cap));
    if (!visible.length) continue;
    if (grp.group) {
      const h = document.createElement("div");
      h.className = "group";
      h.textContent = grp.group;
      sb.appendChild(h);
    }
    for (const it of visible) {
      const b = document.createElement("button");
      b.className = "nav";
      b.dataset.section = it.key;
      b.textContent = it.label;
      b.onclick = () => selectSection(it.key);
      sb.appendChild(b);
    }
  }
  // land on the first visible section
  selectSection(state.section && sb.querySelector(`[data-section="${state.section}"]`)
    ? state.section
    : (sb.querySelector(".nav") || {}).dataset?.section || "board");
}

function selectSection(key) {
  state.section = key;
  document.querySelectorAll("#sidebar .nav").forEach((n) =>
    n.classList.toggle("active", n.dataset.section === key));
  if (key === "inbox") return renderInbox();
  if (key === "tasks") return renderTasks();
  if (key === "users") return renderUsers();
  if (key === "money") return renderMoney();

  const item = NAV.flatMap((g) => g.items).find((i) => i.key === key) || { label: key };
  const body = item.pending
    // a section whose backend isn't built yet — the surface is here, ready to wire.
    ? `<div class="stub"><b>${item.label}</b> — <span style="color:var(--warn)">backend pending</span>.
        The dashboard surface is in place; it wires in when the backend lands
        (${esc(item.pending)}).</div>`
    // a real section the v1 build (route R4) renders over an existing endpoint.
    : `<div class="stub"><b>${item.label}</b> — scaffold. The v1 build (route R4) renders this over:
        <code>${esc(item.bind || "")}</code>.</div>`;
  $("content").innerHTML =
    `<h2>${item.label}</h2><div class="crumb">Operator's Seat · ${key}</div>` + body;
}

// The Inbox — the unified worklist. The full triage index over the three typed
// /admin/worklist/* fetches is the v1 build (route R4); here we render the lane
// gating + a LIVE preview of the next verdict, which exercises the recording
// player end-to-end (auth'd fetch-to-blob → seekable; proof_id=null handled).
async function renderInbox() {
  const c = $("content");
  const lanes = INBOX_LANES.map((l) =>
    l.pending
      ? `<span class="lane off">${l.label} · soon</span>`
      : `<span class="lane ${can(l.cap) ? "" : "off"}">${l.label}${can(l.cap) ? "" : " ✕"}</span>`
  ).join("");
  c.innerHTML =
    `<h2>Inbox</h2><div class="crumb">Operator's Seat · inbox</div>` +
    `<div class="stub"><b>Inbox</b> — the unified worklist (the full triage index is the v1 build / route R4).
      Your lanes:<div class="lanes">${lanes}</div></div>`;

  if (!can("verify_proof")) return;
  const q = document.createElement("div");
  q.className = "verdict-prev";
  q.innerHTML = `<div class="meta">loading the verdict queue…</div>`;
  c.appendChild(q);
  renderVerdictQueueInto(q, 1);
}

// The verdict pane's recording player. Handles proof_id=null — a SUBMITTED jump
// with no recording (pre-build item 4): show the no-recording state, never a
// broken <video>.
function recordingPane(row) {
  if (!row || row.proof_id == null) {
    return `<div class="norec">No recording attached — this jump was submitted without one. Rule on the criterion only.</div>`;
  }
  return `<video id="rec-player" class="player" controls preload="metadata"></video>`;
}

// Load the recording into the player. The endpoint is Bearer-auth'd, so a bare
// <video src> can't load it (no Authorization header). Fetch the bytes with the
// token via api() into a Blob, then a blob: URL — which is FULLY SEEKABLE in
// every browser (Safari included) with NO HTTP range needed (the bytes are local
// + complete). This is why the backend range handler is unnecessary at the 20MB
// cap (pre-build item 3, corrected).
async function loadRecording(row) {
  const el = document.getElementById("rec-player");
  if (!el) return;
  try {
    const resp = await api(`/admin/worklist/verdicts/${row.jump_id}/recording`, { raw: true });
    if (el._url) URL.revokeObjectURL(el._url);
    el._url = URL.createObjectURL(await resp.blob());
    el.src = el._url;
  } catch (e) {
    const d = document.createElement("div");
    d.className = "norec";
    d.textContent = e.detail || "couldn't load the recording";
    el.replaceWith(d);
  }
}

// --- the verdict console (the operator's money-moving surface) ---------------
// Screen 1 = the queue (SUBMITTED jumps awaiting a ruling); click a row → Screen 2
// = the 2-pane detail (watch the recording, approve/reject). A verdict SETTLES
// EXACTLY ONCE — verified pays the Jumper net of commission, rejected refunds the
// Launcher — and is irreversible, so every ruling is confirmed before the POST.
// Screen 2 reuses evidenceRulingView (config: no attribute fields; two actions).

async function renderVerdictQueueInto(container, page = 1) {
  let data;
  try {
    data = await api(`/admin/worklist/verdicts?page=${page}&size=${PAGE_SIZE}`);
  } catch (e) {
    container.innerHTML = `<div class="norec">${esc(e.detail || "couldn't load the verdict queue")}</div>`;
    return;
  }
  const items = data.items || [];
  if (!items.length) {
    container.innerHTML = `<div class="meta">✓ no verdicts waiting — inbox zero</div>`;
    return;
  }
  const rows = items.map((r, i) => {
    const d = r.task_desc || "";
    return `<tr class="clickable" data-idx="${i}">
      <td class="muted">#${r.jump_id}</td>
      <td>${esc(d.slice(0, 50))}${d.length > 50 ? "…" : ""}</td>
      <td class="muted">#${r.jumper_id}</td>
      <td class="num">${esc(r.you_earn)}</td>
      <td>${r.proof_id != null ? `<span class="pill ok">▶ recording</span>` : `<span class="pill warn">no recording</span>`}</td>
      <td class="muted">${fmtDate(r.submitted_at)}</td>
    </tr>`;
  }).join("");
  container.innerHTML =
    `<div class="meta">${data.total} verdict${data.total === 1 ? "" : "s"} waiting — click one to watch + rule it.</div>` +
    tableHTML(`<th>Jump</th><th>Task</th><th>Jumper</th><th class="num">Earn</th><th>Proof</th><th>Submitted</th>`, rows);
  container.querySelectorAll("tr.clickable").forEach((tr) =>
    (tr.onclick = () => renderVerdictDetail(items[+tr.dataset.idx], { items, idx: +tr.dataset.idx })));
  container.appendChild(pagerEl(page, data.total || 0, (p) => renderVerdictQueueInto(container, p)));
}

function renderVerdictDetail(row, ctx) {
  const c = $("content");
  c.innerHTML =
    `<h2>Verdict · jump #${esc(row.jump_id)}</h2>
     <div class="crumb">Operator's Seat · inbox · verdict</div><div id="v"></div>`;
  const earn = row.you_earn;
  // A verdict moves money + settles exactly once → confirm before the POST.
  const rule = async (outcome, confirmMsg) => {
    if (!window.confirm(confirmMsg)) return;
    await api(`/tasks/${row.task_id}/jumps/${row.jump_id}/verdict`, {
      method: "POST", body: { outcome },
    });
    toast(outcome === "verified" ? `approved — Jumper paid ${esc(earn)}` : "rejected — Launcher refunded");
    advanceVerdict(ctx);
  };
  evidenceRulingView($("v"), {
    backLabel: "‹ back to inbox",
    onBack: () => renderInbox(),
    heading: `<div class="hint">jump #${esc(row.jump_id)} · task #${esc(row.task_id)} · "${esc(row.task_desc)}"`
      + ` · jumper #${esc(row.jumper_id)} · earn ${esc(earn)} · submitted ${fmtDate(row.submitted_at)}`
      + `${row.proof_id == null ? ` · <span style="color:var(--warn)">no recording — rule on the criterion</span>` : ""}</div>`,
    panelTitle: "Rule the proof",
    fields: [],
    checks: [],
    evidence: row.proof_id != null
      ? { kind: "video", src: async () => (await api(`/admin/worklist/verdicts/${row.jump_id}/recording`, { raw: true })).blob() }
      : { kind: "video" },  // no src → the component shows the no-evidence state
    actions: [
      { label: `✓ Approve — pay ${earn}`, cls: "save", run: () =>
        rule("verified", `Approve jump #${row.jump_id}?\n\nThis pays the Jumper ${earn} points now and settles immediately — it cannot be undone.`) },
      { label: "✕ Reject — refund", cls: "reject", run: () =>
        rule("rejected", `Reject jump #${row.jump_id}?\n\nThis refunds the Launcher and cannot be undone.`) },
    ],
  });
}

// After a ruling, advance to the next queued verdict; when the loaded page is
// exhausted, return to the inbox (which re-fetches the queue fresh).
function advanceVerdict(ctx) {
  const next = ctx && ctx.items ? ctx.items[ctx.idx + 1] : null;
  if (next) return renderVerdictDetail(next, { items: ctx.items, idx: ctx.idx + 1 });
  return renderInbox();
}

// --- the Money / Treasury pane: the points faucet (the pilot's money-in) -----
// An operator grants POINTS to a user by id (find the id in the Users pane). This
// is the test-currency deposit; real crypto enters via the TON rail later.
async function renderMoney() {
  const c = $("content");
  c.innerHTML =
    `<h2>Money / Treasury</h2><div class="crumb">Operator's Seat · money</div>
     <div class="moneyform">
       <div class="ttl">Grant points (the faucet)</div>
       <label>user id</label>
       <input id="f-uid" type="text" inputmode="numeric" placeholder="e.g. 5 — find it in the Users pane">
       <label>amount (POINTS)</label>
       <input id="f-amt" type="text" inputmode="decimal" placeholder="e.g. 100">
       <button class="btn-ghost" id="f-grant" style="margin-top:14px">＋ Grant points</button>
       <div class="hint" id="f-msg"></div>
     </div>
     <div class="hint" style="margin-top:14px">Points are the throwaway test currency for the pilot — the user
       receives a deposit they can spend funding tasks. Real crypto enters via the TON rail later.</div>`;
  $("f-grant").onclick = async () => {
    const uid = parseInt(($("f-uid").value || "").trim(), 10);
    const amount = ($("f-amt").value || "").trim();
    const msg = $("f-msg");
    msg.textContent = "";
    if (!uid || !amount) { msg.textContent = "enter a user id and an amount"; return; }
    try {
      const r = await api("/wallet/faucet", { method: "POST", body: { user_id: uid, amount } });
      msg.innerHTML = `<span style="color:var(--ok)">✓ granted — user #${uid} balance is now ${esc(r.balance)} ${esc(r.coin)}</span>`;
      toast(`granted ${esc(amount)} points to #${uid}`);
    } catch (e) {
      msg.textContent = e.detail || "grant failed";
    }
  };
}

// --- read-view panes: Tasks + user-detail (the per-card frontend tail) -------
// Live lists + detail drill-downs over the read-view backends
// (GET /admin/tasks[/{id}], GET /admin/users/{id}). The encrypted KYC bytes are
// never served — the user detail's verifications/attributes are metadata only.

const PAGE_SIZE = 25;

const fmtDate = (s) => {
  if (!s) return "—";
  const d = new Date(s);
  return isNaN(d.getTime()) ? "—" : d.toLocaleString();
};
const fmtDay = (s) => {
  if (!s) return "—";
  const d = new Date(s);
  return isNaN(d.getTime()) ? "—" : d.toLocaleDateString();
};
const dash = (v) => (v === null || v === undefined || v === "" ? "—" : v);

// A status/outcome badge, colored by terminal-ness.
function pill(s) {
  const v = String(s ?? "");
  const cls = {
    verified: "ok", completed: "ok", payout: "ok",
    rejected: "danger", cancelled: "danger", forfeited: "danger", failed: "danger",
    submitted: "warn", pending: "warn", disputed: "warn", refund: "warn",
  }[v] || "";
  return `<span class="pill ${cls}">${esc(v || "—")}</span>`;
}

// prev/next pager; `go(newPage)` re-renders the list at that page.
function pagerEl(page, total, go) {
  const pages = Math.max(1, Math.ceil(total / PAGE_SIZE));
  const el = document.createElement("div");
  el.className = "pager";
  const prev = document.createElement("button");
  prev.textContent = "‹ prev"; prev.disabled = page <= 1;
  prev.onclick = () => go(page - 1);
  const ind = document.createElement("span");
  ind.textContent = `page ${page} / ${pages} · ${total} total`;
  const next = document.createElement("button");
  next.textContent = "next ›"; next.disabled = page >= pages;
  next.onclick = () => go(page + 1);
  el.append(prev, ind, next);
  return el;
}

const kv = (k, v) => `<div><div class="k">${k}</div>${v}</div>`;
const tableHTML = (heads, bodyRows, empty) =>
  bodyRows
    ? `<table class="tbl"><thead><tr>${heads}</tr></thead><tbody>${bodyRows}</tbody></table>`
    : `<div class="empty">${empty}</div>`;

// --- Tasks ---

async function renderTasks(page = 1) {
  const c = $("content");
  c.innerHTML = `<h2>Tasks</h2><div class="crumb">Operator's Seat · tasks</div><div id="list">loading…</div>`;
  let data;
  try {
    data = await api(`/admin/tasks?page=${page}&size=${PAGE_SIZE}`);
  } catch (e) {
    $("list").innerHTML = `<div class="norec">${esc(e.detail || "couldn't load tasks")}</div>`;
    return;
  }
  const items = data.items || [];
  const list = $("list");
  if (!items.length) { list.innerHTML = `<div class="empty">no tasks yet</div>`; return; }
  const rows = items.map((t) => {
    const d = t.desc || "";
    return `<tr class="clickable" data-id="${t.id}">
      <td class="muted">#${t.id}</td>
      <td>${esc(d.slice(0, 60))}${d.length > 60 ? "…" : ""}</td>
      <td>${pill(t.status)}</td>
      <td class="muted">${esc(dash(t.category))}</td>
      <td class="num">${esc(t.you_earn)}</td>
      <td class="num">${t.jumps_count}/${t.num_jumpers}</td>
      <td class="muted">${esc(t.owner_handle || t.owner_email || "#" + t.owner_id)}</td>
      <td class="muted">${fmtDay(t.created_at)}</td>
    </tr>`;
  }).join("");
  list.innerHTML = tableHTML(
    `<th>ID</th><th>Description</th><th>Status</th><th>Category</th>
     <th class="num">Earn</th><th class="num">Slots</th><th>Owner</th><th>Created</th>`,
    rows);
  list.querySelectorAll("tr.clickable").forEach((tr) =>
    (tr.onclick = () => renderTaskDetail(tr.dataset.id)));
  list.appendChild(pagerEl(page, data.total || 0, renderTasks));
}

async function renderTaskDetail(id) {
  const c = $("content");
  c.innerHTML = `<h2>Task #${esc(id)}</h2><div class="crumb">Operator's Seat · tasks · detail</div><div id="d">loading…</div>`;
  let t;
  try {
    t = await api(`/admin/tasks/${id}`);
  } catch (e) {
    $("d").innerHTML = `<div class="norec">${esc(e.detail || "couldn't load task")}</div>`;
    return;
  }
  const jumps = t.jumps || [];
  const setts = t.settlements || [];
  const jumpRows = jumps.map((j) => `<tr>
    <td class="muted">#${j.jump_id}</td><td class="muted">#${j.jumper_id}</td>
    <td>${pill(j.status)}</td><td class="muted">${fmtDate(j.created_at)}</td>
    <td class="muted">${fmtDate(j.submitted_at)}</td><td class="muted">${fmtDate(j.resolved_at)}</td>
  </tr>`).join("");
  const settRows = setts.map((s) => `<tr>
    <td class="muted">#${s.jump_id}</td><td>${pill(s.outcome)}</td><td class="muted">${fmtDate(s.created_at)}</td>
  </tr>`).join("");
  $("d").innerHTML =
    `<button class="back" id="back">‹ back to tasks</button>
     <div class="detail">
       <div class="hdr"><h3>${esc(t.desc || "")}</h3>${pill(t.status)}</div>
       <div class="kv">
         ${kv("Owner", esc(t.owner_handle || t.owner_email || "#" + t.owner_id))}
         ${kv("Category", esc(dash(t.category)))}
         ${kv("Total budget", esc(t.total_budget))}
         ${kv("You earn", esc(t.you_earn))}
         ${kv("Jumpers", esc(t.num_jumpers))}
         ${kv("Commission", esc(dash(t.commission_rate)))}
         ${kv("Auto-release", t.auto_release ? "yes" : "no (held)")}
         ${kv("Created", fmtDate(t.created_at))}
         ${kv("Submission deadline", fmtDate(t.submission_deadline))}
       </div>
       <div class="sec-title">Jumps (${jumps.length})</div>
       ${tableHTML(`<th>Jump</th><th>Jumper</th><th>Status</th><th>Created</th><th>Submitted</th><th>Resolved</th>`, jumpRows, "no jumps")}
       <div class="sec-title">Settlements (${setts.length})</div>
       ${tableHTML(`<th>Jump</th><th>Outcome</th><th>When</th>`, settRows, "no settlements yet")}
       <div class="hint">Settlements show outcome + timing; the amounts live in the payment ledger.</div>
     </div>`;
  $("back").onclick = () => renderTasks();
}

// --- Users ---

async function renderUsers(page = 1) {
  const c = $("content");
  c.innerHTML = `<h2>Users</h2><div class="crumb">Operator's Seat · users</div><div id="list">loading…</div>`;
  let data;
  try {
    data = await api(`/admin/users?page=${page}&size=${PAGE_SIZE}`);
  } catch (e) {
    $("list").innerHTML = `<div class="norec">${esc(e.detail || "couldn't load users")}</div>`;
    return;
  }
  const items = data.items || [];
  const list = $("list");
  if (!items.length) { list.innerHTML = `<div class="empty">no users</div>`; return; }
  const rows = items.map((u) => `<tr class="clickable" data-id="${u.id}">
    <td class="muted">#${u.id}</td>
    <td>${esc(dash(u.email))}</td>
    <td class="muted">${esc(u.name || u.telegram_handle || "—")}</td>
    <td>${u.role ? `<span class="pill accent">${esc(u.role)}</span>` : `<span class="muted">member</span>`}</td>
    <td class="num">${esc(u.balance)}</td>
    <td class="num">${esc(u.earned)}</td>
    <td class="num">${u.tasks_done}</td>
    <td class="num">${u.tasks_launched}</td>
    <td class="muted">${fmtDay(u.created_at)}</td>
  </tr>`).join("");
  list.innerHTML = tableHTML(
    `<th>ID</th><th>Email</th><th>Name</th><th>Role</th>
     <th class="num">Balance</th><th class="num">Earned</th><th class="num">Done</th><th class="num">Launched</th><th>Joined</th>`,
    rows);
  list.querySelectorAll("tr.clickable").forEach((tr) =>
    (tr.onclick = () => renderUserDetail(tr.dataset.id)));
  list.appendChild(pagerEl(page, data.total || 0, renderUsers));
}

async function renderUserDetail(id) {
  const c = $("content");
  c.innerHTML = `<h2>User #${esc(id)}</h2><div class="crumb">Operator's Seat · users · detail</div><div id="d">loading…</div>`;
  let u;
  try {
    u = await api(`/admin/users/${id}`);
  } catch (e) {
    $("d").innerHTML = `<div class="norec">${esc(e.detail || "couldn't load user")}</div>`;
    return;
  }
  const jumps = u.jumps || [], pays = u.payments || [], vfys = u.verifications || [], attrs = u.attributes || [];
  const jumpRows = jumps.map((j) => `<tr>
    <td class="muted">#${j.jump_id}</td><td class="muted">#${j.task_id}</td>
    <td>${esc((j.task_desc || "").slice(0, 50))}</td><td>${pill(j.status)}</td>
    <td class="muted">${fmtDay(j.created_at)}</td>
  </tr>`).join("");
  const payRows = pays.map((p) => `<tr>
    <td>${pill(p.payment_type)}</td><td class="num">${esc(p.amount)}</td>
    <td class="muted">${esc(p.coin_ticker)}</td><td>${pill(p.status)}</td>
    <td class="muted">${p.task_id ? "#" + p.task_id : "—"}</td><td class="muted">${fmtDay(p.created_at)}</td>
  </tr>`).join("");
  const vfyRows = vfys.map((v) => `<tr>
    <td>${esc(dash(v.verification_name))}</td><td>${pill(v.status)}</td><td class="muted">${fmtDate(v.completed_at)}</td>
  </tr>`).join("");
  const attrRows = attrs.map((a) => `<tr>
    <td class="muted">${esc(a.field_name)}</td><td>${esc(a.field_value)}</td>
    <td class="num muted">${a.confidence_score == null ? "—" : esc(a.confidence_score)}</td>
  </tr>`).join("");
  $("d").innerHTML =
    `<button class="back" id="back">‹ back to users</button>
     <div class="detail">
       <div class="hdr"><h3>${esc(u.email || u.name || "user #" + u.id)}</h3>
         ${u.role ? `<span class="pill accent">${esc(u.role)}</span>` : `<span class="pill">member</span>`}</div>
       <div class="kv">
         ${kv("Email", esc(dash(u.email)))}
         ${kv("Name", esc(dash(u.name)))}
         ${kv("Telegram", esc(dash(u.telegram_handle)))}
         ${kv("Balance", esc(u.balance))}
         ${kv("Earned", esc(u.earned))}
         ${kv("Tasks done", esc(u.tasks_done))}
         ${kv("Tasks launched", esc(u.tasks_launched))}
         ${kv("Joined", fmtDate(u.created_at))}
       </div>
       <div class="sec-title">Jumps (${jumps.length})</div>
       ${tableHTML(`<th>Jump</th><th>Task</th><th>Desc</th><th>Status</th><th>Created</th>`, jumpRows, "no jumps")}
       <div class="sec-title">Payments (${pays.length})</div>
       ${tableHTML(`<th>Type</th><th class="num">Amount</th><th>Coin</th><th>Status</th><th>Task</th><th>When</th>`, payRows, "no ledger rows")}
       <div class="sec-title">Verifications (${vfys.length})</div>
       ${tableHTML(`<th>Verification</th><th>Status</th><th>Completed</th>`, vfyRows, "none")}
       <div class="sec-title">Attributes (${attrs.length})</div>
       ${tableHTML(`<th>Field</th><th>Value</th><th class="num">Confidence</th>`, attrRows, "none")}
       ${can("extract_attribute") ? `<button class="btn-ghost" id="open-extract">▣ Open extraction workspace →</button>` : ""}
       <div class="hint">This pane is metadata only. ${can("extract_attribute")
          ? "The extraction workspace serves the decrypted proof bytes for review (gated + audited)."
          : "The encrypted KYC proof bytes are served only on the gated extraction workspace."}</div>
     </div>`;
  $("back").onclick = () => renderUsers();
  const ex = $("open-extract");
  if (ex) ex.onclick = () => openExtraction(u.id);
}

// --- the evidence-ruling component (R2 — the reusable operator-ruling primitive) ---
// Watch evidence on the left, act on the right, advance to next. ONE component, two
// configs: extract-attribute (built here) and, later, task-verdict (rule_jump). cfg:
//   evidence: { kind:'image'|'video', src: async () => Blob }   the bytes to show
//   fields:   [{ key, value }]                                  editor inputs
//   checks:   [{ key, label, checked }]                         e.g. identity-confirm
//   actions:  [{ label, cls, disabled?, title?, run(values,checks) }]
//   thumbs:   [{ label, active, onClick }]   heading / panelTitle / backLabel / onBack

function evidenceRulingView(host, cfg) {
  host.innerHTML =
    `<button class="back" id="ev-back">${esc(cfg.backLabel || "‹ back")}</button>
     ${cfg.heading || ""}
     <div class="ev">
       <div>
         <div class="evidence" id="ev-evidence"><div class="hint">loading…</div></div>
         <div class="thumbs" id="ev-thumbs"></div>
       </div>
       <div class="panel">
         <h4>${esc(cfg.panelTitle || "Action")}</h4>
         <div id="ev-fields"></div>
         <div id="ev-checks"></div>
         <div class="acts" id="ev-acts"></div>
         <div class="hint" id="ev-msg"></div>
       </div>
     </div>`;
  if (cfg.onBack) $("ev-back").onclick = cfg.onBack;

  const fwrap = $("ev-fields");
  (cfg.fields || []).forEach((f) => {
    const d = document.createElement("div");
    d.className = "field";
    d.innerHTML = `<label>${esc(f.key)}</label><input type="text" data-key="${esc(f.key)}" value="${esc(f.value || "")}">`;
    fwrap.appendChild(d);
  });
  if (!(cfg.fields || []).length) {
    fwrap.innerHTML = `<div class="hint">No attribute keys to fill from the uploaded proofs.</div>`;
  }

  const cwrap = $("ev-checks");
  (cfg.checks || []).forEach((c) => {
    const l = document.createElement("label");
    l.className = "chk";
    l.innerHTML = `<input type="checkbox" data-check="${esc(c.key)}" ${c.checked ? "checked" : ""}> ${esc(c.label)}`;
    cwrap.appendChild(l);
  });

  const collect = () => {
    const values = {};
    host.querySelectorAll("#ev-fields input[data-key]").forEach((i) => {
      if (i.value.trim()) values[i.dataset.key] = i.value.trim();
    });
    const checks = {};
    host.querySelectorAll("#ev-checks input[data-check]").forEach((i) => { checks[i.dataset.check] = i.checked; });
    return { values, checks };
  };

  const awrap = $("ev-acts");
  (cfg.actions || []).forEach((a) => {
    const b = document.createElement("button");
    b.className = a.cls || "save";
    b.textContent = a.label;
    if (a.disabled) { b.disabled = true; if (a.title) b.title = a.title; }
    b.onclick = async () => {
      const { values, checks } = collect();
      $("ev-msg").textContent = "";
      try { await a.run(values, checks); }
      catch (e) { $("ev-msg").textContent = e.detail || "action failed"; }
    };
    awrap.appendChild(b);
  });

  const tw = $("ev-thumbs");
  (cfg.thumbs || []).forEach((th) => {
    const d = document.createElement("div");
    d.className = "thumb" + (th.active ? " active" : "");
    d.textContent = th.label;
    d.onclick = th.onClick;
    tw.appendChild(d);
  });

  (async () => {
    const ev = $("ev-evidence");
    if (!cfg.evidence || !cfg.evidence.src) { ev.innerHTML = `<div class="norec">no evidence</div>`; return; }
    try {
      const url = URL.createObjectURL(await cfg.evidence.src());
      ev.innerHTML = cfg.evidence.kind === "video"
        ? `<video class="player" controls preload="metadata" src="${url}"></video>`
        : `<img src="${url}" alt="proof">`;
    } catch (e) {
      ev.innerHTML = `<div class="norec">${esc(e.detail || "couldn't load the proof")}</div>`;
    }
  })();
}

// --- the extraction screens: card-list (navigation) + 2-pane detail (work) ------
// Screen 1 = per-verification cards with proof thumbnails (the operator's overview);
// click a proof → Screen 2 = the evidence-ruling component (watch + fill + act).
// Save is per-user (verify_user consumes ALL uploaded proofs together), so the detail
// editor offers the UNION of attribute keys and one save records everything.

async function openExtraction(userId) {
  const c = $("content");
  c.innerHTML = `<h2>Extraction · user #${esc(userId)}</h2><div class="crumb">Operator's Seat · users · extraction</div><div id="x">loading…</div>`;
  let view;
  try { view = await api(`/admin/users/${userId}/extraction`); }
  catch (e) { $("x").innerHTML = `<div class="norec">${esc(e.detail || "couldn't load extraction")}</div>`; return; }
  renderExtractionCards(userId, view);
}

// Screen 1 — the per-verification card list (each card: the verification + its
// satisfying proofs as clickable thumbnails + the derived task-bond).
function renderExtractionCards(userId, view) {
  const c = $("content");
  const proofs = view.proofs || [];
  const idxOf = {};
  proofs.forEach((p, i) => { idxOf[p.proof_id] = i; });

  if (!proofs.length) {
    c.innerHTML =
      `<h2>Extraction · user #${esc(userId)}</h2><div class="crumb">Operator's Seat · users · extraction</div>
       <button class="back" id="x-back">‹ back to user</button>
       <div class="norec">No uploaded proofs to extract. Upload is gated on the verification
        component (PROOF_UPLOAD_ENABLED + the Telegram gateway); seed one for testing with
        <code>python -m db.seed_proof --email … --proof-type government_id_photo</code>.</div>`;
    $("x-back").onclick = () => renderUserDetail(userId);
    return;
  }

  const thumb = (p) => p.proof_category === "biometric"
    ? `<div class="thumb" data-idx="${idxOf[p.proof_id]}" title="${esc(p.proof_type || "")}">▶ video</div>`
    : `<div class="thumb" data-idx="${idxOf[p.proof_id]}" data-load="${p.proof_id}" title="${esc(p.proof_type || "")}"></div>`;
  const badge = (p) => p.status === "flagged" ? ` <span class="pill warn">flagged</span>` : "";

  const cardsHtml = (view.cards || []).map((card) => {
    const cardProofs = (card.satisfying_proof_ids || []).map((pid) => proofs[idxOf[pid]]).filter(Boolean);
    return `<div class="vcard" style="min-width:240px">
      <div class="vn">${esc(card.verification_name)} <span class="muted">· ${esc(card.status)}</span></div>
      <div class="vk">fills: ${card.attribute_keys.length ? card.attribute_keys.map(esc).join(", ") : "identity-confirm"}</div>
      ${(card.required_by_tasks && card.required_by_tasks.length)
        ? `<div class="vb">required by: ${card.required_by_tasks.map((t) => `<a href="#" data-task="${t}">#${t}</a>`).join(", ")}</div>` : ""}
      <div class="thumbs">${cardProofs.map((p) => thumb(p) + badge(p)).join("") || `<span class="muted">no proof</span>`}</div>
    </div>`;
  }).join("") || `<div class="empty">no verifications satisfiable from the uploaded proofs</div>`;

  const inCard = new Set((view.cards || []).flatMap((c2) => c2.satisfying_proof_ids || []));
  const orphans = proofs.filter((p) => !inCard.has(p.proof_id));
  const orphanHtml = orphans.length
    ? `<div class="sec-title">Other uploaded proofs</div><div class="thumbs">${orphans.map(thumb).join("")}</div>` : "";

  c.innerHTML =
    `<h2>Extraction · user #${esc(userId)}</h2>
     <div class="crumb">Operator's Seat · users · extraction</div>
     <button class="back" id="x-back">‹ back to user</button>
     <div class="hint">Click a proof to watch it and fill the attributes. One save records everything (all uploaded proofs are consumed together).</div>
     <div class="vcards">${cardsHtml}</div>${orphanHtml}`;

  $("x-back").onclick = () => renderUserDetail(userId);
  c.querySelectorAll(".thumb[data-idx]").forEach((t) =>
    (t.onclick = () => renderExtractionDetail(userId, view, parseInt(t.dataset.idx, 10))));
  c.querySelectorAll(".vb a[data-task]").forEach((a) =>
    (a.onclick = (e) => { e.preventDefault(); renderTaskDetail(a.dataset.task); }));
  c.querySelectorAll(".thumb[data-load]").forEach((t) => loadThumb(t, userId, t.dataset.load));
}

async function loadThumb(el, userId, proofId) {
  try {
    const url = URL.createObjectURL(await (await api(`/admin/users/${userId}/proofs/${proofId}/bytes`, { raw: true })).blob());
    el.innerHTML = `<img src="${url}" alt="proof">`;
  } catch (_) { el.textContent = "?"; }
}

// Screen 2 — the 2-pane detail (the evidence-ruling component, config A).
function renderExtractionDetail(userId, view, idx) {
  const c = $("content");
  c.innerHTML = `<h2>Extraction · user #${esc(userId)}</h2><div class="crumb">Operator's Seat · users · extraction · detail</div><div id="x"></div>`;
  const proofs = view.proofs || [];
  const sel = proofs[Math.max(0, Math.min(idx, proofs.length - 1))];
  evidenceRulingView($("x"), {
    backLabel: "‹ back to cards",
    onBack: () => renderExtractionCards(userId, view),
    panelTitle: "Extract attributes",
    fields: (view.attribute_keys || []).map((k) => ({ key: k, value: "" })),
    checks: [{ key: "identity_confirmed", label: "identity confirmed (face matches the ID)" }],
    evidence: {
      kind: sel.proof_category === "biometric" ? "video" : "image",
      src: async () => (await api(`/admin/users/${userId}/proofs/${sel.proof_id}/bytes`, { raw: true })).blob(),
    },
    thumbs: proofs.map((p, i) => ({
      label: (p.proof_type || ("#" + p.proof_id)) + (p.proof_category === "biometric" ? " ▶" : ""),
      active: i === idx,
      onClick: () => renderExtractionDetail(userId, view, i),
    })),
    actions: [
      { label: "Save", cls: "save", run: async (values, checks) => {
        if (!Object.keys(values).length && !checks.identity_confirmed) throw { detail: "fill at least one attribute (or confirm identity) first" };
        const r = await api(`/verification/${userId}/verify`, { method: "POST",
          body: { attributes: values, identity_confirmed: !!checks.identity_confirmed } });
        toast(r.msg || "saved"); renderUserDetail(userId);
      } },
      { label: "Flag", cls: "flag", run: async () => {
        const reason = prompt("Reason to flag this user's proofs for a second review?");
        if (!reason) return;
        const r = await api(`/verification/${userId}/flag`, { method: "POST", body: { reason } });
        toast(r.msg || "flagged"); openExtraction(userId);  // non-terminal — re-fetch, show held state
      } },
      { label: "Reject", cls: "reject", run: async () => {
        const reason = prompt("Reason for rejecting this user's pending proofs?");
        if (!reason) return;
        const r = await api(`/verification/${userId}/reject`, { method: "POST", body: { reason } });
        toast(r.msg || "rejected"); renderUserDetail(userId);
      } },
      ...(proofs.some((p) => p.status === "flagged") ? [
        { label: "Return to queue", cls: "", run: async () => {
          const r = await api(`/verification/${userId}/unflag`, { method: "POST" });
          toast(r.msg || "returned"); openExtraction(userId);
        } },
      ] : []),
    ],
  });
}

// --- wire-up ----------------------------------------------------------------

$("btn-login").onclick = login;
$("password").addEventListener("keydown", (e) => { if (e.key === "Enter") login(); });
$("btn-logout").onclick = logout;
$("btn-logout-na").onclick = logout;

if (state.access) {
  afterAuth().catch(() => logout());
}
