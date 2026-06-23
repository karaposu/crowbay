# Surfacing — dashboard pre-build decisions

## User Input

territory: this inquiry's `_branch.md` + `fe/devdocs/dashboard_ascii_design.md` (the design) + the BUILT backend (grep-confirmed) + the member client `fe/`. Dual case (artifact = built backend/design; possibility = open decisions). STRUCTURAL — surface the FIELD of pre-build items to resolve/fix/decide, each tagged with relevance + an EARLY typed-essentiality sense (blocker-build / blocker-correctness / blocker-security / important / deferrable). The UI design + the role/capability backend are SETTLED inputs — surface the GAPS they lean on, do NOT re-open them. Aim well above 10. [Full confirmed-code-facts + the R-* item-regions in the invocation.]

**Mode:** artifact + possibility (dual) · **Entry point:** signal-first. **Workspace:** populated (the design doc + the grep-confirmed backend reality + `fe/`'s conventions are all in context from this session).

---

## Traversal Trace

| # | Region | Item identifier(s) — NOT content | Relevance | Conf | Early essentiality |
|---|---|---|---|---|---|
| 1 | R-CORS | the dashboard dev origin is NOT in `CORS_ORIGINS` (`:5173`/`:8080` only) → browser blocks every call until added (or serve on `:8080`) | core | HIGH | **blocker-build** (trivial fix) |
| 2 | R-BUILD-STACK | the build target: `fe-admin/` (sibling) vs `fe/admin/`; share-vs-copy `fe/app.js`'s `api()` + refresh + token helpers | core | HIGH | **blocker-build** (the first decision) |
| 3 | R-RIGHTSIZING | the MINIMAL correct v1 = the **founder-only** ops console (Board + Inbox over the built reads/actions); everything multi-staff defers. The framing item that re-rates the rest | core | HIGH | **framing** (collapses many "blockers" to deferred) |
| 4 | R-ESSENTIALITY-AXIS | "essential" is **context-dependent + typed**: blocker-build / blocker-correctness / blocker-security / important / deferrable, AND filtered by the solo-founder-NOW vs first-hire lens | core | HIGH | **meta** (the rating scale itself) |
| 5 | R-RECORDING-SEEK | `/recording` returns a full-body `Response` (no HTTP range) → the player can play but **can't seek/scrub** a 20 MB video; the core verdict loop is degraded | core | HIGH | **blocker-correctness** (the highest-frequency loop) |
| 6 | R-ENTITY-TASKS | NO `/admin/tasks` list OR `/admin/tasks/{id}` — the **Tasks page (S4) has no backend at all** | core | HIGH | blocker-build-the-page (or **cut S4 from v1**) |
| 7 | R-ENTITY-USERS-DETAIL | NO `/admin/users/{id}` — the **user-detail (S3) has no backend** (only the list exists) | core | HIGH | gap (or **cut the detail from v1**) |
| 8 | R-DISPUTE-LANE | disputes fully un-built (no entity / `/admin/worklist/disputes` / resolve action) — the Inbox+sidebar Disputes lane has nothing behind it | core | HIGH | **scope-cut** (cut from v1 — cheap + correct) |
| 9 | R-AUTH-ENTRY | the founder bootstrap works (`OPERATOR_USER_IDS`→`role=admin` backfill); but **no invite/accept-invite endpoint** → a SECOND staffer cannot be created today (S0b + Staff&Roles dead) | core | HIGH | deferred-at-solo / **blocker for multi-staff** |
| 10 | R-ME-ROLE | `/auth/me` (MeRead) has NO `role` field — the sidebar diamond-grouping + the role chip want it | core | MED | fix-small (or derive grouping from capabilities) |
| 11 | R-ACTION-GATING | the action POSTs (verdict/release/faucet/verify) gate on `OPERATOR_USER_IDS` DIRECTLY (not capability) → a roled staffer NOT on that list 403s their own actions until **MIGRATE** | core | HIGH | deferred-at-solo / **blocker-correctness for multi-staff** |
| 12 | R-READ-GATING | `require_operator` gates ALL `/admin` reads coarsely (= any staff role) → a **moderator would see the money overview** (admin/PLATFORM-domain per the diamond) | core | HIGH | **blocker-security at first hire** / moot at solo |
| 13 | R-VERIFY-CONTRACT | the extraction `POST /verification/{user_id}/verify` body/attributes contract is UNVERIFIED — the S2b attributes form needs the real schema | sub | MED | to-verify (blocks the extraction pane) |
| 14 | R-VERDICT-CONTRACT | the verdict `{outcome}` enum values + the held-vs-released branch (`auto_release`) + what the UI shows after a held verdict (the pending-approval path) | sub | MED | to-verify (the core action contract) |
| 15 | R-FORWARD-CAPS | the gating table references `resolve_dispute`/`invite_staff`/`admit_task` — NOT in the built 6-cap vocabulary | sub | MED | scope-small (drop from v1 gating, or add forward/disabled) |
| 16 | R-MONEY-DISPLAY | multi-coin vs POINTS-only — `/admin/overview` returns per-coin positions; v1 is points-scale | sub | MED | scope-small (points-only v1) |
| 17 | R-OPEN-REGISTER | `/auth/register` is OPEN public registration — the dashboard must NOT surface it; the inherited security flag from the UI finding | sub | MED | blocker-security-hygiene (the dashboard shows no register UI; flag the endpoint) |
| 18 | R-SESSION-SECURITY | 2FA (deferred to real money) + session/token handling for a money console (token in `localStorage`, like `fe/`) | sub | MED | deferred-at-points / security-forward |
| 19 | R-NOTIF-POLLING | live inbox updates — poll the worklist counts vs static-on-load + manual refresh (`fe/` polls `/users/me/notifications`) | sub | LOW | important-UX / deferrable |
| 20 | R-EMPTY-STATES | at points-scale the queues are ~empty → the dashboard's near-term value + the empty/inbox-zero UX | side | LOW | tied-to-rightsizing (deferrable) |
| 21 | R-READY-NOW | what's ALREADY build-ready: Board (`/admin/overview`), the Inbox triage (3 worklist fetches), the verdict/release/faucet/verify actions (founder-gated), `/auth/login`+`/auth/me`+capabilities | core | HIGH | (confirms the minimal v1 IS buildable now) |

---

## State Summary

- **Territory echo:** the dashboard pre-build readiness space (the design doc's reliance on the BUILT-vs-DESIGNED-NOT-BUILT backend + the open scope/security/stack decisions).
- **Purpose echo:** surface the ≥10+ pre-build items to resolve/fix/decide, each with relevance + a typed-essentiality sense, for the prioritized readiness list.

**Coverage map (per region):**
| Region | Coverage | Aggregate relevance |
|---|---|---|
| R-CORS / R-BUILD-STACK (the trivial build blockers) | confirmed | core |
| R-RIGHTSIZING / R-ESSENTIALITY-AXIS (the framing + the scale) | confirmed | core |
| R-RECORDING-SEEK (the player correctness gap) | confirmed | core |
| R-ENTITY-TASKS / R-ENTITY-USERS-DETAIL (missing endpoints) | confirmed | core |
| R-DISPUTE-LANE (the cheap scope-cut) | confirmed | core |
| R-AUTH-ENTRY / R-ACTION-GATING / R-READ-GATING (the multi-staff / MIGRATE cluster) | confirmed | core |
| R-ME-ROLE / R-VERIFY-CONTRACT / R-VERDICT-CONTRACT (the small fixes/verifies) | confirmed | core/sub |
| R-FORWARD-CAPS / R-MONEY-DISPLAY / R-OPEN-REGISTER (scope/hygiene) | confirmed | sub |
| R-SESSION-SECURITY / R-NOTIF-POLLING / R-EMPTY-STATES (deferrable) | confirmed | sub/side |
| R-READY-NOW (what's already buildable) | confirmed | core |

**Confirmed-PRESENT (build-ready now — sharpens the minimal v1):** the Board (`/admin/overview`), the Inbox triage (the 3 typed worklist fetches + the recording stream + the extraction drill-down), the verdict/release/faucet/verify action POSTs (founder-gated), `/auth/login` + `/auth/me` + the capability set. → **the founder-only Board + Inbox v1 is buildable TODAY** with no backend work except CORS.

**Confirmed-ABSENT (the gaps):** `/admin/tasks*` (no Tasks backend); `/admin/users/{id}` (no user-detail); the invite/accept-invite endpoint; the dispute entity/endpoint/action; per-read + per-action capability gating (the MIGRATE); `role` on `/auth/me`; HTTP range on `/recording`; the forward capabilities; 2FA.

**Concept-names list (provenance → trace#):**
- *the solo-founder lens* (#3, #4, #9, #11, #12) — the single re-rater: at solo scale (founder = the only staffer = admin), the multi-staff blockers (invite, per-read/action gating, /me-role) collapse to DEFERRED; the real v1 blockers are a small set.
- *typed essentiality* (#4) — not one scalar: blocker-build / -correctness / -security / important / deferrable, × the solo-now vs first-hire context.
- *the minimal v1* (#3, #21) — the founder-only Board + Inbox over the built reads/actions; buildable today bar CORS.
- *the cheap cuts* (#6, #7, #8) — Tasks page, user-detail, dispute lane: cut from v1 (no backend) rather than build.
- *the genuine correctness gap* (#5) — recording-seek: the one gap that degrades the CORE loop even for the solo founder.
- *the MIGRATE dependency* (#11, #12) — real role-separation (per-read/action capability gating) is the deferred Phase-2 the multi-staff items all wait on.

**Frontier flags (for sensemaking):**
- **F-1 (CENTER — the re-rater):** the SOLO-FOUNDER LENS + the typed essentiality (#3, #4). Resolve first — it re-rates everything: which items are TRUE v1 blockers vs which are first-hire-deferred. The list's value depends on this lens.
- **F-2 (the true v1 blockers):** the small set that blocks even the founder-only v1 (#1 CORS, #2 build-stack, #5 recording-seek, + the cut-decisions #6/#7/#8). These are what "before moving forwards" actually means now.
- **F-3 (the scope cuts):** dispute lane (#8), Tasks page (#6), user-detail (#7), forward caps (#15), multi-coin (#16) — what's CUT from v1 (cheap) vs built.
- **F-4 (the deferred multi-staff cluster):** invite (#9), action-gating (#11), read-gating (#12), /me-role (#10) — all wait on the first hire / MIGRATE; deferred-but-named.
- **F-5 (the verify/security items):** the action contracts to confirm (#13, #14), the open-register hygiene (#17), 2FA (#18) — small verifies + deferred security.

**Workspace-populated status:** `{populated: true, extent: "the design doc's reliance on the grep-confirmed backend surfaced; the gaps + decisions enumerated as 21 items across 16 regions; the solo-founder-lens re-rater + the minimal-v1 + the cheap-cuts centered"}`.

**Recency distribution (descriptive):** R-CORS/R-ME-ROLE/R-ENTITY/R-RECORDING/R-GATING = the just-grep-confirmed code (newest); R-RIGHTSIZING/R-ESSENTIALITY/R-AUTH-ENTRY = the design + role-authority findings; R-NOTIF/R-EMPTY = `source: none` (possibility). Recency not used to weight relevance.

---

## Telemetry

- Mode: artifact + possibility (dual) · entry: signal-first.
- Cycles: 16 regions · items enumerated: 21 · core: 13 · sub: 6 · side: 1 · umbrella: 0.
- Sub-phase (boundary-discovery): not fired (explicit-bounded).
- Convergence: territory swept at identity resolution; a second sweep surfaced #21 (the confirmed-present "ready now" set — which sharpens the minimal v1) + #17 (open-register hygiene), both added.
- `items_with_mtime`: ~13 (code-backed gaps) · `items_without_mtime`: ~8 (decisions/possibility).
- Workspace-overload: not triggered.
- Failure modes checked: Missed-relevance (mitigated — surfaced the solo-founder LENS that re-rates the whole list + the recording-seek gap a feature-list reading misses); Over-coverage (avoided — the true-v1 blockers core, the deferred multi-staff cluster sub); Territory-mis-binding (held to pre-build readiness; did NOT re-open the UI design or the role/capability backend — surfaced their GAPS); Interpretive-overstep (avoided — the essentiality ratings named as EARLY senses + the lens as F-1 to resolve, not adjudicated).
- **Self-assessment: PROCEED** — the pre-build field is enumerated (21 items > the ≥10 floor) + code-grounded; the center (the solo-founder lens re-rater · the small true-v1-blocker set · the cheap scope cuts · the deferred multi-staff cluster · the typed essentiality) is surfaced and handed to sensemaking as F-1…F-5.
