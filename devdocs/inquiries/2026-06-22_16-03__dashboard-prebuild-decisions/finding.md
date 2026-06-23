---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: what to resolve / fix / decide before building the staff dashboard

## Question

We're about to build the Crowdjump **staff dashboard** (the "Operator's Seat" — a separate web ops console for staff; the design is `fe/devdocs/dashboard_ascii_design.md`). Before moving forward, the ask was: **what should be resolved, fixed, and decided — a list of at least 10 things, each rated by how essential it is.**

## Finding Summary

- **The honest headline: the founder-only version is buildable in about a day or two, not weeks.** The backend "spine" the dashboard needs — the Board's data (`/admin/overview`), the Inbox's three queues, the recording stream, and the verify/release/extract actions — **is already built**, and the action contracts are confirmed-simple. So "before moving forwards" is a short list, not a project.

- **"Essential" isn't one number — it's *what kind of blocker* × *for whom/when*.** A flat 1-to-5 rank would lie: e.g. "a moderator can currently see the money overview" sounds like a high-priority security hole, but **there is no moderator yet** (you're the only staffer, and you're admin), so it's a *first-hire* concern, not a *build* one. The list below is therefore split into **two horizons**: things to settle **before v1**, and things that wait **until your first hire** — plus a short "someday" footnote.

- **Most of the scary-looking gaps are best resolved by *cutting* them from v1, not building them.** The Tasks page and the dispute lane have no backend and no real use yet; cutting them is correct, not a compromise.

- **The recording player needs no backend change (corrected during the build).** The inquiry first called for an HTTP range handler so the video could seek. But implementing it revealed the recording endpoint is **token-authenticated**, so a native `<video src>` can't load it at all (it can't send the auth header) — the player must **fetch the bytes with the token into a Blob**, and a blob URL is **fully seekable in every browser (Safari included) with no range support needed**. So the range handler is unnecessary at the 20 MB cap; it's only worth adding later if we add query-param auth for native streaming of large files. *(See the `## Update` note below.)*

- **Everything about *multiple staff* — invites, role-based gating — is one deferred trigger (your first hire), and it bolts on with zero rework** because the dashboard reads capabilities from `/auth/me` (the shim already built). So deferring it costs nothing later.

- **The list has 19 real items** across the two horizons — well past the "at least 10" — and it's honest, not padded.

## Update (built — items 1-6 of the before-v1 gate)

Done after this finding concluded:

- **Item 1 (CORS) — built.** Added `http://localhost:5174` (the dashboard origin) to `CORS_ORIGINS` in `src/config.py`.
- **Item 2 (build-stack) — built.** Created `fe-admin/` (`index.html` + `app.js`) — a vanilla-JS sibling of `fe/`, reusing its `api()` fetch wrapper + `/auth/refresh` retry + `localStorage` token plumbing. Login (no register) → `GET /auth/me` → a capability-gated shell (sidebar sections + Inbox lanes render from `/auth/me` capabilities).
- **Item 3 (recording seek) — CORRECTED + built as fetch-to-blob.** The range handler turned out to be the wrong fix: the recording endpoint is token-authenticated, so a native `<video src>` can't load it (no auth header). The player instead fetches the bytes with the token via `api()` into a **Blob**; a blob URL is fully seekable in every browser (Safari included) with **no range support needed**. No backend change. *(Graduation: if large-file native streaming is ever wanted, add query-param token auth + a range handler then.)*
- **Item 4 (no-recording state) — built.** `recordingPane(row)` shows "No recording attached — rule on the criterion only" when `proof_id` is null, never a broken player.
- **Item 5 (no-access state) — built.** A logged-in user without `view_dashboard` capability gets the "No staff access" screen, not a blank console.
- **Item 6 (action contracts) — confirmed** (this loop): verdict `{outcome}`, verify `{attributes, identity_confirmed}`, release no-body.

So the entire before-v1 gate (items 1-6) is resolved, and a live verdict-player preview is wired into the Inbox — demonstrating the seekable, authed, null-handled player end-to-end. What remains is the **scope-cut decisions (items 7-12)** and the **v1 build (route R4)** — the real Board / Inbox / Users / Money panes plugging into the `fe-admin/` content area.

## Finding

A short orientation. The dashboard's job is to let staff triage the money loop in a browser: see whether the platform is healthy (the **Board**) and clear the queue of human decisions (the **Inbox** — rule on proof recordings, release payments, extract identity attributes). The key fact that makes everything below small: **the backend for all of that already exists and works for you** (you're the admin), so the dashboard is mostly *wiring an existing API*, not building new capability.

### How to read "how essential" — two horizons, a type per item

Each item carries a plain type — **build** (can't start without it) · **correctness** (the build is wrong/broken without it) · **scope** (a decide-what's-in-v1 choice) · **security/polish** (real but deferrable) — and sits under the horizon where it actually bites. This is the honest answer to "how essential": it depends on *what kind* of blocker it is and *when* it matters.

