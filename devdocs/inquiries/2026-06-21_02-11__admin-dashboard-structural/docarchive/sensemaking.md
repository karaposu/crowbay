# Sensemaking — Admin Dashboard (structural layer)

## User Input

> Consume surfacing.md (11 regions + 4 frontier flags). STRUCTURAL layer (meaning fixed; process excluded). Build the stable structural model of what the Operator's Seat EXPOSES, SV1→SV6. Take positions on the schema-deltas (grounded in the real codebase); preserve genuine forks. Resolve: F-1 the four schema-delta forks (I1 release-config + verified-unreleased structure; I2 Dispute entity; I3 reversal = one-type-vs-pair + anchor; I4 system-account reserved-User-vs-Account + commission ripple); F-2 the verdict→settle recoupling; F-3 output-grain; F-4 the seam shapes. SHOULD-BE: coherent exposed surface. SHOULDN'T-BE: reversal breaking conservation; transfer with no anchor; ambiguous verified-unreleased; un-debitable system account; over-building FORWARD. Center: the 4 schema-deltas + the verdict→release recoupling.

---

## SV1 — Baseline Understanding

The dashboard exposes a bunch of operator endpoints — some read views (mostly built), some actions (verdict/extract built; release, disputes to add). Each new authority needs some new backend tables/columns. First impression: design four-ish new schema pieces (release flag, dispute table, a reversal payment type, a system account) and the endpoints over them.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- C-1 · STRUCTURAL layer only — the deliverable is the surface shape (endpoints + schema + seams), not the operator's workflow (next layer).
- C-2 · MUST NOT break the money-loop invariants (exactly-once, conservation, append-only) — every new money action routes through `record_payment`, never edits a row.
- C-3 · EXTENDS the built slice — the read endpoints + the operator-gate + the ledger already exist; the surface adds to them, no rewrite.
- C-4 · `ledger._SIGN` is FIXED-PER-TYPE — a payment type has one sign. A transfer (debit one party, credit another) therefore CANNOT be one type; it must be two rows of opposite-signed types.
- C-5 · the per-task-stamp pattern EXISTS — `Task.commission_rate` is stamped at funding from the global `COMMISSION_RATE`. Any per-task config (release mode) should mirror this, not invent a new mechanism.

**Key Insights**
- K-1 · **The Settlement row already IS the "released" marker.** A jump is "paid" iff a `Settlement` row exists for it. So manual-release = DEFER the Settlement: verdict marks VERIFIED, the release action creates the Settlement (+ money). "Verified but unreleased" = a VERIFIED jump with no Settlement — a derived query. **No new jump status is needed.**
- K-2 · **The system account = a reserved `User` row reuses the entire ledger.** `balance()` / `record_payment()` / `_SIGN` all key on `user_id`; a well-known system user's balance IS the platform's money, conservation-clean, for free. A separate `Account` entity would duplicate the ledger.
- K-3 · **The dispute transfer = a balanced DEBIT+CREDIT pair** (forced by C-4): a `DISPUTE_DEBIT` (−1) on the loss-bearer + a `DISPUTE_CREDIT` (+1) on the beneficiary, equal amounts → conservation holds by construction.
- K-4 · **The dispute's exactly-once anchor reuses the `close_out`/`cancel_task` pattern** — a row-lock on the `Dispute` + a status guard (open→resolved), not a new mechanism. (A transfer's amount is operator-specified, NOT conservation-derived, so unlike `close_out` it can't be idempotent-by-conservation — it NEEDS the status guard.)
- K-5 · **The maker-checker seam = parametrize the gate by action.** `require_operator(op)` becomes `require_operator(op, action="release")`; today every action maps to "is an operator," but the `action` parameter is exactly where roles attach later. A seam, not a build.

