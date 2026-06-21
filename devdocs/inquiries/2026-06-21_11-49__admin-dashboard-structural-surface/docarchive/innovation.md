# Innovation — Admin Dashboard structural surface

## User Input

Consume sensemaking.md + decomposition.md + surfacing.md. STRUCTURAL layer — non-obvious MOVES/REFRAMES on the gate-capability model (P1 gate-seam / P2 re-homing / P3 release / P4 dispute+_SIGN landmine / P5 admission / P6 audit-face / P7 row-consistency). Sharpen/harden/right-size, grounded in the codebase + security/API prior-art. [7 named generation targets + prior-art in the invocation.] Do NOT re-open the dashboard/role MEANING.

**Methodology mode (seed-time):** inherited = Standard-default (elaborate the settled structural model) with a Framer lean (the seed explicitly asks for contrarians-to-test). Alternative considered = Contrarian-rethink (Framer-heavy) — would treat the gate-capability itself as the thing to invalidate; REJECTED as the run mode (the capability model is settled by sensemaking + the user wants to HARDEN it, not re-litigate it), but its spirit is honored by running the two contrarians (M6, M7) explicitly. Decision: **Standard-default + 2 explicit contrarians.**

---

## M1 — The action→role map as a DECLARATIVE REGISTRY (P1)
*(absence-recognition + domain-transfer from RBAC policy-as-data / capability tables)*