### Horizon 1 — BEFORE v1 (the real gate — about a day or two)

1. **CORS — add the dashboard's web origin to the allowed list.** *(build · trivial.)* Today the backend only allows the member client's origin; the dashboard's origin must be added (or serve it on the already-allowed `:8080`), or every API call is blocked.
2. **Decide the build stack — `fe-admin/`, a sibling of `fe/`, reusing its plumbing.** *(build · a decision, not work.)* The existing member client `fe/` is plain JavaScript with a working API client (login + token-refresh). Copy that; no framework. (Minor flag: `fe-admin/` vs `fe/admin/`; copy vs share the `api()` helper — lean copy, to stay decoupled.)
3. **Recording player — fetch-to-blob, NOT a range handler.** *(correctness · no backend change — CORRECTED, see `## Update`.)* The player must fetch the recording bytes with the auth token into a Blob (because the endpoint is token-gated and a native `<video src>` can't send the token); a blob URL is fully seekable in all browsers. So no HTTP range handler is needed at the 20 MB cap. *(The original "add a range handler" recommendation was based on the false assumption that a native `<video src>` would be used.)*
4. **Handle "no recording" in the verdict pane.** *(correctness · small.)* A submitted job can be in the verdict queue with no recording attached. The pane must show "no recording — rule on the criterion" instead of a broken player.
5. **Add a "no staff access" state.** *(correctness · small.)* Any user can log in at the dashboard URL; a non-staff login gets an empty capability set. The console must show "no staff access," not a blank or broken screen.
6. **Confirm the action contracts — already done.** *(confirm · done.)* Verified this inquiry: verdict = `{outcome: "verified"|"rejected"}`; extraction-verify = `{attributes, identity_confirmed}`; release = no body. So the verify/release/verdict panes can be wired directly.

### Horizon 1b — SCOPE DECISIONS (decide what v1 contains)

> **Decision (founder, post-finding): KEEP the full information architecture — do NOT cut.** Sections whose backend isn't built yet (Tasks, Disputes, Staff & Roles) are shown as **"backend pending" placeholders** — a nav item + a placeholder pane, wired in when the endpoint lands. This reverses the "lean cut" recommendation for items 7-10. The honest tradeoff: those sections show no real data today (there's nothing to show), just the surface. Reflected in the `fe-admin/` NAV. The recommendations below are kept as the *original analysis*; the founder's decision overrides 7-10 toward "keep-as-placeholder."

7. **Tasks page → cut.** *(scope.)* There's no admin Tasks endpoint at all, and you can see tasks via the DB / member client. Cut it from v1.
8. **User-detail page → a small inline peek, not a page.** *(scope.)* There's no per-user detail endpoint. Instead of building one, let an Inbox/Users row expand inline using the data it already returns (jumper id, task, status). A richer history stays cut.
9. **Dispute lane → cut.** *(scope.)* Disputes are entirely unbuilt and there are none at this scale. Cut the lane.
10. **Forward capabilities → drop from v1.** *(scope.)* The design's gating table references a few capabilities that don't exist yet (resolve-dispute, invite-staff); drop them from v1.
11. **Money display → points-only.** *(scope.)* Show the test-points position; don't build multi-coin display yet.
12. **Sidebar grouping → derive from capabilities (or cheaply add `role` to `/auth/me`).** *(scope · border.)* `/auth/me` doesn't return a role, but the founder (admin) holds all capabilities, so the sidebar groups can be derived from capabilities. Adding `role` is cheap and gives a nicer role chip — optional now.

→ **The resulting v1 surface:** the **Board** + the **Inbox** (verdict / extraction / release lanes) + a **Users list** + **Money / faucet**. That's it — and it's all backed by endpoints that exist.

### Horizon 2 — BEFORE your FIRST HIRE (deferred — one trigger, bolts on with no rework)

These are all the *multiple-staff* concerns. They're moot while you're the only (admin) staffer, and because the dashboard gates on capabilities that re-source under the role model automatically, they bolt on later **without UI rework**:

13. **An invite / accept-invite endpoint.** *(first-hire.)* There's no way to create a second staff account today; you'd need this to onboard anyone.
14. **Per-read capability gating.** *(first-hire.)* Right now any staffer would see the money overview; a moderator shouldn't. Needs the read endpoints gated per capability.
15. **Per-action capability gating (the role "MIGRATE").** *(first-hire.)* The money-path actions currently gate on the legacy operator list, not the new role capabilities; cutting them over is the second phase of the role-authority work (already designed).

### Footnote — SOMEDAY / security (deferred)

16. **Two-factor auth** *(security)* — when real money is in play (the settlement flag flips to crypto).
17. **Close/scope the open registration endpoint** *(security)* — the dashboard already shows no register button; closing the public endpoint is a backend cleanup for later.
18. **Live notifications / polling** *(polish)* — manual refresh is fine for v1.
19. **Empty / inbox-zero states** *(polish)* — design the "nothing waiting" state.

