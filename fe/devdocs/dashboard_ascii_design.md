# filepath: fe/devdocs/dashboard_ascii_design.md

# Crowdjump — Operator's Seat (Staff Dashboard) · ASCII design

The **staff** web console — the counterpart to `webapp_page.md` (which is the
**member** client). Same project, different audience: this is for staff
(admin / operator / moderator) overseeing the money loop, NOT for
Launchers/Jumpers. It is a separate app, a **sibling of `fe/`**, reusing its
plain-JS plumbing (the `api()` fetch wrapper + `/auth/refresh` retry +
`localStorage` token). Design source:
`devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/finding.md`
(+ `inbox-ia-contract.md`, `capability-gating-model.md`).

## Why this approach (and its boundary)

- **It's an OPS CONSOLE, not a BI dashboard.** Staff come here to *clear a
  queue* (rule on a proof, release a payment, extract an attribute). The
  worklist **Inbox** is the workspace; the **Board** is glance-and-go. Resist
  charts.
- **Desktop, not mobile.** `fe/` is a 480px phone-shaped chat. This is a wide
  3-region shell: **sidebar + topbar + content**.
- **Staff-only — no public signup.** Auth = **Login** + **Accept-invite**
  (admin invites staff). No `/auth/register` button. The session reads
  **`GET /auth/me`** for its capability set; the UI gates on capabilities.
- **Capability-rendered.** Every section + button is shown iff the session
  carries the capability (see `capability-gating-model.md`). Mockups below show
  the **admin** (all-capability) view; per-role views hide what they lack.
- **Reuses `fe/`'s plumbing, diverges on IA/auth/API.** Same `api()` +
  refresh + token; different surfaces — `/admin/*` + `/auth/me` (not
  `/tasks/*` + `/users/me`), login+invite (not register).

Mockups are ASCII-only for alignment; each screen lists the REST calls it makes.

---

## Component vocabulary — the shell

```
+--------------------------------------------------------------------------+
| Crowdjump · Operator's Seat       [● solvent]   ops@cj  admin ▾   ⌗   ⏻ |  topbar
+----------------+---------------------------------------------------------+
| PLATFORM       |                                                         |
|   Board        |                                                         |
|   Money        |                                                         |   sidebar
|   Staff        |                                                         |   (grouped by
| MONEY          |     < content area — the selected section renders >     |   the roles
|   Releases   1 |                                                         |   "diamond";
|   Disputes   · |                                                         |   badges = queue
| WORK           |                                                         |   counts; items
|   Verdicts   4 |                                                         |   gated by
|   Extractions 2|                                                         |   capability)
| ·············· |                                                         |
|   Inbox      7 |                                                         |
|   Users        |                                                         |
|   Tasks        |                                                         |
+----------------+---------------------------------------------------------+
```

- **topbar** — product name · the **solvency pill** (●green / ●red, from
  `/admin/overview`) · who-you-are · **role chip** · global search (⌗) · log out (⏻).
- **sidebar** — sections grouped by the diamond (**PLATFORM** / **MONEY** /
  **WORK**) + a common band (**Inbox / Users / Tasks**). Each item gates on a
  capability; badges are the live queue counts (the same counts the Board shows).
- **content** — the selected section. The two faces are **Board** and **Inbox**.
- Bootstraps with `GET /auth/me` → `{ id, email, role, is_operator, capabilities[] }`.

---

## S0 — Login (staff; NO register)

```
+----------------------------------------------+
|            C R O W D J U M P                 |
|             Operator's Seat                   |
|                                              |
|   email     [ ops@crowdjump.internal     ]   |
|   password  [ ************               ]   |
|                                              |
|            [        Log in        ]          |
|                                              |
|   ~ staff access is invited, not              |
|     self-served — no public signup ~          |
+----------------------------------------------+
```
- Log in → `POST /auth/login` → token pair → `GET /auth/me`
- On 401 later → `POST /auth/refresh`, retry once (same trick as `fe/app.js`)
- There is **no Register button** (the member client has one; the dashboard must not).

## S0b — Accept invite (set password) · *designed-not-built*

```
+----------------------------------------------+
|   You're invited to Crowdjump ops as          |
|   OPERATOR. Set a password to finish.         |
|                                              |
|   password  [ ********              ]         |
|   confirm   [ ********              ]         |
|             [     Set password    ]          |
+----------------------------------------------+
```
- Opened from an emailed invite link → `POST /auth/accept-invite` *(endpoint is
  part of the deferred Staff&Roles / role-authority work — see Money/Staff below)*.

---

