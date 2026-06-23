# Innovation — dashboard pending-backends shape

## User Input

```text
devdocs/inquiries/2026-06-22_20-41__dashboard-pending-backends-shape/_branch.md
CONSUME (same folder): sensemaking.md (SV6) + decomposition.md (3 build-pieces) + surfacing.md.
STRUCTURAL layer — generate non-obvious MOVES/REFRAMES on the activation MAP. Sharpen/harden/
right-size, grounded in the confirmed code. NOT re-opening dispute-meaning/role-authority/UI.
7 pre-seeded mechanisms M1-M7 (read-view-dominant / name-don't-abstract / claim-ledger-first /
invite-reuses-machinery / triggers-are-detectable / contrarian-reject / build-cards). Assembly
target: do M1+M3+M4+M7 compose into "the hard part isn't the 4 backends — it's the 1 REVERSE-
resolve money event; everything else is a read-view or a near-copy"?
(Full mechanism briefs + prior-art are in the skill invocation.)
```

---

## Seed + Methodology-Mode Consideration

**Seed (type: dissatisfaction + gap):** the SV6 activation map is correct but its framing ("4 pending backends, 2 cheap, 2 deferred") still reads as four roughly-comparable build jobs. The dissatisfaction: the map under-states how much of the surface collapses to one cheap pattern + a few near-copies, and over-states the deferred mass. The gap: the deliverable's real *shape* (trigger-keyed build-cards) isn't yet named.