## Inherited Commitments Re-test

This inquiry rests on settled priors; the list is, in effect, a re-test of whether the design's reliance on the backend holds.

- **Commitment:** the dashboard UI design (the staff ops-console model — Board + Inbox, capability-rendered, login + invite) — `devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/finding.md` + `fe/devdocs/dashboard_ascii_design.md`.
  - **Re-test status:** RE-TESTED — confirmed but scope-revised.
  - **Evidence:** the model holds, but the design draws several **designed-not-built** surfaces (Tasks page, user-detail, invite, dispute lane). The re-test resolves these by **scoping v1 to founder-only and cutting/deferring** them — the design's conclusion stands; its reliance on un-built endpoints is re-scoped, not honored as-is.

- **Commitment:** the role-authority backend (capabilities + roles; EXPAND built) — `devdocs/inquiries/2026-06-21_21-40__deferred-role-authority-backend/finding.md`.
  - **Re-test status:** RE-TESTED — confirmed.
  - **Evidence:** the first-hire cluster (items 13-15) bolts onto the already-built capability shim + EXPAND seam, so the dashboard (gating on `/auth/me` capabilities) needs **zero rework** when roles activate. The deferral is genuinely cheap.

- **Commitment:** the built `/admin` read/worklist surface — `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md`.
  - **Re-test status:** RE-TESTED — confirmed, with two gaps found.
  - **Evidence:** the spine (overview + the three worklists + the recording stream + the actions) is built — this is what makes v1 cheap. The gaps surfaced: no HTTP range on the recording stream (item 3) and no entity-detail endpoints (items 7-8, resolved by cutting).

- **Commitment:** the built backend code + the member client `fe/`.
  - **Re-test status:** RE-TESTED — confirmed + one correction.
  - **Evidence:** the action contracts are confirmed-simple (item 6); `fe/`'s plumbing is reusable (item 2). The correction: the recording player's seek is browser-dependent without range support → add the small range handler (item 3), don't rely on full-file buffering.

## Next Actions

### MUST (the before-v1 gate)

- **What:** Resolve items 1-6 — CORS; the build-stack decision; the recording range handler; the `proof_id=null` verdict state; the no-access auth state. (Item 6 is already confirmed.)
  - **Gate:** before starting the dashboard build (condition-bound).
  - **Why:** these are the genuine "can't proceed correctly without them" items; everything else is a scope decision or deferred.

### COULD (decide, then build)

- **What:** Make the scope-cut decisions (items 7-12), then build the founder-only v1 (`fe-admin/`: Board + Inbox over the spine).
  - **Gate:** after the MUST gate; the build is the headline next step (the routelister's R4).
  - **Why:** the cuts fix the v1 surface; the build is what the whole list unblocks.

### DEFERRED

- **What:** The first-hire cluster (items 13-15) — invite endpoint + per-read + per-action capability gating.
  - **Gate:** the first staff hire (condition-bound).
  - **Why (if revived):** activates real role separation; a bolt-on with no UI rework.

- **What:** The security/polish footnote (items 16-19).
  - **Gate:** 2FA + register-close on the real-money trigger; notifications/empty-states when the founder finds manual refresh tedious.
  - **Why (if revived):** real but premature at points-scale.

## Reasoning

The model survived testing; two honesty-corrections strengthened it.

**Survived cleanly:** the **two-horizon, typed essentiality** (a flat scalar would mis-rank the moderator-sees-money item as urgent when it has no referent yet); **cut-is-a-feature** (the no-backend pages are cheapest to cut, and cutting removes dependencies); the **single first-hire trigger** (the whole multi-staff cluster flips on at one event, on a built seam).

**Refined by the critique (toward honesty):** the recording-seek item was first rated a "tolerable degradation" — corrected to **"add the small range handler"** (full-file buffering is browser-unreliable, especially Safari); and the build-gate was first called "an afternoon" — corrected to **"a day or two"** once the small correctness items (no-recording state, no-access state, the range handler) were added back.

**Rejected:** "back the whole design first" (over-scopes v1 ~5× — the fear-list anti-pattern the two-horizon split exists to prevent); "the dashboard is premature" (premature applies to the *full* design, not the *minimal founder-only v1*, which is cheap and useful now).

## Open Questions

### Refinement Triggers

- **Recording range handler** — if you'd rather not touch the backend at all, test the player in your actual target browsers first; if seek works acceptably for short clips there, the handler can wait — but Safari likely forces it.
- **`/me` role field** — add it if the role chip / grouping feels worth the small backend touch; otherwise derive from capabilities.
- **The build-stack location** — `fe-admin/` vs `fe/admin/`; copy vs share `fe/`'s `api()`.
- **First hire** — the single trigger that converts all of Horizon 2 from deferred to due.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
read fe/devdocs/dashboard_ascii_design.md fully , 
we will build this dashboard  but before moving forwards what should be resolved and fixed and decided? give me list at least 10 things with how essential they are
```

</details>
