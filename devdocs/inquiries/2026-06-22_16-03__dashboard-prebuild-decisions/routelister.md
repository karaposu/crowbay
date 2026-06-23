# Routelister — dashboard pre-build decisions (onward route-field)

## User Input

**territory:** this inquiry's artifacts (`_branch.md` + the six discipline outputs). **goal:** turn the settled readiness model into onward directions — the pre-build decisions to make, the v1 build to do, and the deferred clusters. The concluded model (post-critique): a TYPED × LENS prioritization in TWO horizons. The founder-only Board+Inbox v1 is buildable in **"a day or two"** (the `/admin` spine + the confirmed-simple action contracts are built). BEFORE-v1 gate = CORS + the build-stack decision (`fe-admin/` reusing `fe/`'s `api()`) + **add a ~30-40-line `Range` handler to `/recording`** (the critique's correction — don't gamble on browser full-load seek; Safari needs a `206`) + handle `proof_id=NULL` in the verdict pane + the no-access auth state + the P2 scope-cuts (Tasks-page CUT · user-detail→inline-peek · dispute-lane CUT · forward-caps DROP · multi-coin→points-only). BEFORE-first-hire = ONE deferred trigger on the built capability+EXPAND bolt-on seam (invite + per-read/per-action gating [the MIGRATE] + role-on-`/me`). P4 footnote = 2FA + open-register hygiene + notifications + empty-states. Save the route-map to routelister.md; the persistent index lives at `_route.md` (fresh — create it).

---

## Map Header

- **Identities enumerated:** 7 · **high-priority:** 4 · **mode:** root / project-space (breadth) · **entry:** fresh
- **Headline route:** R4 — **BUILD the founder-only v1** (the actual dashboard), gated by R1 (frontend-gate) + R2 (range-handler) + R3 (scope-cuts). The whole readiness list exists to unblock this.

## Route Index

| # | Direction | grain | kind | engagement | Priority |
|---|---|---|---|---|---|
| R1 | the BEFORE-v1 frontend-gate (CORS + build-stack + the correctness states) | project | teleological | DEVELOP | HIGH |
| R2 | the `/recording` Range handler (the one backend add) | project | teleological | DEVELOP | HIGH |
| R3 | the v1-scope-cut decisions | project | epistemic | CONSOLIDATE | HIGH |
| R4 | BUILD the founder-only v1 (the dashboard) | project | teleological | DEVELOP | HIGH |
| R5 | the BEFORE-first-hire cluster (invite + gating + role-on-/me) | project | teleological | INVESTIGATE-FRONTIER | MED |
| R6 | the security-forward set (2FA / open-register / notifications / empty-states) | project | teleological | INVESTIGATE-FRONTIER | LOW |
| R7 | the typed × lens rating model as a reusable pattern | project | epistemic | CONSOLIDATE | LOW |

---

## Per-route records