**Methodology-mode consideration (Phase-1 requirement):**
- **Inherited mode:** Standard default (balanced 4G+3F; the seed says "sharpen/harden/right-size… generic/focused/contrarian per mechanism" — elaborate the committed direction with full coverage).
- **Alternative mode named:** Contrarian-rethink (Framer-weighted) — challenge the SV6 spine itself.
- **What follows under the alternative:** a Framer-heavy run would foreground the inversions (dashboard-is-premature; build-all-now; cost-drives-timing) and treat the SV6 map as a candidate to invalidate rather than to sharpen.
- **Decision:** **default (Standard).** Reason: the seed explicitly requests balanced generic/focused/contrarian coverage across all 7 mechanisms, AND the contrarian-rethink content is already represented as M6 (the inversion mechanism) inside the balanced run — so the alternative's value is captured without switching modes. `Methodology-mode-alternative-marked-inapplicable: the contrarian-rethink stance is folded in as M6 within the balanced run; the seed's explicit per-mechanism generic/focused/contrarian structure is the Standard-default shape.`

---

## Generate (7 mechanisms × generic / focused / contrarian)

### M1 — The read-view is the dominant shape (Combination / Lens-shift)
- **Generic:** Most admin dashboards are mostly read surfaces with a few action buttons; the "backend work" is dominated by list/detail views, not by net-new mechanics.
- **Focused:** The read-view pattern (`list_users` mirror) covers FOUR surfaces, not two: Tasks + user-detail + role-DISPLAY (rides `UserRow`/`UserDetail`) NOW, and the dispute-LANE later (a worklist over the new entity). So of the dashboard's pending surface, only three things are genuinely-new: the ACTIONS — invite, role-grant, dispute-resolve. **Reframe: "4 backends, 2 cheap" → "1 read-view pattern covering most of the surface + 3 new actions."**
- **Contrarian:** Isn't the read-view "dominance" just an artifact of counting UI panes, not work? Test: no — the *cost* concentrates the same way. A read-view is "write the `list_users` analog" (hours); the actions are where new state/ledger/token logic lives. The dominance is real in both surface-count AND cost-share.
- **5-test:** Novelty MED (recasts the count); Scrutiny SURVIVES (grounded in the decomposition's role-display + lane locations); Fertility HIGH (sets up the assembly claim); Actionability HIGH (build the read-view pattern once, apply 3-4×); Mechanism-independence YES (M7's build-cards reach the same split independently). → **ACTIONABLE.**

### M2 — Name the read-view pattern, don't abstract it (Absence-recognition / Domain-transfer)
- **Generic:** Recurring shapes deserve a *name* before they deserve a *framework*; naming buys legibility at zero abstraction cost.
- **Focused (patch-level absence):** The read-views share an exact idiom — `service(db,page,size)→(rows,total)` + subquery aggregates + a `*Row` schema + `require_operator`. Naming it "the admin read-view pattern" makes Tasks/user-detail/dispute-lane obviously-the-same-shape → cheaper to build + review.
- **Focused (redesign-level absence + "already-present-in-different-form"):** If the admin API were designed from scratch, a single parameterized `admin_list(entity, row_builder, filters)` factory might exist. BUT the project already expresses this pattern *in partial form* (each worklist service is a hand-written copy) — that's the deliberate state, not an absence to fill.
- **Contrarian (Constraint REMOVE-direction):** Remove the constraint "each list is hand-written" → a generic list-factory. Test → **reject at 3-4 instances**: FP1 (cheapest-correct) says a premature factory costs more than the copies + obscures the per-entity aggregates (Task's slots-count ≠ User's earned). The abstraction is a *graduation* if the list-count grows past ~5, not a now-move.
- **5-test:** Novelty LOW; Scrutiny SURVIVES; Fertility MED; Actionability HIGH (name it in the finding; flag the factory as a future graduation); Mechanism-independence YES. → **ACTIONABLE** (name-now) + the factory is **DEFERRED** (revival trigger: admin list-count > ~5).

### M3 — The Dispute entity ships without either resolve action (Absence-recognition / Constraint-manipulation) — *the sharpest move*
- **Generic:** Ship the *record* before the *workflow* — a system of record (log + view) is valuable before any automated resolution exists.
- **Focused:** Decompose P3 finer than entity→resolve. The cheapest dispute increment = **entity + a create(intake) + the lane (read)** = a pure **CLAIM-LEDGER**: the operator records a dispute and sees the lane, with ZERO money-mechanics. DEFLECT and REVERSE both defer. This de-placeholders the Disputes tab at near-read-view cost.
- **Constraint ADD-direction:** Add the constraint "the first dispute increment touches NO money path." → forces the claim-ledger shape (record-only); the money is handled out-of-band.
- **Constraint REMOVE-direction:** Remove the constraint "disputes must be resolvable in-app." → at points-scale the founder resolves the money BY HAND via the EXISTING `release`/`refund` paths (already built), using the ledger as the record. The in-app resolve action becomes a later graduation.
- **Contrarian:** Doesn't a record-without-resolution leave disputes "open" forever? Test: no — the founder closes them by hand (existing release/refund) and marks the entity's status; the ledger records the claim + the manual outcome. The *automated* DEFLECT/REVERSE is the graduation, not the record.
- **5-test:** Novelty HIGH (the surfacing/sensemaking treated the entity as gateway-to-resolution; this makes the entity a standalone record); Scrutiny SURVIVES (the manual release/refund paths exist); Fertility HIGH (shrinks the one expensive backend's first increment); Actionability HIGH; Mechanism-independence YES (both ADD and REMOVE constraint directions reach it). → **ACTIONABLE** (re-test trigger: this recasts sensemaking AC-2's "REVERSE is the expensive nucleus" — still true, but the *first* dispute increment is now near-read-view, deferring even DEFLECT).

### M4 — Invite reuses the register/token machinery, but is its own endpoint (Domain-transfer / Combination)
- **Generic:** New flows that resemble existing ones should reuse the *machinery*, not *overload the existing entry point* — shared mechanics, separate semantics.
- **Focused:** Invite = (create user → token → email) = the `register` shape, parameterized with (role, no-password, invite-template). Reuse `TokenPurpose`/`get_user_from_token`/`emailer` wholesale.
- **Contrarian-caution (the real harden):** Do NOT overload `register()` itself. Member-`register` likely carries side-effects a staff shell must not inherit — a seeded member wallet, member defaults, a welcome/onboarding path. Overloading would leak member semantics into staff accounts. So invite is its OWN endpoint that reuses the token+email *machinery*, not a `register(invite=True)` overload. **Sharpens AC-1 with a side-effect boundary.**
- **5-test:** Novelty MED; Scrutiny SURVIVES (the side-effect risk is real + grounded in how register flows accrete); Fertility MED; Actionability HIGH (a concrete "own-endpoint, reuse-machinery" rule); Mechanism-independence YES (combination + domain-transfer both land it). → **ACTIONABLE.**

### M5 — The triggers are detectable events, not vague "later" (Extrapolation / Lens-shift)
- **Generic:** "Deferred" is honest only when the activating event is *nameable*; otherwise it's "someday" (never).
- **Focused:** The referent-triggers are concrete detectable instances: FIRST-HIRE = the founder wanting to add a staff user (an action the founder initiates); FIRST-REAL-DISPUTE = a member contesting a verdict with no current handler (a member event with no code path today). Naming them as instances makes deferral *build-at-first-instance*, not calendar-vague.
- **Contrarian (extrapolate the heavy version, then reject):** Extrapolate → instrument the triggers (a "request access" form; a member "dispute this" button that fires the first-dispute signal). Test → **reject the instrumentation NOW**: over-engineered for a solo founder who *knows* when they hire / when someone complains; building trigger-detection UI is itself deferred work with no referent. **Keep** the insight (the triggers are nameable events); **drop** the instrumentation.
- **5-test:** Novelty MED; Scrutiny SURVIVES; Fertility MED; Actionability HIGH (state the triggers as events in the finding); Mechanism-independence YES. → **ACTIONABLE** (name the events) + instrumentation **RESEARCH-FRONTIER** (if the founder ever wants self-serve access/dispute intake).

### M6 — Contrarian-to-test-and-reject (Inversion) — *the frame-challenge*
- **(a) Generic inversion — BUILD-ALL-FOUR-NOW** (context is loaded): invert "defer P2/P3." Test → **reject**: P2/P3 have no referent (no staff, no disputes at points-scale). Building REVERSE money-code now = writing + testing + maintaining a ledger path with *nothing to exercise it* through inevitable schema churn before first use. Only the read-views have a live referent. Referent-gated deferral (FP2) holds.
- **(b) Focused inversion — DON'T-BUILD-THE-READ-VIEWS** (Board+Inbox suffices): Test → **reject**: the founder genuinely triages tasks/users daily; the read-views mirror a built pattern (cheap), de-placeholder 3 sections, and have a live referent. Cost/benefit clearly favors building. (Premature-ness applies to the FULL design, not the cheap read-views.)
- **(c) System-level inversion (depth-check) — INVERT THE TIMING DRIVER:** Level-1: "build cheap things first" → "build needed things first." Level-2 (system): the driver of timing is NOT cost but **referent-existence**; cheapness is a *tiebreaker among equally-needed things*, not the cause of ordering. This IS the SV6 spine — stated here as the inversion that generates it (cost-drives-timing → referent-drives-timing).
- **5-test (on c):** Novelty MED (names the spine's origin); Scrutiny SURVIVES (internal counter-examples from sensemaking AC-4: the cheap dispute-lane is timed late); Fertility HIGH; Actionability HIGH; Mechanism-independence YES (sensemaking reached it via Clean-Resolution-Trap). → **ACTIONABLE** (a + b recorded as tested-and-rejected; c confirms the spine).

### M7 — The deliverable is a trigger-keyed build-card set (Absence-recognition)
- **Generic:** A deliverable's *shape* should expose its load-bearing axes; a flat list hides them.
- **Focused (patch-level absence):** "Determine their shape + what's needed to make active" → per-backend a **BUILD-CARD** = {KIND · shape (endpoints/schema) · reuse→add ledger · activating trigger · verification criteria}. The flat "4 endpoint specs" hides the trigger + the reuse; the card shows both on its face.
- **Redesign-level + "already-present-in-different-form":** The dashboard ALREADY gestures at these cards — the `fe-admin/` NAV's "backend pending (…)" markers are proto-cards. The build-card formalizes what the placeholders already imply (each pending marker → a card with its trigger).
- **Contrarian:** Is a "build-card" over-structuring a simple ask? Test → no: the user asked for BOTH "shape AND what's needed to make active" — two fields per backend that a flat spec separates; the card co-locates them. It's the minimal shape that carries the ask, not extra.
- **5-test:** Novelty MED; Scrutiny SURVIVES; Fertility HIGH (the finding's output shape); Actionability HIGH; Mechanism-independence YES (M1's surface-split implies the same per-card structure). → **ACTIONABLE.**

---

## Inherited Frame Audit

- **Seed's central assumption:** the SV6 spine (COST⊥TIMING + referent-gated deferral; the 3-stage roadmap).
- **Challenge scan:** Does any candidate explicitly challenge it? **YES** — M6a (invert defer→build-all-now), M6b (invert build→don't-build-reads), M6c (system-level inversion of the timing driver). The frame is explicitly inverted and survives.
- **Firing condition:** the audit does **NOT fire** (the inherited frame has explicit challenges in the candidate set, each tested). No orchestration needed. Proceed to assembly.

---

## Assembly Check — the emergent architecture

Combining the ACTIONABLE survivors **M1 + M3 + M4 + M7**:

> **The hard part isn't the 4 backends — it's a single money event (REVERSE-resolve). Everything else is a read-view or a near-copy.**

The composition:
- **M1** collapses most of the surface to one read-view pattern (Tasks, user-detail, role-display now; the dispute-lane later).
- **M3** shrinks the one expensive backend's *first* increment to a near-read-view claim-ledger (entity + create + lane), deferring even DEFLECT — so "Disputes" is no longer a wall.
- **M4** confirms the invite/grant flow is near-copies of `register`/`reset_password` on a built seam.
- **M7** packages the whole thing as trigger-keyed build-cards.

What's left after the read-views + the near-copies + the claim-ledger peel away: exactly **one** genuinely-new, genuinely-hard artifact — the **REVERSE-resolve money event** (the `dispute_id`-keyed compensating counter-event + `DISPUTE_*` types on the `_SIGN` ledger). And *that* one has no referent at points-scale (no real disputes), so it's the most-deferred item too.

**Emergent value:** the map's true cost-shape is a long-tail with a single heavy point. This reframes the founder's question ("what's needed to make these active?") from "build 4 backends" to **"build 1 read-view pattern now (covers ~3 sections), keep 3 near-copies + a claim-ledger as trigger-keyed cards, and isolate the one real money-event for last — when there's finally a dispute to exercise it."** A "4 backends to build, all deferred" reading misses that the deferred mass is mostly near-copies + one isolated nucleus.

**Re-test trigger (M3 → sensemaking AC-2):** M3 recasts (does not contradict) AC-2 — REVERSE-resolve remains the expensive nucleus, but the *first dispute increment* is now the near-read-view claim-ledger, so the Disputes activation has THREE sub-increments (claim-ledger → DEFLECT-resolve → REVERSE-resolve), not two. Flagged for the Critique to confirm the claim-ledger-first increment is genuinely money-safe (the founder's manual release/refund is the interim resolution).

---

## Telemetry

- **Generators applied:** 4/4 (Combination M1/M4 · Absence-recognition M2/M3/M7 · Domain-transfer M2/M4 · Extrapolation M5).
- **Framers applied:** 3/3 (Lens-shift M1/M5 · Constraint-manipulation M3 [both ADD+REMOVE directions recorded] · Inversion M6 [depth-iterated to system-level at M6c]).
- **Convergence:** YES — M1 + M3 + M4 + M7 converge on the single-money-event-is-the-hard-part architecture (4 mechanisms → high confidence).
- **Survivors tested:** 7/7 mechanisms 5-tested; dispositions assigned (5 ACTIONABLE, 2 with DEFERRED/RESEARCH-FRONTIER sub-parts: the list-factory M2, the trigger-instrumentation M5).
- **Constraint-manipulation both-direction:** satisfied (M3 ADD = no-money-first → claim-ledger; REMOVE = no-in-app-resolve → manual release/refund).
- **Absence-recognition both-levels:** satisfied (M2/M3/M7 each carry patch-level + redesign-level + already-present-in-different-form).
- **Inversion depth-check:** satisfied (M6 iterated to the system-level timing-driver inversion).
- **Inherited Frame Audit:** did not fire (frame explicitly challenged by M6 + survived).
- **Failure modes observed:** none. (Not premature-eval: generate-then-test separated. Not single-mechanism: 7 applied. Not early-frame-lock: M6 challenged the frame after M1-M5. Not ungrounded: every move cites confirmed code. Not exhaustion: 5 ACTIONABLE. Not survival-bias: the uncomfortable M3/M6 tested with extra care.)
- **Overall: PROCEED** — full coverage + strong convergence + all survivors tested + one re-test trigger flagged for Critique (M3→AC-2).