**Structural Points**
- S-1 · the ENDPOINT INVENTORY: reads (overview/users built + detail/system-account new) · worklist (verdict/extract built + release/dispute new) · actions (verdict/extract built + release/dispute-open/dispute-resolve new).
- S-2 · the FOUR schema-deltas: `Task.auto_release` · a `Dispute` entity · `PaymentType += DISPUTE_DEBIT/DISPUTE_CREDIT` + `Payment.dispute_id` · a reserved system `User`.
- S-3 · the verdict→release RECOUPLING: `settle_jump` unchanged; its CALLER branches on `auto_release`.
- S-4 · the SEAMS: audit-read endpoint over existing `AuditEvent`; gate-by-action for maker-checker.

**Foundational Principles**
- P-1 · reuse-the-ledger, don't-duplicate (the system account is a User; the transfer is Payment rows).
- P-2 · idempotency-via-status-lock (the `close_out`/`cancel_task` pattern), and conservation-via-balanced-pairs.
- P-3 · seam-not-build for FORWARD (audit-face + maker-checker are shapes, not implementations).

**Meaning-Nodes**
- the exposed surface · the four schema-deltas · verdict⟂release decoupling · Settlement-as-release-marker · reserved-system-User · balanced-transfer-pair · the commission-ripple.

### SV2 — Anchor-Informed Understanding

The four deltas are NOT four independent new tables — they're four small extensions that each REUSE an existing pattern: release-config mirrors commission_rate (per-task stamp); the system account reuses the User ledger; the transfer reuses Payment rows (as a balanced pair); the dispute's exactly-once reuses the close_out status-lock; "verified-unreleased" reuses the Settlement row as a marker. The structural surface is mostly *recombination of existing primitives*, not new machinery — which is why it's tractable. The one genuinely new entity is the `Dispute`.

*(Meta-inspection H4/H5: the coined structures — "Settlement-as-release-marker", "balanced-transfer-pair", "reserved-system-User" — tested as load-bearing in Phase 3. The motivating decisions (G1/G2/G3) are checked against the real money-loop code in the perspectives.)*

---

## Phase 2 — Perspective Checking

- **Technical/Logical** → The `_SIGN` fixed-per-type constraint (C-4) *forces* the debit+credit pair — there's no one-type design. The User-ledger reuse (K-2) makes the system account nearly free. Settlement-as-marker (K-1) avoids a jump-status migration. Confirms the deltas are small.
- **Risk/Failure** → The one real risk is the **commission-ripple**: making COMMISSION credit the system account changes the *just-built* `settle_jump` + the double-entry test oracle. The dispute double-resolve is mitigated (status-lock). The release desync is mitigated (Settlement-as-marker). A system account going *negative* (the non-invasive option) = platform debt — acceptable but must be *visible* in the overview.
- **Resource/Feasibility** → Three deltas are small migrations (`auto_release` column; `Dispute` table; two enum values + a `dispute_id` column); the reserved-User is trivial (a seed row + a config id). Only the commission-ripple is invasive → that's the one to flag/defer.
- **Strategic/Long-term** → The seams keep FORWARD cheap: the audit endpoint is one read over existing rows; maker-checker is a parameter. The surface won't need a rewrite to graduate.
- **Definitional/Consistency** → `auto_release` mirrors `commission_rate` (per-task stamp at funding); `resolve_dispute` mirrors `cancel_task` (row-lock + status guard + a ledger event); the new types sit beside `REFUND`/`PAYOUT` in the same enum. Every delta matches an existing codebase pattern — no internal contradiction.
- **Phase/Calibration-State (required — the release default is phase-dependent)** → The global release default is phase-dependent: at LAUNCH the right default is **manual** (the prior project decision "drop auto-release; explicit-approve at launch"); auto-release-for-trusted-task-types is later calibration. So the global `SETTLEMENT_AUTO_RELEASE` default should be **False (manual)** now, per-task-overridable.

### SV3 — Multi-Perspective Understanding

Two things sharpened. (1) The surface is **mostly recombination** — the only new *entity* is `Dispute`; the rest extends existing primitives, which is why a solo founder can build it incrementally. (2) The deltas cleanly **separate by invasiveness**: three are additive (new column/table/enum-values, no change to settled code), while the commission-ripple is the *single* change that touches the just-built settlement engine — so it's the one to gate behind an explicit decision. The release default resolves to **manual-at-launch** on phase grounds.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 — I1: where release-config lives + the "verified-unreleased" structure (G1)