## S1 — Board (the admin home) — an ALERT surface, two bands

```
+----------------+---------------------------------------------------------+
| ... sidebar ...| BOARD                                                   |
|                |                                                         |
|                | ── health ───────────────────────────────────────────  |
|                | ┌ POINTS ──────┐ ┌ Solvency ───┐ ┌ Queues ───────────┐  |
|                | │ users   1,240 │ │  ● SOLVENT  │ │ verdicts     4    │  |
|                | │ escrow    830 │ │  reserve    │ │ extractions  2    │  |
|                | │ reserve   120 │ │    +120     │ │ releases     1    │  |
|                | └───────────────┘ └─────────────┘ └───────────────────┘  |
|                |                                                         |
|                | ── needs attention ──────────────────────────────────  |
|                | ⚠ verdict #318 aged 9h  (oldest waiting)      → open    |
|                | ⚠ release #290 held 2d                        → open    |
|                | ✓ nothing else needs attention                          |
+----------------+---------------------------------------------------------+
```
- `GET /admin/overview` → `{ wallets:[CoinPosition], busyness:{...} }`
  - health strip = the per-coin position (`user_balances` / `escrow_held` /
    `platform_reserve`) + the `solvency` answer + the busyness counts.
- The **exceptions band is empty when healthy** ("✓ nothing needs attention") —
  that's the goal state. Charts/trends are deliberately absent.
- Every alert is a **deep-link** into the Inbox item / entity — it never hosts
  the action inline.

---

## S2 — Inbox (THE workspace) — unified index → typed detail

The center of the product. A **triage-only unified index** (one list, oldest
first, composed client-side over the 3 typed worklist fetches — *never* a merged
endpoint) → a **typed detail pane** where the work happens. Lanes are filters,
not pages.

```
+----------------+---------------------------------------------------------+
| ... sidebar ...| INBOX  · oldest first      [ all | verdicts④ extr② rel① ]|
|                |---------------------------+-----------------------------|
|                | ▸⚖ verdict #318  review.. 9h| VERDICT · jump #318         |
|                |  📄 extract u#77  2 proofs 6h| task: "review our app"      |
|                |  💸 release #290  5 USDT   2d|  earn 5 · jumper #44        |
|                |  ⚖ verdict #401  follow.. 1h|  ┌───────────────────────┐  |
|                |                            |  │  ▶  recording  0:00/0:42│  |
|                |   (index row = triage only:|  │ [▶‖]───●──────── 1.0x  │  |
|                |    kind · subject · age,   |  └───────────────────────┘  |
|                |    deep-links to detail →) |  criterion (frozen):        |
|                |                            |   "app installed + review   |
|                |                            |    posted, both on screen"  |
|                |                            |                             |
|                |                            |   [ ✓ Verify ]  [ ✕ Reject ]|
+----------------+---------------------------------------------------------+
```
- index ← `GET /admin/worklist/verdicts` + `…/extractions` + `…/releases`
  (fetched separately, merged + age-sorted in the client — see
  `inbox-ia-contract.md`).
- **Keyboard-first** review loop (the highest-frequency action):
  `space`=play/pause · `v`=verify · `r`=reject · `j/k`=next/prev · auto-advance
  on a verdict (watch → rule → next).

### S2a — Verdict detail (the recording PLAYER — the one custom component)

```
| VERDICT · jump #318                            [ ✓ Verify ]  [ ✕ Reject ] |
|  task "review our app" · earn 5 POINTS · jumper #44 · submitted 9h ago    |
|  ┌────────────────────────────────────────────────────────────────────┐ |
|  │                         ▶  (video)                                  │ |
|  │  [▶ ‖]  ──────●─────────────────  0:18 / 0:42   1.0x   ⤢            │ |
|  └────────────────────────────────────────────────────────────────────┘ |
|  frozen criterion:  "app installed AND a review posted, both visible"     |
```
- player streams `GET /admin/worklist/verdicts/{jump_id}/recording`
- Verify/Reject → `POST /tasks/{task_id}/jumps/{jump_id}/verdict {decision}`
  *(gated on capability `verify_proof`)*

### S2b — Extraction detail (per-user proof viewer · metadata-only)

```
| EXTRACTION · user #77  (kyc@example.com)              [ Save attributes ] |
|  2 proofs awaiting extraction:                                            |
|   • passport      uploaded 6h  · sha 3af9…  [ metadata only — bytes held ]|
|   • selfie        uploaded 6h  · sha 91be…  [ metadata only — bytes held ]|
|  attributes:  name [__________]  dob [____-__-__]  country [__]           |
|                                            [ ✓ Verify ]   [ ✕ Reject ]    |
```
- list ← `GET /admin/worklist/extractions/{user_id}`
- KYC bytes are **NOT** served (the open PII-tier — metadata only).
- Verify/Reject → `POST /verification/{user_id}/verify | reject`
  *(gated on `extract_attribute`)*