### R1 — the BEFORE-v1 frontend-gate
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** HIGH · **Confidence:** HIGH
- **Movement:** do the small pre-build setup so the v1 build is unblocked — add the dashboard dev origin to `CORS_ORIGINS`; decide + scaffold the build-stack (`fe-admin/` sibling reusing `fe/`'s `api()`/refresh/token); design the **`proof_id=null` verdict-pane state** ("no recording — rule on the criterion only / skip") and the **no-access auth state** (a logged-in non-staff `/me` with empty capabilities → "no staff access," not a blank screen).
- **WHY:** these are the genuine "before moving forwards" frontend items the critique kept after honest-sizing — small but necessary (the `proof_id=null` and no-access states are real correctness, not gloss).
- **Guidance Mode:** full
  - · "CORS is one allow-list line; the build-stack is a decision not work — reuse `fe/`'s `api()` verbatim" (bc the spine + plumbing already exist)
  - · "the verdict pane MUST handle `proof_id=null` (a SUBMITTED jump can have no recording) — don't render a broken `<video>`" (bc `VerdictQueueRow.proof_id` is nullable)
  - Meaning-gaps:
    - the build-stack location (`fe-admin/` vs `fe/admin/`; share vs copy `api()`) — **low** — either works; lean a sibling dir, copy `api()` to decouple from `fe/`
    - the no-access state's exact copy/redirect — **low** — deferable; a simple "no staff access" panel

### R2 — the `/recording` Range handler (the one backend add)
- **⚠ SUPERSEDED at build time:** the recording endpoint is token-authed, so the player fetches-to-Blob (a blob URL is seekable in all browsers) — **no range handler needed** at the 20 MB cap. This route is a *graduation* only (large-file native streaming via query-param auth + range). See `finding.md`'s `## Update`.
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** HIGH · **Confidence:** HIGH
- **Movement:** add HTTP range support to `GET /admin/worklist/verdicts/{jump_id}/recording` — parse the `Range` header, return `206 Partial Content` + `Content-Range` + the byte slice + `Accept-Ranges: bytes` (a `StreamingResponse` or a small range helper, ~30-40 lines).
- **WHY:** the critique's correction — the player's seek is **browser-dependent** without range (Safari needs a `206` to play+seek reliably); adding the small handler beats gambling on full-load buffered-seek. It's the ONE real backend change the v1 needs, and it's tiny.
- **Guidance Mode:** compact
  - · "don't ship the degraded full-load no-seek — add the range handler (it's the only Safari-reliable path)" (bc the critique grounded this in real `<video>`/HTTP behavior)
  - Meaning-gaps:
    - reuse an existing range helper vs hand-roll — **low** — deferable; FastAPI/starlette patterns exist; ~40 lines either way

### R3 — the v1-scope-cut decisions
- **grain/kind/engagement:** project-space / epistemic / **CONSOLIDATE** · **Priority:** HIGH · **Confidence:** HIGH
- **Movement:** confirm the v1 scope by deciding the cuts — **Tasks page → CUT** (no `/admin/tasks` backend); **user-detail → a no-endpoint inline peek** from row data (not a `/admin/users/{id}` page); **dispute lane → CUT** (un-built, no referent); **forward caps → DROP** from the v1 gating table; **multi-coin → POINTS-ONLY** display.
- **WHY:** cut-is-a-feature — the cheapest resolution of a no-backend gap is to not build it; these cuts REMOVE dependencies and keep v1 honest. Deciding them fixes the v1 surface = Board + Inbox + Users LIST + Money/faucet.
- **Guidance Mode:** compact
  - · "the inline peek uses ONLY already-returned row fields (jumper_id, task_desc, status) — a richer history stays cut (it needs the un-built endpoint)" (bc that keeps the peek zero-backend)

### R4 — BUILD the founder-only v1 (the dashboard)
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** HIGH · **Confidence:** MED
- **Movement:** build the actual dashboard — `fe-admin/` (sibling of `fe/`): the shell (sidebar/topbar/content) + the **Board** (over `/admin/overview`) + the **Inbox** (the triage index over the 3 worklist fetches → the verdict pane [the range-enabled player], the extraction pane, the release pane) + the Users LIST + Money/faucet. Gated by R1 + R2 + R3.
- **WHY:** the headline — the whole readiness inquiry exists to unblock this. The spine + confirmed contracts mean it's wiring (build the inbox framework ONCE, plug the typed panes in), in "a day or two" after R1-R3.
- **Guidance Mode:** compact
  - · "build the inbox-framework ONCE; the verdict/extraction/release panes plug into it (don't make N bespoke screens)" (bc that's the design's key reuse)
  - · "gate sections/buttons on `/auth/me` capabilities (the shim) — founder=admin sees all" (bc that's the capability-rendered model + the zero-rework-at-first-hire seam)
  - Meaning-gaps:
    - the inbox triage-merge over the 3 typed fetches (client-side, age-sorted) — **mid** — the load-bearing IA (see the dashboard finding's inbox-ia-contract); never a merged endpoint
    - the recording player's keyboard loop (space/v/r/j/k) — **low** — deferable polish; basic player first

### R5 — the BEFORE-first-hire cluster (deferred)
- **grain/kind/engagement:** project-space / teleological / **INVESTIGATE-FRONTIER** · **Priority:** MED · **Confidence:** LOW
- **Movement:** when a SECOND staffer is hired, open the cluster — the invite/accept-invite endpoint + per-read capability gating + per-action gating (the role-authority **MIGRATE** — cut the `OPERATOR_USER_IDS` gates to `require_capability`) + role-on-`/me`.
- **WHY:** ONE deferred trigger (the first hire). Because the dashboard gates on `/auth/me` capabilities that **re-source under the role model** (the built capability shim + EXPAND seam), this is a **bolt-on with zero UI rework** — named so it's not forgotten.
- **Guidance Mode:** compact
  - · "the named backend dependency is the role-authority MIGRATE (Phase 2) + an invite endpoint — both designed (see the deferred-role-authority finding), not built" (bc that's what the cluster waits on)

### R6 — the security-forward set (deferred)
- **grain/kind/engagement:** project-space / teleological / **INVESTIGATE-FRONTIER** · **Priority:** LOW · **Confidence:** LOW
- **Movement:** when the triggers fire, open the security-forward items — 2FA (the `real_crypto` settlement trigger) · close/scope the open `/auth/register` · live notifications/polling of the worklist counts · richer empty/inbox-zero states.
- **WHY:** real but deferred at points-scale; the dashboard already shows no register UI (hygiene's UI side is done), and manual refresh suffices for v1.
- **Guidance Mode:** compact
  - · "2FA's trigger = real money (the settlement flag → real_crypto); notifications' trigger = the founder finding manual refresh tedious" (bc each has a concrete revival condition)

### R7 — the typed × lens rating model as a reusable pattern (deferred-meta)
- **grain/kind/engagement:** project-space / epistemic / **CONSOLIDATE** · **Priority:** LOW · **Confidence:** LOW
- **Movement:** if a future "are we ready for X?" inquiry arises, reuse the essentiality = **TYPE × LENS** (build/correctness/scope/security × now/named-trigger) 5-tier model rather than a flat scalar — but only promote it to a named pattern on a 2nd/3rd reuse.
- **WHY:** it earned its keep here (it fixed the moderator-sees-money mis-rating), but promoting a one-off to a framework is single-instance over-generalization; carried as a candidate pattern.
- **Guidance Mode:** compact
  - · "revive when a 2nd readiness/prioritization inquiry would reuse it" (bc the reuse is what justifies the pattern)

---

## Excluded (candidate-concepts considered, not routed — with reasons)

- **BUILD-IT-ALL-FIRST (back the full design before the UI)** — actively rejected (innovation M6-A + the model): over-scopes v1 ~5×; the founder-only v1 needs none of it. The fear-list anti-pattern; routing it would invite the over-build the model exists to prevent.
- **The dashboard is premature / don't build** — rejected (M6-B): premature applies to the FULL design, not the minimal v1 (the spine exists, the gate is a day-or-two, the founder benefits now). Routing "don't build" would contradict the headline.
- **"Tolerate no-seek for v1" (the original M3 framing)** — superseded by R2 (the critique corrected it: add the range handler; full-load-seek is browser-unreliable). Kept out of the field so a build doesn't ship the broken player.
- **The action-contract confirmation as a route** — folded away: this loop already confirmed them (verdict `{outcome}`, verify `{attributes, identity_confirmed}`, release no-body) — there's no onward work, so it's not a route.

---

## Telemetry

- **Mode:** root / project-space (breadth) · **entry:** fresh (no prior `_route.md`) · created `_route.md`.
- **Identities enumerated:** 7 · **routes by kind:** teleological 5 (R1,R2,R4,R5,R6) · epistemic 2 (R3,R7) · **high-priority:** 4 (R1,R2,R3,R4).
- **Individuations made:** split the BEFORE-v1 gate into **R1 (frontend-gate)** / **R2 (the backend range-handler)** / **R3 (the scope-cut decisions)** — three distinct identities (frontend setup vs the one backend change vs a decision-set) rather than one "gate"; split **R1-R3 (the gate)** from **R4 (the build)** (prerequisites vs the build); split **R5 (first-hire cluster)** / **R6 (security-forward)** (different triggers — first-hire vs real-money); kept **R7 (the rating model)** as a distinct deferred-meta identity.
- **Uncertain individuations flagged:** R1↔R2 (the frontend-gate vs the backend range-handler — both "before v1," but split because one is FE setup + one is the BE change; mergeable if a consumer treats "the gate" as one).
- **Stale entries:** none (fresh).
- **Convergence:** breadth sweep at identity resolution; a second pass surfaced only the Excluded candidates (no new live identities).
- **Frontier flags:** R4 (BUILD the v1) is the headline + a sub-territory frontier — drilling it spawns the component-level build routes (the shell, the inbox-framework, the panes).
- **Failure modes checked:** LAYER 1 — no Over-merge (lean-to-split at R1/R2/R3, R5/R6); no Wrong-grain (identities, not manifestations); no Goal-loss (every route biased to the pre-build-gate / build / deferred-trigger goal); types fit the membership test. LAYER 2 — no Selection-creep (full field, no winner chosen — Priorities attributive); no Process-coupling (concept-build-directions, not terminate/widen process moves); no Description-collapse (prescriptive); no Manifestation-dump (compact).
- **Self-assessment: PROCEED** — territory swept at identity resolution; the onward field is typed, guided, and compact; the headline (R4 BUILD the v1, gated by R1-R3) is named; the critique's corrections (R2 range-handler; the honest day-or-two gate in R1) are carried in; the deferred clusters (R5 first-hire, R6 security) are seated with their triggers.