**Strongest counter-interpretation:** add a new jump status `RELEASED` (VERIFIED → RELEASED) to track release explicitly; a global-only flag is simpler than a per-task column.

**Why the counter fails (structural):** A new `RELEASED` status duplicates information the `Settlement` row already carries (a jump is paid iff a Settlement exists) — two sources of truth that can desync, and a migration touching the jump state machine. Settlement-as-marker (K-1) is single-source and needs no jump migration. And a global-only flag can't express "auto-release trusted task-types, hold the rest," which is the whole point of configurability; the per-task stamp (mirroring `commission_rate`) is the existing, proven pattern.

**Confidence:** HIGH.
**Resolution:** `Task.auto_release` (bool), **stamped at funding from a global `SETTLEMENT_AUTO_RELEASE` default (= False/manual at launch)** — per-task-overriding-global, mirroring `commission_rate`. "Verified-but-unreleased" = a VERIFIED jump with **no Settlement row** (a derived query → the release queue). No new jump status.
**Now fixed:** the release-config location + the unreleased marker.
**No longer allowed:** a `RELEASED` jump status; a global-only flag.
**Now depends on this:** the release queue (F2), the release action, the verdict recoupling.

### Ambiguity 2 — F-2: how G1 recouples verdict→settle

**Strongest counter-interpretation:** change `settle_jump` to know about release modes.
**Why the counter fails (structural):** `settle_jump` is the exactly-once money core (UNIQUE jump_id) — it should stay a pure money-mover. The auto/manual choice is a *caller* concern. Putting it inside `settle_jump` couples the money primitive to UI policy.
**Confidence:** HIGH.
**Resolution:** `settle_jump` is **UNCHANGED.** Its caller branches: `rule_jump` (the verdict) settles inline **iff** `task.auto_release` is True (today's behavior), else just marks VERIFIED (defers). A new `release_jump(jump)` action calls `settle_jump` for a VERIFIED-unreleased jump. (Position: the gate applies to payouts; a REJECTED→refund can stay immediate — it returns the launcher's own money, low risk — flagged as possibly-uniform.)
**Now fixed:** the recoupling locus (the caller, not the core).
**No longer allowed:** release logic inside `settle_jump`.
**Now depends on this:** the release action endpoint.

### Ambiguity 3 — I3: the reversal/transfer shape + its anchor (G2)

**Strongest counter-interpretation:** one signed `TRANSFER` type whose sign depends on direction.
**Why the counter fails (structural):** `_SIGN` maps a type to ONE sign (C-4); a single type cannot be both the −1 on the loss-bearer and the +1 on the beneficiary. A direction-dependent sign would require special-casing the balance derivation — breaking the uniform sign-sum that the whole ledger (and the double-entry oracle) rests on.
**Confidence:** HIGH.
**Resolution:** the operator-directed transfer = a **balanced PAIR** — `DISPUTE_DEBIT` (−1) on the loss-bearer + `DISPUTE_CREDIT` (+1) on the beneficiary, equal amounts, written in one transaction (conservation holds by construction). The **exactly-once anchor = the `Dispute.status` transition (open→resolved) under a row-lock** (the `close_out`/`cancel_task` pattern); the transfer rows link to the dispute via a new nullable `Payment.dispute_id`.
**Now fixed:** reversal = balanced pair; anchor = Dispute status-lock.
**No longer allowed:** a one-type transfer; a ledger edit; a transfer with no anchor (double-resolvable dispute).
**Now depends on this:** the Dispute entity, the dispute-resolve action.
**Flag (DB-backstop sub-decision):** whether to add a hard partial-unique constraint ("one DISPUTE_DEBIT per dispute_id") as a backstop to the status-lock, mirroring `Settlement.jump_id`'s belt-and-suspenders. (Lean: yes, for money code.)