- **Generic:** make authorization DATA, not code — a single `ACTIONS` registry where each row declares `(action, required_role)`. `require_role` reads the registry; no inline checks anywhere.
- **Focused (codebase):** a ` d` keyed by an `AdminAction` enum (e.g., `VERIFY_PROOF→moderator`, `RELEASE_PAYMENT→operator`, `RESOLVE_DISPUTE→operator`, `GRANT_POINTS→admin`, `EXTRACT_ATTRS→moderator`, `FLAG_TASK→moderator`, `RESOLVE_DRAFT→operator`, `VIEW_MONEY→admin`). `require_role(user, AdminAction.X)` looks up the row. The registry is the action→role map the sensemaking named, MADE CONCRETE — and it is *extensible by row* (the generative rule from the roles finding).
- **Contrarian:** DON'T centralize — let each service hard-code its own role inline (status quo, ×N). Tested → REJECT: that IS today's duplicated-gate debt the decomposition flagged (the "forgot to gate an action" hidden coupling); a registry is the structural cure.
- **5-test:** Novel? (vs today's flat duplicated gate — yes, structurally). Survives scrutiny? (the registry is the single enumerated source → adding an action FORCES a row → no ungated action can ship silently). Fertile? (the row later carries `audit_weight` + `maker_checker_partner` + `read_tier` — one table, many readers: gate, audit-face, docs). Actionable? (a dict + an enum — small). Mechanism-independent? (absence-recognition AND domain-transfer both land here → robust).
- **Disposition: ACTIONABLE.** The registry is the structural form of P1's spine; it dissolves the decomposition's "map-enumeration" hidden assumption by making the map the literal single source.

## M2 — The `_SIGN` landmine as a TOTALITY INVARIANT (P4)
*(constraint-manipulation ADD + inversion)*

- **Generic:** make the dangerous coupling LOUD — the system refuses to start (or a test fails) if any `PaymentType` is missing from `ledger._SIGN`.
- **Focused (codebase):** a module-load assert / a unit test that iterates `PaymentType` and asserts every member is a key in `_SIGN` (the settlement-engine finding ALREADY named this invariant — this innovation promotes it from "named" to "enforced"). Then adding `DISPUTE_DEBIT/DISPUTE_CREDIT` to the enum without a `_SIGN` entry fails IMMEDIATELY and visibly, not silently in a balance read three screens away.
- **Inversion:** today's implicit assumption = "the author will remember to update `_SIGN`." Inverted = "the author will FORGET; the system must catch it." System-level: the `_SIGN` dict should not be a hand-maintained parallel list at all → it could be a property ON the `PaymentType` enum (each member declares its sign), making omission structurally impossible. (Stronger variant; flagged.)
- **5-test:** Novel? (promotes a named-but-unenforced invariant to enforced — yes). Survives? (the decomposition's HEADLINE coupling becomes a caught error, not a silent corruption of the built R1 solvency reads). Fertile? (the enum-carries-its-sign variant generalizes — sign becomes intrinsic). Actionable? (a 3-line test, today). Independent? (constraint-ADD and inversion both reach it).
- **Disposition: ACTIONABLE** (the test now) **+ DEFERRED** (the enum-carries-sign refactor; revival = when the next PaymentType is added). This is the single highest-value hardening in the inquiry — it defuses P4's landmine.

## M3 — The DISPUTE as a COMPENSATING SETTLEMENT, not a new money path (P4)
*(domain-transfer from the project's OWN settlement engine)*

- **Generic:** disputes aren't a new transfer system — they're another settlement OUTCOME, reusing the engine.
- **Focused (codebase):** the settlement engine already has `close_out` (refund the undrawn remainder) and `REFUND` and the exactly-once `Settlement(jump_id UNIQUE)` + the row-lock + the conservation check. Model dispute-resolution as **appending a compensating settlement**: the `DISPUTE_DEBIT/DISPUTE_CREDIT` pair is emitted THROUGH the engine's primitives (same row-lock, same conservation discipline), keyed by a `dispute_id` the way settlement is keyed by `jump_id`. The loss-bearer×beneficiary choice becomes "which two accounts the compensating pair moves between." Disputes inherit exactly-once + conservation + atomicity for FREE.
- **Contrarian:** a free-standing dispute money-path with its own logic (the naive P4). Tested → REJECT: it would re-implement (and risk diverging from) the exactly-once + conservation guarantees the engine already provides; the anti-god-mode invariant + the `_SIGN` correctness are exactly what the engine protects.
- **5-test:** Novel? (reframes P4 from "build a transfer system" to "add a settlement outcome" — yes). Survives? (strongest objection: a dispute can move money between DIFFERENT parties than a normal settlement (system→jumper), but the engine's primitives are account-agnostic — record_payment takes any user_id; the balanced pair nets zero → conservation holds). Fertile? (every future money-mutation becomes "a settlement outcome", a unifying pattern). Actionable? (reuse `record_payment` + a `Dispute` keyed like `Settlement`). Independent? (domain-transfer; and the assembly check below re-derives it from M2's conservation lens).
- **Disposition: ACTIONABLE.** This is the move that SHRINKS P4 from "40%-of-risk new subsystem" (decomposition's balance flag) to "an outcome on the engine we already trust." The headline coupling is tamed by REUSE.

## M4 — The gate as a SEAM that wraps `OPERATOR_USER_IDS`; defer the STORE (P1)
*(constraint-manipulation REMOVE — separate the seam from the schema)*

- **Generic:** ship the role SEAM without the role STORE — `require_role` exists everywhere now; `User.role` migrates later.
- **Focused (codebase):** `require_role(user, action)` resolves the user's role from a thin function `role_of(user)` that, NOW, returns "all roles" for anyone in `OPERATOR_USER_IDS` and "member" otherwise (founder = all roles). The action→role map (M1) + the seam ship immediately, with ZERO migration; the `User.role` column replaces `role_of`'s body at first-hire. The structural seam is real (every site calls `require_role`); the store is deferred.
- **Inversion:** assumption = "roles require a schema migration first." Inverted = "the seam can ship over the EXISTING flat store; the migration is a later swap of one function's body." System-level: role-resolution is an INDIRECTION (`role_of`), so the store behind it is swappable without touching any call site.
- **5-test:** Novel? (decouples the seam from the migration — yes, right-sizing). Survives? (at solo scale founder=all-roles is exactly today's reality; the seam adds the role VOCABULARY without premature schema). Fertile? (first-hire = change one function + add a column; no call-site churn). Actionable? (today). Independent? (constraint-REMOVE; aligns with the roles finding's "principle-now/enforce-at-first-hire").
- **Disposition: ACTIONABLE.** Lets P1 (the spine) ship NOW with no migration — the whole gate-capability becomes a no-migration change except where authorities genuinely need new state.

## M5 — Re-homing as a ROLE-AWARE PROJECTION, not N split endpoints (P2)
*(lens-shifting)*

- **Generic:** read-tiering = shape the RESPONSE by the caller's role, on shared endpoints, rather than minting admin-only twins.
- **Focused (codebase):** `GET /admin/overview` returns the money-positions+solvency ONLY when `role_of(user)` includes admin; for an operator it returns the activity/busyness slice; the projection function takes the role and includes/omits fields. One endpoint, role-shaped body — not `/admin/overview` + `/admin/overview-money`.
- **Contrarian:** split endpoints per tier (admin-only routes). Tested → REFINE (hybrid, per sensemaking): genuinely admin-only DATA (total money, system account, audit) is cleaner as its OWN admin-gated route; role-SCOPED worklists are cleaner as role-shaped shared endpoints. So: split the rare admin-only data; response-shape the worklists.
- **5-test:** Novel? (modest). Survives? (yes — avoids endpoint proliferation for the common case). Fertile? (the projection-by-role pattern reuses across all reads). Actionable? (yes). Independent? (lens-shift only → DEFERRED-leaning, but it's low-risk).
- **Disposition: ACTIONABLE (hybrid)** — response-shape the worklists; split-route the admin-only data.

## M6 — The UNIFIED worklist with a `kind` discriminator (P7/P3/P4/P5) — CONTRARIAN, tested
*(combination — tested against the built typed rows)*

- **Generic:** one `GET /admin/worklist` returning heterogeneous items with a `kind ∈ {verdict, extraction, release, dispute, flagged}`, role-filtered — one inbox per operator.
- **Test vs the built shapes:** the SHIPPED `VerdictQueueRow` (carries a proof ref) and `ExtractionQueueRow` (per-user proof count) are STRUCTURALLY HETEROGENEOUS — a unified item type would degrade to a lowest-common-denominator row or a polymorphic blob, LOSING the typed shapes R2 already built (and the proof-ref pattern P7 wants to preserve).
- **Disposition: REJECT as the data shape; REFINE into an INDEX.** Keep the N typed endpoints (honest to the built rows). Add a thin `GET /admin/worklist` *index* = per-kind COUNTS, role-filtered (this is what the built `Busyness` already computes — `pending_verdicts`, `pending_extractions`). So the "one inbox" intuition survives as a COUNTS index over typed queues, not a merged item stream. (ACTIONABLE as the index; the merge is rejected.)

## M7 — The /admin FAÇADE + per-task maker-checker-NOW — CONTRARIANS, tested to CONFIRM
*(inversion / lens-shifting — adversarial confirmation of settled commitments)*

- **/admin FAÇADE (invert F-1):** "relocate every operator action under `/admin` as the one true surface." Tested → REJECT (confirms the capability model): (a) the actions are domain mutations with domain transaction-homes + tests — a façade re-calls them, duplicating wiring; (b) the non-route callers (sweep, bot, clarifier fan-out) CANNOT be expressed as `/admin` routes at all; (c) the unifying property is "passes the gate," present regardless of URL. The façade survives ONLY as an optional thin OpenAPI-tag presentation layer, not the model.
- **per-task maker-checker NOW (invert the deferral):** "stamp `verified_by` and block the same user from releasing." Tested → REJECT for now (confirms the seam): the founder holds ALL roles at solo scale, so a per-task block would prevent the founder from operating; the roles finding deferred ENFORCEMENT to first-hire. Survives as a FORWARD seam (the `verified_by` stamp is cheap to add now as data; the BLOCK activates at first-hire).
- **Disposition:** both contrarians REJECTED-as-now → they CONFIRM the settled model (capability-not-place; per-role-now/per-task-forward). The `verified_by`-stamp-now / block-later split is a small ACTIONABLE refinement.

---

## Inherited Frame Audit

Seed central assumption = "the surface is a gate-capability (settled by sensemaking)." Is it challenged in the candidate set? YES — M7's /admin-façade contrarian explicitly inverts it (and is rejected on structural grounds, not precedent). Piece-level commitments: P4-as-new-path challenged by M3 (dispute-as-settlement); P1-needs-migration challenged by M4 (seam-without-store); N-endpoints challenged by M6. Audit does NOT fire (every load-bearing commitment has an explicit challenge in the set). Proceed.

## Assembly Check — the emergent architecture

Combine the survivors M1 + M2 + M3 + M4 (+ M5 hybrid, M6 index):

> **The whole NOW-surface ships as a SEAM + a REGISTRY + REUSE, with near-zero migration.** M4 ships the gate seam over today's `OPERATOR_USER_IDS` (no `User.role` migration). M1 makes the action→role map a declarative registry the seam reads (no ungated action can ship). M2 makes the `_SIGN` totality a loud invariant (the landmine can't detonate silently). M3 makes the dispute a compensating SETTLEMENT on the engine we already trust (P4 stops being a 40%-risk new subsystem and becomes an outcome that inherits exactly-once + conservation). 

**Emergent value none has alone:** the decomposition's two scariest findings — P1-is-load-bearing and P4-is-the-landmine — are BOTH neutralized by reuse-and-declare rather than by careful-building: the gate becomes a swappable indirection over existing state (M4) reading a single table (M1); the dispute becomes a settlement outcome (M3) guarded by an enforced sign-totality (M2). The surface's risk drops from "build a role system + a dispute money-path correctly" to "declare a table + wrap one function + reuse the engine + add one assert." That is a materially smaller, safer NOW-surface than the plain reading of the decomposition implied.

**Per-axis trace:** P1 (M1+M4), P2 (M5), P3 (rides M1/M4), P4 (M2+M3), P5 (rides M1/M4; admin_state still its own column), P6 (unchanged — minimal audit read), P7 (M6 index). Every piece received mechanism work.

## Telemetry
- Mechanisms applied: 7 named targets across Absence-recognition, Domain-transfer (×2: RBAC, settlement-engine), Constraint-manipulation (ADD + REMOVE), Inversion, Lens-shifting, Combination. Generators + Framers both covered.
- Survivors: M1 (ACTIONABLE), M2 (ACTIONABLE + DEFERRED enum-sign), M3 (ACTIONABLE), M4 (ACTIONABLE), M5 (ACTIONABLE hybrid), M6 (REJECT-merge / ACTIONABLE-index), M7 (both contrarians REJECTED → CONFIRM the model; verified_by-stamp small ACTIONABLE).
- Convergence: M2 + M3 both reach "P4-safety via the engine's conservation" from different mechanisms → robust (not spurious — different grounds: enforce-the-sign vs reuse-the-engine).
- Assembly emergent: the SEAM+REGISTRY+REUSE architecture (near-zero-migration NOW-surface) — the headline output.
- Failure modes checked: innovation-without-grounding (every move cites a real file/finding); survival-bias (2 contrarians run + rejected on structural grounds, not dismissed); single-mechanism-trap (7 targets, 2 generators + 3 framers); early-frame-lock (M7 inverted the central frame). 
- **Self-assessment: PROCEED** — survivors are grounded + actionable; the assembly produces a genuinely smaller/safer surface than the plain decomposition; the two contrarians confirm the settled model.
