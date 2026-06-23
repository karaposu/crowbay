# Sensemaking — dashboard pre-build decisions

## User Input

Consume `surfacing.md` (21 items / 16 regions + F-1…F-5 + the confirmed-present/absent sets). STRUCTURAL layer (the pre-build readiness list; the UI design + role/capability backend are settled inputs, grep-grounded). Build the stable model SV1→SV6: a TYPED + LENS-FILTERED prioritization with a 5-tier scale (P0…P4). Resolve F-1 (the solo-founder lens + typed essentiality) · F-2 (the true v1 blockers) · F-3 (the scope cuts) · F-4 (the deferred multi-staff cluster) · F-5 (the verify/security items). [Full SHOULD-BE / SHOULDN'T-BE / PRESERVE in the invocation.]

---

## SV1 — Baseline Understanding

Before building the dashboard there's a pile of things to fix and decide — CORS, missing endpoints, the recording player, the invite flow, role-gating, disputes, 2FA, the build stack — and the user wants them listed with how essential each is.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints (grep-confirmed code reality):**
- C1 — **Build-ready now:** the Board (`/admin/overview`), the Inbox triage (the 3 typed `/admin/worklist/*` fetches + the recording stream + the extraction drill-down), and the verdict/release/faucet/verify action POSTs all EXIST. So the core console is wireable today.
- C2 — **CORS** allows only `:5173` + `:8080`; a new dashboard origin is blocked until added.
- C3 — **Missing endpoints** the design draws: `/admin/tasks*` (none — the Tasks page has no backend), `/admin/users/{id}` (none — only the list), the invite/accept-invite endpoint, the dispute entity/endpoint/action.
- C4 — **`/recording` has no HTTP range** → the player can't seek/scrub.
- C5 — **Gating is coarse + flat-list-based:** `require_operator` gates all `/admin` reads (= any staff role); the action POSTs gate on `OPERATOR_USER_IDS` directly (not capability). `/auth/me` has no `role`.
- C6 — **Solo-founder reality:** the founder is the only staffer and resolves to `admin` (via the `OPERATOR_USER_IDS`→`role=admin` backfill + break-glass). There is no second staffer, no moderator, no operator-who-isn't-the-founder.

**Key Insights:**
- K1 — **The solo-founder lens is the re-rater.** Because the only staffer IS the admin founder, every *multi-staff* concern (invite, per-read gating, per-action gating, role-on-`/me`-for-others) is MOOT NOW. A flat "everything is essential" list is an over-scoped fear-list; the lens makes it honest.
- K2 — **"Essential" = TYPE × LENS**, not one scalar. The *type* says what kind of blocker (build / correctness / scope-decision / security); the *lens* says for whom/when (founder-only-v1 vs first-hire).
- K3 — **The true v1 blocker set is SMALL.** The founder-only Board+Inbox v1 needs only: CORS, a build-stack decision, the recording-seek call, and confirming the action contracts — plus a handful of scope-cut decisions.
- K4 — **Most "gaps" are resolved by CUTTING, not building.** The Tasks page, user-detail, dispute lane, forward caps, multi-coin — the right move for v1 is *cut/defer*, which is cheap and correct (they have no backend / no scale need).
- K5 — **Recording-seek is the one gap that bites even the solo founder.** It degrades the highest-frequency loop (watch→rule). Unlike the multi-staff gaps, the lens does NOT excuse it — it's a genuine P1 call.
- K6 — **The dashboard is NOT premature** (a possible objection): the reads + actions already exist, so the minimal v1 is cheap. But it MUST be scoped to founder-only, not the full design doc.

**Structural Points:**
- S1 — The 5-tier scale: **P0** blocker-build · **P1** blocker-correctness (v1) · **P2** v1-scope-cut-decision · **P3** first-hire-deferred · **P4** security-forward/deferrable.
- S2 — The two lenses the list is filtered by: **founder-only-v1** (now) and **first-hire** (the deferral horizon).
- S3 — The deliverable: each item = (what to resolve/fix/decide) + (type) + (tier) + (lens), so the rating is legible, not a bare number.

**Foundational Principles:**
- P1 — Scope v1 to what already works + a minimal gap-fill; defer everything multi-staff to the trigger that makes it real (the first hire).
- P2 — Prefer *cut/defer* over *build* for any gap with no backend and no present need.
- P3 — Don't let the lens excuse a gap that hits the CORE loop (recording-seek).
- P4 — Ground every rating in built-vs-confirmed reality, not in the design doc's aspiration.

**Meaning-Nodes:** the solo-founder lens · typed essentiality (TYPE × LENS) · the 5-tier scale · the small true-v1-blocker set · cut-don't-build · founder-only-v1-vs-first-hire.

### SV2 — Anchor-Informed Understanding

The naive "pile of things to fix" is misleading on two counts. First, **most of the pile isn't essential for the build you'd actually do first** — at solo scale the founder is admin-and-only-staffer, so the invite flow, role-gating, and role-on-`/me` are all *first-hire* concerns, not v1 blockers. Second, **several "gaps" should be cut, not built** (the Tasks page and dispute lane have no backend; cutting them is correct, not a compromise). What's left as genuinely "before moving forwards" is small: CORS, the build-stack choice, the recording-seek call, and confirming the action contracts. So the list is **typed and lens-filtered**, and the honest headline is: *the founder-only v1 is cheap and buildable now; the scary stuff is deferred.*

*Meta-inspection (H4/H5): "the solo-founder lens", "typed essentiality", "the 5-tier scale", "cut-don't-build" — real distinctions or gloss? Tested below. H5: built from the whole confirmed backend + the diamond, not a few examples — low specific-vs-pattern risk.*

---

## Phase 2 — Perspective Checking

- **Technical:** the v1 wiring is a static vanilla-JS app calling existing endpoints; the only backend touch needed for v1 is CORS (one list edit) and *optionally* recording-range. The missing endpoints (tasks, user-detail, invite, disputes) are real absences — but the design's v1 doesn't need them if scoped right.
- **Human/Operator (the founder):** the founder wants to triage proofs/releases/extractions in a browser instead of by hand. That's exactly the Board+Inbox, which works today. They do NOT need to "manage staff" (there are none) or browse a Tasks admin page (the member client + DB suffice) for v1.
- **Strategic/Long-term:** scoping v1 to founder-only doesn't waste work — the *same* Board+Inbox is the spine; the P3 items (invite, gating, role-on-/me) bolt on at the first hire without rework (the capability shim + EXPAND already made that seam). So the lens is not a shortcut that costs later — it's the correct sequencing.
- **Risk/Failure/Security:** the one real *now* risk is the recording-seek degradation (the core loop). The moderator-sees-money risk (coarse read gating) is real but **has no referent yet** (no moderator) → P3. The open `/auth/register` is a backend hygiene flag, but the dashboard simply not showing a register button neutralizes the UI side → P4. 2FA is deferred (points-scale).
- **Resource/Feasibility:** the P0+P1 set is hours, not weeks (CORS + a stack decision + maybe a range handler + a couple of contract checks). The P2 cuts are *decisions* (free). The P3 cluster is the expensive part — and it's deferred. So the prioritization makes the build cheap.
- **Definitional/Internal-consistency:** does "the dashboard is buildable now" contradict the UI finding's "build deferred"? No — it refines it: the finding deferred the *full* dashboard; this says the *founder-only minimal v1* is cheap-and-now, and the deferred parts are exactly the finding's first-hire/real-money triggers. Consistent.
- **Frame-exit completeness (gating fires — inherited multi-value term "essential"/"blocker"):** "blocker" is used across distinct values (build / correctness / scope / first-hire / security). Existence-enumeration: a "blocker" referent splits by (TYPE: build/correctness/scope/security) × (LENS: now/first-hire). Role-assessment: collapsing them to one scalar HIDES the lens (the load-bearing distinction) → re-locate "essential" to the typed-×-lens model, not a single rank. Verdict-rigor: "the multi-staff gaps are P3 not v1-blockers" survives — they have no referent at solo scale; the counter (someone might hire tomorrow) is handled by NAMING them P3 (deferred-but-listed), not omitting them.

### SV3 — Multi-Perspective Understanding

Every perspective reinforced the same shape: **the pre-build list is a typed (P0-P4), lens-filtered (now/first-hire) prioritization, and the honest result is a SMALL v1-blocker set + a set of cheap scope-cuts + a named-deferred multi-staff cluster.** The dashboard is not premature (the spine exists); it must be scoped to founder-only. The one gap the lens does NOT excuse is recording-seek (the core loop). No perspective forced a flat "everything essential" list — that was actively rejected as the fear-list anti-pattern.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 (F-1, CENTER) — Is "essential" one scalar, or typed × lens-filtered?
**Strongest counter-interpretation:** the user asked for "how essential" — a single 1-to-5 rank per item is the simplest, most legible answer.
**Why the counter fails (structural grounds):** a single scalar must *collapse* two independent axes — what KIND of blocker (a build blocker vs a security concern vs a scope choice are not comparable on one ruler) and for WHOM/WHEN (a thing that blocks a second hire is not "essential" for a founder-only build). Collapsing them produces a *wrong* rank: per-read gating would score "high security risk" (scalar) yet is *moot now* (no moderator). The lens is the load-bearing distinction; a scalar hides it.
**Confidence:** HIGH (the moderator-sees-money item is a concrete proof: high-on-paper, zero-referent-now).
**Resolution:** essentiality is **TYPE × LENS**, expressed as a **5-tier scale** — **P0** blocker-build · **P1** blocker-correctness-v1 · **P2** v1-scope-cut-decision · **P3** first-hire-deferred · **P4** security-forward/deferrable — with each item also carrying its lens (now vs first-hire).
**What is now fixed?** the rating model (5 tiers, typed, lens-filtered); the two lenses (founder-only-v1 / first-hire).
**What is no longer allowed?** a flat single-scalar ranking; rating multi-staff gaps as v1-essential.
**What now depends on this choice?** every item's tier; the headline (small v1 set + deferred cluster); the cut-vs-build calls.
**What changed in the model?** "a pile of essential fixes" → "a typed, lens-filtered prioritization where most of the pile is deferred."

### Ambiguity 2 (F-2) — What is genuinely "before moving forwards" (the v1 blocker set)?
**Strongest counter:** the whole design doc must be backed before building — all the endpoints, the invite, the gating.
**Why it fails:** the *founder-only* v1 (the Board + Inbox over the existing reads/actions) needs none of the multi-staff backend; it works today with the founder as admin. The only genuine "can't proceed" items are tiny.
**Confidence:** HIGH (C1 — the reads/actions exist; C6 — the founder is admin).
**Resolution:** the **true v1 blocker set** = **P0**: CORS (add the origin) + the build-stack decision (`fe-admin/` reusing `fe/`'s `api()`); **P1**: recording-seek (decide range-vs-no-seek — it hits the core loop) + confirm the verdict/verify action contracts (blocks those panes). That's it for "before moving forwards."
**What is fixed?** the small P0+P1 set is the real pre-build gate.
**No longer allowed?** treating the missing tasks/invite/dispute backend as v1 blockers.

### Ambiguity 3 (F-3) — The missing endpoints: build them, or cut from v1?
**Strongest counter:** the design has a Tasks page, a user-detail, a dispute lane — build the endpoints so the dashboard matches the design.
**Why it fails:** matching the *full* design is not the v1 goal; the Tasks page + dispute lane have NO backend and NO present need (the founder can see tasks via the DB/member client; there are no disputes at points-scale). Building them now is premature; cutting them is cheap AND correct.
**Confidence:** HIGH.
**Resolution:** **P2 — scope-cut decisions (lean CUT/defer):** Tasks page → CUT (no backend); user-detail → CUT (the Users list suffices for v1); dispute lane → CUT (un-built, no referent); forward caps → DROP from v1's gating table; multi-coin → POINTS-ONLY display. (`/me`-role sits at the P2/P3 border — add-now is cheap, or derive the founder's grouping from capabilities.)
**What is fixed?** v1 = Board + Inbox (verdict/extraction/release lanes) + Users LIST + Money/faucet; the rest cut.
**No longer allowed?** building tasks/dispute/invite backend for v1.

### Ambiguity 4 (F-4) — The multi-staff cluster: v1 blocker or first-hire-deferred?
**Strongest counter:** role-gating and the invite flow are core to the "ops console" — without them it's not really role-scoped.
**Why it fails:** role-scoping has NO referent until there's a second staffer; at solo scale the founder-admin sees-and-does everything correctly. The seam to add them later is already built (the capability shim + EXPAND), so deferring costs no rework.
**Confidence:** HIGH.
**Resolution:** **P3 — first-hire-deferred (named, not omitted):** the invite/accept-invite endpoint; per-read capability gating (moderator-sees-money); per-action gating (the MIGRATE — cut `OPERATOR_USER_IDS` gates to `require_capability`); role-on-`/me`-for-others. All listed with the lens "first hire."
**What is fixed?** these are P3, deferred to the first hire; listed so they're not forgotten.
**No longer allowed?** building them for the founder-only v1.

### Ambiguity 5 (F-5) — The verify/security items: now or deferred?
**Strongest counter:** it's a *money* tool — security (2FA, closing the open register) must be in before any build.
**Why it's mostly deferrable:** at points-scale (test currency, solo founder) the threat surface is low; 2FA is correctly deferred to real money (the finding's trigger). The open `/auth/register` is neutralized on the UI side by simply not showing a register button (already a design commitment); closing the endpoint is a backend flag, deferred. The action *contracts*, by contrast, must be confirmed (they're P1, blocking the panes).
**Confidence:** HIGH (points-scale lowers the security urgency; the contracts are wiring-blockers).
**Resolution:** **P4 — security-forward/deferrable:** 2FA (real-money trigger); open-register hygiene (UI shows no register now; close the endpoint later); notifications/polling (manual refresh is fine for v1); empty-states (design the inbox-zero state — small). The action-contract *confirmation* is **P1** (not P4) — it blocks wiring.
**What is fixed?** the security items are P4-deferred; the contract-confirmation is P1.

### SV4 — Clarified Understanding

The pre-build list is a **typed (P0-P4), lens-filtered (founder-only-v1 / first-hire) prioritization.** The honest result: **P0** = CORS + build-stack; **P1** = recording-seek + the action-contract confirmations; **P2** = the v1 scope-cuts (Tasks/user-detail/dispute/forward-caps/multi-coin, lean cut; `/me`-role borderline); **P3** = the deferred multi-staff cluster (invite/per-read-gating/per-action-gating/role-for-others); **P4** = the deferred security (2FA/open-register/notifications/empty-states). The takeaway: the founder-only Board+Inbox v1 is cheap and buildable now; the dashboard is not premature but MUST be scoped founder-only. Five ambiguities resolved (all HIGH). Preserved decisions: recording-seek (range-now vs no-seek-v1); the exact v1 cut; `/me`-role (add vs derive); the build-stack location; notifications (poll vs manual).

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:**
- Essentiality = TYPE × LENS, a 5-tier scale (P0…P4) + the founder-only-v1 / first-hire lens.
- P0 = CORS + build-stack. P1 = recording-seek + the action contracts. P2 = the v1 scope-cuts. P3 = the multi-staff cluster (deferred). P4 = the security-forward items (deferred).
- v1 scope = founder-only Board + Inbox (verdict/extraction/release) + Users LIST + Money/faucet; Tasks page / user-detail / dispute lane CUT.
- The dashboard is not premature; the spine exists; the P3/P4 seams are already built (the capability shim + EXPAND).

**Eliminated:** a flat single-scalar essentiality; rating multi-staff gaps as v1 blockers; building the tasks/dispute/invite backend for v1; treating the dashboard as premature; silently accepting the recording-seek gap.

**Viable (open flags):** recording-seek (add range now vs accept no-seek v1); the exact v1 cut (Tasks/user-detail fully out, or list-only); `/me`-role (add now vs derive from capabilities); the build-stack location (`fe-admin/` vs `fe/admin/`; share vs copy `api()`); notifications (poll counts vs manual refresh).

### SV5 — Constrained Understanding

The list is now a **fixed-shape, typed, lens-filtered prioritization**: a small P0+P1 build-gate, a set of P2 cut-decisions, a named P3 deferred cluster, and P4 deferred security. The open flags are isolated and decision-shaped (range-now-or-not, exact cut, /me-role, stack location, notifications) — they refine items within the tiers; they don't move the tier structure.

---

## Phase 5 — Conceptual Stabilization

Model fit: every perspective (technical/operator/strategic/security/feasibility/definitional/frame-exit) reinforced the typed-×-lens prioritization with the small-v1-gate headline; no perspective forced a flat list or a "premature" verdict. The one genuine tension (a money tool needs security-first) resolved cleanly via the points-scale lens (security-forward = P4-deferred), not a model break — except the action-contracts, which correctly land at P1 (wiring-blockers). No Accommodation trigger.

### SV6 — Stabilized Model

**The pre-build readiness list is a TYPED (P0-P4), LENS-FILTERED (founder-only-v1 / first-hire) prioritization — and the honest headline is: the founder-only Board+Inbox v1 is buildable now with a SMALL gate; most of the scary gaps are deferred.**

**The essentiality model (answers "how essential"):** not one scalar. Each item carries a **TYPE** (build / correctness / scope-decision / security) and a **LENS** (now = founder-only-v1, or first-hire), collapsed into a **5-tier scale**:

- **P0 — blocker-build (resolve BEFORE any build):** ① **CORS** — add the dashboard dev origin to `CORS_ORIGINS` (or serve on `:8080`); trivial. ② **Build-stack decision** — `fe-admin/` (sibling) reusing `fe/`'s `api()`/refresh/token plumbing; a decision, not work.
- **P1 — blocker-correctness for v1 (resolve before wiring the affected pane):** ③ **Recording-seek** — `/recording` has no HTTP range, so the player can't scrub the proof; this degrades the *core* verdict loop even for the solo founder → decide **add range support** (StreamingResponse + Range) **vs accept no-seek for v1**. ④ **Action contracts** — confirm the exact bodies before wiring: the verdict `{outcome}` enum + the held-vs-released (`auto_release`) branch; the extraction verify/attributes schema. Unconfirmed → the verdict + extraction panes can't be built correctly.
- **P2 — v1 scope-cut decision (decide IN/OUT; lean CUT):** ⑤ **Tasks page** — no `/admin/tasks` backend at all → CUT from v1. ⑥ **User-detail** — no `/admin/users/{id}` → ship the Users LIST only, cut the detail. ⑦ **Dispute lane** — fully un-built → CUT (cheap + correct; no referent). ⑧ **Forward capabilities** (resolve_dispute/invite_staff/admit_task) — not in the vocabulary → DROP from v1's gating table. ⑨ **Multi-coin vs points** — → POINTS-ONLY display for v1. ⑩ **`/me`-role** (border P2/P3) — add `role` to `/auth/me` now (cheap) **vs** derive the founder's sidebar grouping from capabilities.
- **P3 — first-hire-deferred (required before a SECOND staffer, NOT before v1; named so they're not forgotten):** ⑪ the **invite/accept-invite** endpoint (no second staffer can be created without it); ⑫ **per-read capability gating** (coarse `require_operator` → a moderator would see the money overview — but there is no moderator yet); ⑬ **per-action capability gating** (the MIGRATE — cut the `OPERATOR_USER_IDS` action-gates to `require_capability`, else a roled non-list staffer 403s their own actions).
- **P4 — security-forward / deferrable (real but deferred at points-scale):** ⑭ **2FA** (deferred to the real-money trigger); ⑮ **open `/auth/register` hygiene** (the dashboard shows no register UI now — already committed; close/scoping the endpoint is a backend flag, deferred); ⑯ **notifications/polling** (poll the worklist counts is nice-to-have; static-on-load + manual refresh suffices for v1); ⑰ **empty/inbox-zero states** (at points-scale the queues are ~empty — design the empty state; small).

**The lens (answers "how essential, for whom"):** the founder is the only staffer and is admin, so all of **P3** is MOOT NOW and real only at the **first hire**; the capability shim + the role-authority EXPAND already built the seam, so deferring P3 costs no rework. This is what makes the list honest rather than an over-scoped fear-list.

**The v1 cut (the practical answer):** v1 = the **founder-only Board + Inbox** (verdict / extraction / release lanes) + the **Users LIST** + **Money/faucet**, over the endpoints that already exist — gated only by CORS + the recording-seek call + the contract confirmations. Everything multi-staff (P3) and the secondary pages (P2 cuts) defer.

**Difference from SV1:** SV1 saw "a pile of essential fixes to do before building." SV6 sees a **typed, lens-filtered prioritization** where the genuine pre-build gate is SMALL (P0+P1 + a few P2 cut-decisions), the scary multi-staff gaps are all **P3 (first-hire-deferred, no rework cost)**, and the security items are **P4-deferred** at points-scale — the founder-only v1 is cheap and buildable now, scoped down from the full design.

**Preserved OPEN decisions (flags):** (1) recording-seek — add range now vs accept no-seek v1; (2) the exact v1 cut — Tasks/user-detail fully out vs list-only; (3) `/me`-role — add now vs derive from capabilities; (4) the build-stack location — `fe-admin/` vs `fe/admin/`, share vs copy `api()`; (5) notifications — poll counts vs manual refresh.

**Saturation:** perspective-saturated (technical/operator/strategic/security/feasibility/definitional/frame-exit converged on the typed-×-lens prioritization; no new anchor TYPES in the last two). Ambiguity-resolution: 5/5 (all HIGH); 5 flags OPEN. SV1→SV6 delta: large (flat pile → typed lens-filtered prioritization with a small v1 gate). Anchor diversity: constraints (confirmed code) + insights + structural points + principles + meaning-nodes from ≥6 perspectives.