### Ambiguity 4 — I4: the system account shape + the commission ripple (G3)

**Strongest counter-interpretation:** a new `Account` entity, separate from `User`.
**Why the counter fails (structural):** a separate account duplicates the ledger (its own balance derivation, its own payment-linkage). A **reserved `User` row** reuses `balance()`/`record_payment()`/`_SIGN` unchanged (K-2) — the system's money is just a user's balance, conservation-clean.
**Confidence:** HIGH on the SHAPE.
**Resolution (shape):** a **reserved system `User`** (a `SYSTEM_USER_ID` config + a seeded row); the dispute transfer debits/credits it like any user.
**Resolution (the commission ripple) — split, with a flag:**
- *Clean target (a):* COMMISSION CREDITS the system user (becomes a balanced pair: −1 on the jumper + a +1 on the system) → platform revenue is a **real positive balance** disputes draw from.
- *Non-invasive first cut (b):* leave COMMISSION virtual; the system account starts at 0 and goes **negative** when it absorbs a dispute (platform debt), shown in the overview.
**Confidence:** the choice between (a) and (b) is **LOW-as-irreversible** — (a) is cleaner but CHANGES the just-built `settle_jump` + the double-entry oracle (a money-loop edit); (b) is non-invasive but leaves "revenue" virtual.
**Resolution:** ship the **shape** (reserved User, debitable) now; **FLAG the commission-accrual as the user's call** — recommend (b) as the first cut (don't touch the settled engine) and (a) as the graduation when real revenue-accounting matters. The structural surface supports both (the system account exists either way).
**Now fixed:** system account = reserved User.
**No longer allowed:** a duplicate Account entity; a system account that can't be debited.
**Now depends on this:** the dispute loss-bearer = system option; the system-account overview view.

### Ambiguity 5 — I2: the Dispute entity shape