### S2c — Release detail (amount + confirm)

```
| RELEASE · jump #290                                       [ 💸 Release ]  |
|  task "follow my page" · jumper #51 · VERIFIED, payout HELD               |
|  amount:  5 POINTS  →  jumper #51                                         |
|  ~ this is a new ledger event, never an edit ~                            |
```
- Release → `POST /tasks/{task_id}/jumps/{jump_id}/release`
  *(gated on `release_payment`)*

---

## S3 — Users (table) + user detail

```
| USERS                                              search [__________]    |
| id   email                role    balance  earned  done  launched         |
| 44   jumper44@ex.com      —        12       40      4      0               |
| 51   kyc@example.com      —        0        0       0      2               |
| 02   ops@crowdjump        admin    —        —       —      —               |
|  (row → user detail: their jumps / payments / verifications)              |
```
- `GET /admin/users?page=&size=` → `Page[UserRow]`

## S4 — Tasks (table) + task detail

```
| TASKS                                                                     |
| id   desc                 status     slots  budget   jumps               |
| 14   review our app       🟢 open    10     50       4                    |
| 09   follow my page       🔵 full    1      2        1                    |
|  (row → task detail: its jumps + settlements; edit gated on operator)     |
```
- (reads over the task/jump data; task-edit gated on the operator capability)

---

## S5 — Money / Treasury  *(admin · gated on `add_funds`)*

```
| MONEY / TREASURY                                                          |
| ┌ POINTS position ───────────────────────────────────────────────────┐  |
| │ deposited 2,190 · withdrawn 0 · escrow 830 · reserve 120 · ● solvent│  |
| └────────────────────────────────────────────────────────────────────┘  |
| Faucet (test points):  user [____]  amount [____]   [ + Add funds ]      |
```
- `GET /admin/overview` (admin slice) · faucet → `POST /wallet/faucet`
  *(gated on `add_funds`)*

## S6 — Staff & Roles  *(admin · designed-not-built)*

```
| STAFF & ROLES                                                             |
| name              role        last seen     [ + Invite staff ]           |
| founder           admin       now                                        |
| (invite → email link → S0b Accept-invite;  grant/revoke a role)          |
```
- Needs the **role-authority backend** (`User.role` EXPAND is built; invite +
  grant endpoints are the deferred Phase-2/Staff work).

---

## Capability gating — who sees what

The mockups show **admin** (every capability). Per role, sections + buttons
hide when the capability is absent (`<cap> in /auth/me.capabilities`):

```
section / action      cap needed            admin  operator  moderator
Board · Inbox · Users  view_dashboard          ✓      ✓         ✓
  Verdicts lane + ✓✕   verify_proof            ✓      ·         ✓
  Extractions + ✓✕     extract_attribute       ✓      ·         ✓
  Releases + 💸        release_payment         ✓      ✓         ·
Money/Treasury faucet  add_funds               ✓      ·         ·
Staff & Roles          invite_staff (fwd)      ✓      ·         ·
```
- Today the solo founder is `admin` (or break-glass) → sees everything.
- A button never shows when the API would 403 it (the UI + gate share `/auth/me`).

## Error & empty patterns

- **Empty queue** → "✓ Inbox zero — nothing waiting." (the good state)
- **API 4xx** → a toast with the `detail` (same `api()` error mapping as `fe/`).
- **Backend down** → "backend unreachable — is the API running on …?"
- **No capability** → the section/button is simply absent (not a disabled stub).

---

## Build plan (a sibling of `fe/` — plain JS, no build)

- `fe-admin/index.html` — the shell markup + styles (sidebar / topbar / content).
- `fe-admin/app.js` — **reuse `fe/app.js`'s** `api()` (with the 401→`/auth/refresh`
  retry), `setTokens`, `localStorage` token pattern; add `GET /auth/me` →
  capability gating.
- Build the **inbox framework once** (list → typed detail → act); the verdict /
  extraction / release / dispute panes plug into it (don't make N bespoke screens).
- The **recording player** is the one custom component (binds the `/recording`
  stream); everything else is tables + cards + forms over the built `/admin` API.
- Serve static (CORS for localhost dev origins is already configured). No
  framework until it proves it needs one — same bar `fe/`'s devdocs set.
```