**Strongest counter-interpretation:** dispute against the TASK; partial amounts; user-opened from day one.
**Why the counter is partially right but deferred:** the money lives on the JUMP (a jump's payout is what's contested), so against-jump is the precise unit (a task-level view = its jumps' disputes). Partial amounts + user-opened are real but are *additions*, not the core — at solo cold-start the operator opens+resolves disputes (hearing complaints out-of-band), and the dispute amount is the jump's `you_earn` (full).
**Confidence:** MED (the core is clear; partial/user-opened are deferred, not wrong).
**Resolution:** `Dispute` = (id, jump_id, task_id, opened_by, status [open|resolved|rejected], amount [default the jump's you_earn], reason, loss_bearer, beneficiary, created_at, resolved_at). **Against the jump; full amount; operator-opened at cold-start.** Partial-amount + user-opened-dispute = FORWARD additions.
**Now fixed:** the Dispute shape.
**No longer allowed:** treating a dispute as task-level-only (loses the jump precision).

### Ambiguity 6 — F-3: the output grain

**Strongest counter-interpretation:** just a structural map (don't commit to buildable detail).
**Why the counter fails (structural):** the inputs are concrete (real code + resolved decisions), so a map would under-serve — the schema-deltas are specific enough to spec. But a pure spec would over-commit the FORWARD pieces the meaning layer said to only seam.
**Confidence:** HIGH.
**Resolution:** **NOW buildable-spec + FORWARD seam-map** — the NOW surface (endpoints + the 4 deltas + migrations) specified to build; the FORWARD graduations (audit-face, maker-checker) given as seam shapes, not builds.

*(Load-bearing concept test: "Settlement-as-release-marker", "balanced-transfer-pair", "reserved-system-User", "gate-by-action" — each tested against the real code: they reuse existing primitives (Settlement, Payment+_SIGN, User+ledger, require_operator), not loop-coined neologisms. Specific-vs-pattern: G1/G2/G3 are the fixed specific inputs; the model designs the whole surface around them, per the branch Scope Check.)*

### SV4 — Clarified Understanding

The exposed surface is now concrete: an endpoint inventory (built + new) over four small schema-deltas, three of which are additive and one (the commission-ripple) flagged as a money-loop change. Release is manual-at-launch via a per-task `auto_release` stamp, with "unreleased" = a VERIFIED jump lacking a Settlement; the verdict's caller branches, the money core is untouched. Disputes are a new entity resolved by a conservation-preserving DEBIT+CREDIT pair, exactly-once via a status-lock, with the system account a reserved User. The grain is a NOW spec + a FORWARD seam-map. No longer viable: a one-type transfer, a new jump status, a duplicate Account entity, release logic in the money core.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed (locked structural commitments):**
- **Release (G1):** `Task.auto_release` stamped at funding from a global default (= manual at launch); "unreleased" = VERIFIED jump with no Settlement; `settle_jump` unchanged, caller branches; a `release_jump` action.
- **Disputes (G2):** a `Dispute` entity (against jump, full amount, operator-opened); resolution = a balanced `DISPUTE_DEBIT`/`DISPUTE_CREDIT` pair + `Payment.dispute_id`; exactly-once via the Dispute status-lock (the close_out pattern).
- **System account (G3):** a reserved system `User` (reuses the ledger), debitable.
- **Seams:** audit-face = a read endpoint over existing `AuditEvent`; maker-checker = `require_operator(op, action)`.
- **Grain:** NOW buildable-spec + FORWARD seam-map.

**Eliminated:** one-type transfer · ledger-edit reversal · new `RELEASED` jump status · global-only release flag · duplicate `Account` entity · release logic inside `settle_jump` · building roles/audit-face now.

**Remaining viable paths = the preserved flags:**
- **D-ripple (G3):** commission stays virtual (system account goes negative on absorption) [first cut] vs commission credits the system account (revenue real; touches settle_jump + oracle) [graduation].
- **D-backstop (G2):** add a hard DB unique constraint on the dispute transfer as a belt-and-suspenders backstop to the status-lock (lean yes).
- **D-refund-gate (G1):** does `auto_release` gate only payouts, or also rejected→refunds (lean: payouts only).
- **D-partial / D-user-opened (G2):** partial dispute amounts + user-opened disputes (FORWARD).

### SV5 — Constrained Understanding

The solution space is now: a FIXED endpoint inventory over FOUR schema-deltas (3 additive + 1 flagged-invasive), a FIXED verdict→release recoupling (caller-branches, core-untouched), a FIXED dispute-resolution mechanism (balanced pair + status-lock), FIXED seam shapes, and a FIXED grain (NOW-spec + FORWARD-seams) — with FOUR explicit preserved flags (the commission-ripple, the DB-backstop, the refund-gate, and partial/user-opened disputes).

---

## Phase 5 — Conceptual Stabilization

**Model-fit check (Accommodation trigger):** the model did not require patching — each perspective confirmed the deltas are small recombinations (Technical), isolated the one invasive change (Risk/Resource → the commission-ripple), and matched every delta to an existing codebase pattern (Definitional). The Phase/Calibration perspective set the release default. Convergent, stable.

### SV6 — Stabilized Model

> **What the Operator's Seat exposes (structural layer): an endpoint inventory over four small schema-deltas, each a recombination of an existing money-loop primitive, with the verdict→release recoupling kept out of the money core — designed for NOW, seamed for FORWARD.**

**The endpoint inventory** (operator-gated; `*` = already built):
- *State-of-the-World (reads):* `GET /admin/overview`* · `/admin/users`* · `/admin/users/{id}` (detail, new) · `/admin/tasks/{id}` (detail, new) · the system-account position (folds into overview, new).
- *Worklist:* `/admin/worklist/verdicts`* · `/admin/worklist/extractions`* · `/admin/worklist/releases` (VERIFIED jumps lacking a Settlement, new) · `/admin/worklist/disputes` (open Disputes, new).
- *Actions (authorities):* the proof `verdict`* · the attribute `extract`* · `release` (settle a verified-unreleased jump, new) · `dispute-open` + `dispute-resolve` (new).

**The four schema-deltas:**
1. **`Task.auto_release`** (bool) — G1. Stamped at funding from a global `SETTLEMENT_AUTO_RELEASE` (default False/manual at launch). "Verified-but-unreleased" = a VERIFIED jump with no `Settlement` row.
2. **A `Dispute` entity** — G2. (id, jump_id, task_id, opened_by, status, amount, reason, loss_bearer, beneficiary, timestamps). Against the jump; full `you_earn`; operator-opened at cold-start.
3. **`PaymentType += DISPUTE_DEBIT (−1) / DISPUTE_CREDIT (+1)` + `Payment.dispute_id`** — G2. The operator-directed transfer is this balanced pair; conservation holds by construction; exactly-once via the `Dispute` status-lock (the `close_out`/`cancel_task` pattern).
4. **A reserved system `User`** — G3. (`SYSTEM_USER_ID` config + a seed row). Reuses the ledger; debitable as the dispute loss-bearer/beneficiary "system."

**The verdict→release recoupling:** `settle_jump` is **unchanged** (still exactly-once). Its caller branches: the verdict settles inline iff `task.auto_release`, else marks VERIFIED and defers; a `release_jump` action settles the deferred jump. The `Settlement` row is the single "released" marker.

**The seams (shapes, not builds):**
- *Audit-face:* `GET /admin/audit` over the existing `AuditEvent` rows (cheap — the data exists; build now-or-forward).
- *Maker-checker:* `require_operator(op, action="release")` — the `action` parameter is the role hook; every action maps to "is an operator" today.

**The anti-god-mode invariant holds structurally:** `release` and `dispute-resolve` are both `record_payment` events (a Settlement; a balanced DEBIT/CREDIT pair), conservation-preserving and exactly-once-guarded — never a ledger edit.

**Preserved flags (the user's calls):** the commission-ripple (virtual-first vs revenue-real); the DB unique backstop on the transfer; whether `auto_release` gates refunds too; partial-amount + user-opened disputes (FORWARD).

**How SV6 differs from SV1:** SV1 saw "four new tables to design." SV6 sees **four small recombinations of existing primitives** (Settlement-as-marker, User-as-system-account, Payment-pair-as-transfer, status-lock-as-anchor), an endpoint inventory over them, a recoupling that keeps the money core untouched, and a clean isolation of the *one* invasive change (the commission-ripple) behind a flag — a buildable NOW surface with cheap FORWARD seams.

---

## Saturation / Telemetry

- **Perspective saturation:** the last two perspectives (Definitional, Phase/Calibration) confirmed/sharpened (every delta matched a pattern; the release default resolved) rather than adding new anchor types → saturating.
- **Ambiguity resolution ratio:** 6 ambiguities; all resolved structurally; 4 carry explicit FORWARD/user-call flags (the commission-ripple is the load-bearing one) — none dropped.
- **SV delta:** large (four-new-tables → four-recombinations + the invasiveness split + the money-core-untouched recoupling).
- **Anchor diversity:** all five anchor types; six perspectives.
- **Failure modes watched:** Status-quo bias (avoided — didn't force today's auto-settle to stay; resolved release to manual-at-launch); Premature stabilization (tested each delta's counter — new-status, one-type, separate-Account, global-flag — against the real code); Anchor dominance (the "reuse existing primitives" principle IS dominant — checked: it's load-bearing because the codebase genuinely has the primitives, and the Dispute entity is a real exception that isn't pure reuse, so the model isn't one-note); Clean-resolution trap (the commission-ripple was NOT cleanly resolved — it's honestly flagged as the irreversible money-loop change); Perspective blindness (Risk + Resource deliberately surfaced the invasive ripple).

**Self-assessment: STABLE** — a coherent, code-grounded structural surface; the four deltas resolved as recombinations with the one invasive change isolated and flagged; the money invariants preserved structurally; the verdict→release recoupling kept out of the core. Ready for Decomposition.
