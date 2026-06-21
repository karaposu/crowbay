---
status: active
model: claude-opus-4-8[1m]
effort: unknown
refines: devdocs/inquiries/2026-06-21_02-11__admin-dashboard-structural/finding.md
---
# Finding: Admin Dashboard — the structural surface (what the seat exposes)

## Changes from Prior

**Prior path:** `devdocs/inquiries/2026-06-21_02-11__admin-dashboard-structural/finding.md` (the first structural inquiry into the admin dashboard).

**Revision trigger:** new context + a sharper code-grounded look. The prior structural inquiry ran before two things now true: (a) the **administrative roles** were settled (`devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md` — the admin/operator/moderator/member model), and (b) the read-only dashboard (the "State-of-the-World" + the worklist queues) was actually **built**. The prior inquiry was also narrow — it only designed four money-mutation schema changes, not the whole exposed surface.

**What's preserved:** the prior finding's four schema deltas as *schema* — a per-task release switch (`Task.auto_release`), a `Dispute` entity, a balanced dispute transfer pair on the ledger (`DISPUTE_DEBIT` + `DISPUTE_CREDIT` + a `Payment.dispute_id` link), and a reserved "system" user account. All four still belong.

**What's changed:** the **dispute** delta is corrected. The prior finding framed a dispute as "a compensating settlement." This finding sharpens that: a dispute reuses the settlement engine's *guarantee patterns* (an exactly-once key, a row-lock, append-only compensating rows) but must **not** reuse the engine's per-task escrow-hold draw — because a dispute where the platform absorbs the loss pays from the system account, which has no task hold to draw from.

**What's new:** the whole-surface model — the dashboard surface is a **capability** (a role-gate + a read-face + role-gated actions), not a router; a single role-gate "seam" that replaces today's scattered access checks; re-homing the built reads to roles; a schema home for the moderator's task-admission authority; an enforced "every payment type has a ledger sign" invariant; and a NOW-vs-DEFER build order.

**Migration:** nothing built breaks. The NOW-spine (the gate seam + re-homing the reads) is a near-zero-migration change layered over the existing flat access list; the new money-mutation surfaces (dispute, release, task-admission) are deferred until there is demand for them.

## Question

Crowdjump is a Telegram marketplace where task-posters ("Launchers") pay verified humans ("Jumpers") in crypto/points for digital tasks, proven by a screen recording. A human "operator" runs the trust-and-settlement loop by hand until volume justifies automation. Two prior inquiries settled what the operator's dashboard *means* (the "Operator's Seat" — a place to see the money and act on parked decisions) and who the *administrative roles* are (admin / operator / moderator, plus ordinary members).

This inquiry answers the next question, at the **structural layer**: **what does the seat *expose*?** Concretely — what schema, endpoints, views, and (above all) what access-gate shape does the dashboard need, designed as a delta over the code that already exists, reconciled with the now-settled role model, and with the conceptual "meaning gaps" in *what to expose* surfaced and resolved. The goal is a buildable surface model — not the build itself — that a later implementation pass can follow. The user's one explicit precondition: *check the relevant code first* (which this inquiry did, firsthand).

## Finding Summary

- **The dashboard's surface is a *capability*, not a place.** It is three things bound by one access-gate: (1) a single role-gate, (2) the `/admin` read-face (the situation board + the worklist queues), and (3) the operator's *actions*, which stay in their own domain areas of the code. What makes an endpoint "part of the dashboard" is that it passes the gate — not that it lives under a `/admin` URL.

- **Keeping the actions where they are (not relocating them under `/admin`) is the right call, and it's a code fact, not a style preference.** Some operator-invoked operations have no web route at all (a background deadline sweep; an internal fan-out) — a "the dashboard is a router" model literally cannot express them. And each action (rule a proof, pay out, extract identity data) is a domain operation with its own database-transaction home and tests; a `/admin` façade would have to re-call them, duplicating wiring.

- **The spine is the role-gate "seam."** Today the access check (`is this user an operator?`) is duplicated inline in at least three places against a flat list of operator IDs. The model replaces all of them with one function — `require_role(user, action)` — fed by a small declarative table mapping each action to its required role (money actions → operator, work actions → moderator, platform actions → admin). The gate lives at the service level (not only as a web-route decorator) so it also protects the operations that have no route.

- **The seam can ship *now* with no database migration.** A thin `role_of(user)` indirection returns "all roles" for anyone on today's operator list (the solo founder is all roles) and "member" otherwise. Every call site adopts `require_role` immediately; the actual stored `User.role` column is deferred to the first hire. Honest caveat: this ships the role *vocabulary* and the single attach-point, but it cannot yet *distinguish* moderator from operator from admin — that distinction needs the stored column. At solo scale that is exactly right (the founder is all roles anyway); it just must not be oversold as "roles work now."

- **The built reads re-home to roles by a one-line gate swap, not a rewrite** — the six existing `/admin` read endpoints change which role they require, with money totals and solvency reserved for admin and the worklist queues scoped to the role that owns them.

- **Each unbuilt authority is a four-part bundle:** a schema home + an endpoint + a list-row shape + a role-gate. There are three — payment **release** (operator), **dispute** resolution (operator), and moderator **task-admission** (the moderator's flag/approve-task power). The moderator's authority gets its own `Task.admin_state` field, deliberately distinct from the launcher's own existing task controls (different actor, different purpose).

- **The model's highest value is catching the two things a plain build would get *wrong*** (both about money correctness). First: a hidden landmine — the platform's balance and solvency math derives every balance from a hand-maintained "sign per payment type" table; adding the dispute payment types without updating that table would *silently* corrupt every balance read. The fix is a test that refuses any payment type missing from the table. Second: the dispute is **not** a normal settlement — it must reuse the engine's safety patterns and net to zero globally (a balanced debit+credit pair), but must not be forced through the engine's per-task escrow-hold draw, because a platform-absorbed loss is paid from the system account, which holds no task escrow.

- **What to build now vs later:** ship the NOW-spine (the gate seam + the action→role table + re-homing the reads + the sign-table invariant) — it is cheap, needs no migration, and removes real duplication. Defer the dispute, release, and task-admission *builds* until there is a team or real disputes; when built, the dispute follows the corrected pattern above.

## Finding

### 1. Why this inquiry exists

Crowdjump is standing up a money marketplace and, sensibly, runs the trust loop by a human "operator" before automating it. Two prior inquiries fixed the *meaning* of the operator's dashboard (a single coherent "seat" with two faces — a situation board and a worklist of parked decisions, governed by a rule that every money action is a new ledger event, never an edit) and the *roles* (a money-sensitivity model: an **admin** who sees and adds platform money, an **operator** who moves money — release and dispute — and edits tasks, a **moderator** who judges work — approve proofs, admit tasks — and ordinary **members** who launch or jump).

What was missing was the layer in between: given that meaning and those roles, **what does the dashboard actually expose** — in schema, in endpoints, in the shape of the access check? That is this inquiry. It matters because naming the surface wrong (for instance, "the dashboard is the `/admin` router, so put everything there") produces a sprawling, duplicative, and in places *incorrect* build. The model below is the spine that keeps the build small and safe.

A note on method: the user asked to check the real code first, and the inquiry did. Every load-bearing claim here is grounded in the actual files — the built read endpoints, the existing access checks, the settlement engine's hold model, the payment-type/sign table, and the absence of a role column on the user. Where the model says "the plain build gets this wrong," it is pointing at a specific mechanism in the real code.

### 2. The surface is a capability, not a place

The instinct is to treat the dashboard as a location — the `/admin` part of the API — and to "tidy up" by moving every operator action under it. The inquiry tested that instinct against the code and rejected it.

The reason is structural. The operator's *actions* are domain operations that already have correct homes: ruling a proof drives the verdict/settlement service; the points faucet drives the wallet/ledger service; extracting identity attributes writes to the verification tables; each runs inside its own database-transaction boundary and has its own tests. A `/admin` façade cannot *move* that logic — it can only re-call it, which means duplicating the wiring and doubling the place where access is checked.

Two facts make this decisive rather than aesthetic. First, **some operator-invoked operations have no web route at all** — a background sweep that refunds expired tasks, and an internal fan-out in the clarifier flow. "The dashboard is a router" cannot even *express* these; a capability defined by "passes the operator gate" includes them naturally. Second, the property that genuinely unifies everything the operator does is exactly that gate — "this operation requires operator authority" — which is true regardless of the operation's URL.

So the model is: the dashboard surface is a **capability** with three parts — a single role-gate, the `/admin` read-face (the situation board and the worklist queues, which *are* genuinely admin-domain because they are cross-entity projections that belong to no single domain), and the role-gated actions that stay in their domain areas. (If a thin `/admin` façade is ever wanted purely for front-end convenience or API-doc grouping, that is a later presentation choice that still delegates to the domain services through the one gate — it does not change this model.)

### 3. The spine: the role-gate seam

Everything attaches to the gate, so the gate is the foundational piece.

Today the access check is the same few lines — "is this user's ID in the operator list?" — copy-pasted inline in at least three places, plus the read endpoints' shared helper. That duplication is the structural debt the roles model has to resolve. The model replaces all of it with **one function, `require_role(user, action)`**, that consults a small **declarative table** mapping each administrative action to the role it requires. The table is the action→role classification from the roles inquiry made concrete: roughly a dozen rows like "rule a proof → moderator," "release a payment → operator," "resolve a dispute → operator," "add points → admin." Adding a new authority later *requires* adding a row — which is precisely what prevents the "oops, forgot to gate that endpoint" mistake the duplication invites today.

The gate lives at the **service level** (a plain function that raises a not-authorized error), not only as a web-route decorator. This is forced by the no-route callers from §2: a route decorator cannot protect the background sweep or the internal fan-out; a service-level function can, and the codebase already gates one such service this way.

### 4. The seam ships now, the stored role waits

A real role system implies a `User.role` column and a database migration. The model separates the **seam** from the **store** so the seam can ship immediately.

A thin `role_of(user)` indirection sits behind `require_role`. Today its body returns "all roles" for anyone on the existing operator list (the solo founder, who legitimately is every role) and "member" for everyone else. Every call site adopts `require_role(user, action)` now, with zero migration. At the first hire, `role_of`'s body is swapped to read a real `User.role` column — and no call site changes.

The honest framing matters here. This ships the role **vocabulary** and the **single attach-point**, but during the interim it cannot actually *distinguish* the three administrative roles — `role_of` is all-or-nothing over the flat list. Functioning role *separation* (a moderator who is not also an operator) needs the stored column. At solo scale that is moot — the founder is all roles — so this is the correct posture, but the model labels it "seam present, role-distinction deferred" rather than pretending roles are enforced today.

### 5. The read-face: re-homing the built reads

The six existing read endpoints (the money-and-solvency overview, the user list, the verdict and extraction worklist queues, the recording stream, the extraction drill-down) are currently all gated by the flat operator check. Re-homing them to roles is a **one-line gate swap per endpoint** — replace the flat check with `require_role(user, <that read's action>)` — not a rewrite of the underlying projections.

Read-tiering (who sees what) is handled by **shaping the response by role** on shared endpoints rather than minting parallel admin-only twins, with one exception: data that is genuinely admin-only (total platform money, the system account, the audit trail) is cleaner as its own admin-gated route. The worklist queues stay role-scoped — a moderator sees the verdict and extraction queues; an operator sees the release and dispute queues. One detail is inherited and held open: the identity-extraction reads stay metadata-only (they do not serve the encrypted identity-document bytes), because whether to expose those bytes is the still-open "how sensitive is identity-extraction" decision from the roles inquiry.

### 6. The unbuilt authorities: the four-part bundle

Three operator/moderator authorities are designed but not built. Each is the same shape — a **four-part bundle**: a schema home (where its data lives) + an endpoint (the action) + a list-row (its worklist view) + a role-gate (who may invoke it).

- **Release** (operator): a per-task `auto_release` switch (pay out automatically on a verdict, or hold for a separate operator release), a release action, and a "held payments" queue. This interlocks with the dashboard meaning-inquiry's payment-release queue — they should be built together.
- **Dispute** (operator): the `Dispute` entity, the balanced dispute transfer pair, a resolve action (choose who bears the loss and who is made whole), and a disputes queue. This is the genuinely hard one — §7 covers the correctness traps.
- **Moderator task-admission** (moderator): a `Task.admin_state` field (active / flagged / suspended) plus flag/approve actions and a flagged-tasks queue. Crucially this is a **new, platform-owned field, distinct from the launcher's existing task controls** (the launcher's "manually accept jumpers" / "review before approve" settings). Those are the launcher's controls over *their own* task (a participation choice); task-admission is the platform's policy control (a moderation choice) — different actor, different axis. Overloading the launcher's fields would conflate the two. (Whether `admin_state` is a single column or a small separate table if flag-history is needed is left open.)

### 7. The two correctness traps the plain build would get wrong

This is where the model earns its keep — both traps are about money correctness, and both are invisible to a developer who hasn't traced the engine.

**Trap one — the sign-table landmine.** The platform stores no balances; every balance, and the solvency view built on top of them, is *derived* by summing ledger rows, where each row's contribution is `+1` or `-1` according to a hand-maintained table keyed by payment type. Adding the two new dispute payment types **without** adding their entries to that table would make them contribute zero — silently corrupting every balance and the solvency reads, with no error anywhere. The fix is cheap and decisive: a test (and/or a startup assertion) that iterates the payment-type list and fails loudly if any type is missing from the sign table. The settlement-engine work already *named* this invariant; this model **enforces** it. It should ship now, with the gate seam, because it guards the *already-built* reads — not only the future dispute.

**Trap two — the dispute is not a normal settlement.** It is tempting (and the prior structural finding leaned this way) to model dispute resolution as "just another settlement." The engine's `settle_jump`, though, draws a share from a *specific task's* escrow hold and checks conservation *against that hold* (`already-released + this-share ≤ the task's hold`), keyed exactly-once per jump. A dispute where the platform absorbs the loss pays the wronged party **from the system account** — there is **no task hold to draw from** (especially once the original money was already paid out). So the model splits the reuse into two levels:

- **Do reuse** the engine's *guarantee patterns* — an exactly-once unique key (on a `dispute_id`, mirroring how settlement is keyed per jump), the row-lock, and append-only compensating rows (never edit history — the dashboard's founding rule). And reuse the ledger's deeper guarantee: a **balanced debit+credit pair that nets to zero globally**, which preserves total conservation no matter which two accounts it moves between.
- **Do not reuse** `settle_jump`'s per-task escrow-hold draw or its per-task conservation check. A dispute is an inter-account transfer (system / jumper / launcher), not a draw against a task's hold.

This is also why the reserved **system user is required, not optional**: for "the platform absorbs the loss" to be a real, visible ledger position (so solvency reflects it), the debit needs a real account to land on. Without it, the platform's loss is invisible to the very solvency view that exists to catch it.

### 8. What to build now vs later

The model carries its own build order, which is itself the main practical output.

**Now (cheap, unblocked, near-zero migration):** the gate seam + the action→role table, re-homing the six built reads through it, and the sign-table invariant test. This removes the existing duplication, gives the roles model its structural home, and closes the silent-corruption landmine — all without a database migration.

**Later (deferred until there's demand):** the dispute, release, and task-admission *builds*. There are no disputes at the current points-only, single-operator stage, so building the dispute surface now would be speculative — but when it is built, it must follow the §7 correction. The release build interlocks with the dashboard meaning-inquiry's release decision. The task-admission build waits on an actual moderator or a task-policy need.

**Forward seams (named, not built):** a minimal read-only audit endpoint over the audit stream that already exists (cheap, and the dispute resolution will want it as evidence); and per-task separation-of-duties enforcement (a "who verified this" stamp now, with a "the same person can't also release it" block activated at the first hire).

## Inherited Commitments Re-test

This inquiry's `_branch.md` declared a Synthesis Trigger: it consumes and re-tests the commitments of three prior findings plus the built code.

- **Commitment:** the dashboard is the "Operator's Seat" with two faces (a situation board + a worklist) governed by "every money action is a new ledger event, never an edit."
  **Source:** `devdocs/inquiries/2026-06-20_23-09__admin-dashboard-meaning/finding.md`.
  **Re-test status:** RE-TESTED — commitment confirmed. **Evidence:** the structural surface realizes both faces (the `/admin` read-face is the situation board + the queues), and the never-edit rule survives as the dispute's append-only balanced-pair requirement (§7). The capability model adds a precision the meaning finding did not have ("the seat" is unified by the *gate*, not by a router) without contradicting it — "one seat" was always about role coherence, not URL location.

- **Commitment:** the administrative roles form a money-sensitivity model — admin (platform money) / operator (move money + edit tasks) / moderator (judge work + admit tasks) / member — realizing maker-checker separation, with identity-extraction-sensitivity and read-tiering left open.
  **Source:** `devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md`.
  **Re-test status:** RE-TESTED — commitment confirmed. **Evidence:** the action→role table (§3) is the direct structural realization of the model; the gate is where maker-checker attaches. The two open items are carried forward intact: identity-extraction reads stay metadata-only pending the sensitivity decision (§5), and read-tiering is resolved structurally (response-shaping + a few admin-only routes) while its exact policy edges stay open.

- **Commitment:** the four money-mutation schema deltas — `Task.auto_release`, a `Dispute` entity, the balanced `DISPUTE_DEBIT`/`DISPUTE_CREDIT` pair + `Payment.dispute_id`, and a reserved system user.
  **Source:** `devdocs/inquiries/2026-06-21_02-11__admin-dashboard-structural/finding.md`.
  **Re-test status:** RE-TESTED — commitment confirmed but frame revised. **Evidence:** all four schema deltas survive as schema. The frame shift is the dispute's *semantics*: the prior framed a dispute as "a compensating settlement," which over-reads the engine — `settle_jump` draws from a per-task escrow hold a platform-absorbed dispute does not have (§7). The corrected frame: reuse the engine's guarantee *patterns* + a globally-balanced pair + a dispute-scoped exactly-once key, but not the per-task-hold draw. The system user is upgraded from "reserved" to "required" (it is the debit counterparty that makes a platform loss visible to solvency).

- **Commitment:** the built read-only dashboard — the money/solvency overview, the user aggregates, and the verdict + extraction worklist queues (with recording-review and an extraction drill-down) — gated by the flat operator check.
  **Source:** the shipped code (`src/services/admin.py`, `src/routers/admin.py`, `src/schemas/admin.py`).
  **Re-test status:** RE-TESTED — commitment confirmed. **Evidence:** read firsthand. The surface model treats this as the existing read-face and re-homes it to roles by a one-line gate swap per endpoint (§5), with no change to the underlying projections — confirming the "re-home, don't rewrite" claim against the real code.

## Next Actions

### MUST
- **What:** Build the NOW-spine — `require_role(user, action)` + the declarative action→role table + the `role_of(user)` indirection over today's operator list, and swap the ≥3 inline access checks + the six read endpoints onto it.
  **Who:** a backend implementation pass (the next, Process/Build layer).
  **Gate:** ready now — observable: it has no dependency on any unbuilt schema and needs no migration.
  **Why:** it is the foundational spine every other piece attaches to, it removes the existing duplicated-access-check debt, and it gives the settled roles model its structural home.
- **What:** Ship the "every payment type is in the sign table" invariant (a test, optionally a startup assertion).
  **Who:** the same backend pass.
  **Gate:** ready now — observable: independent of everything else.
  **Why:** it guards the *already-built* balance and solvency reads against silent corruption, and it is the precondition that makes adding the dispute payment types safe later. Highest value for the cost in the whole model.

### COULD
- **What:** Re-test the moderator task-admission home against the launch/jump/clarifier guards before building it — confirm `Task.admin_state` is consulted at the right transition points without colliding with the launcher's own controls.
  **Who:** the backend pass when task-admission is built.
  **Gate:** condition-bound — when a moderator is hired or a task-policy need appears.
  **Why:** prevents the conflation of the platform's moderation axis with the launcher's participation axis.
  **Depends-on:** MUST item "build the NOW-spine" (the gate). This COULD is GATED — do not act until the gate exists (the action needs a role to gate on).

### DEFERRED
- **What:** Build the dispute four-part bundle, following the §7 correction (reuse the engine's guarantee patterns + a globally-balanced pair + a dispute-scoped exactly-once key; do **not** route through the per-task escrow-hold draw; the system user is the required debit counterparty).
  **Gate:** revival — when real money (crypto) is near, or the first dispute is imminent.
  **Why (if revived):** it is the genuinely hard money mutation, and §7 is exactly what a plain build would get wrong.
- **What:** Build the release bundle (`auto_release` + a release action + a held-payments queue).
  **Gate:** revival — together with the dashboard meaning-inquiry's payment-release decision.
  **Why (if revived):** it completes the worklist for the money authorities; the engine itself is unchanged (only the verdict trigger branches on `auto_release`).
- **What:** Migrate the role *store* — add the `User.role` column and swap `role_of`'s body to read it.
  **Gate:** revival — at the first administrative hire (when role *distinction*, not just the seam, is needed).
  **Why (if revived):** turns the shipped seam into enforced role separation.

## Reasoning

The model is the surviving answer after the inquiry's critique tested it against the real code and the solo-founder reality.

**What survived cleanly.** The capability model (gate-not-router) survived its strongest objection — "you're rationalizing the status quo; the actions *are* scattered today." It survived on two code facts the objection can't answer: operator-invoked operations exist that have no web route at all (so "the surface is a router" can't express them), and the domain actions have real transaction homes a façade would have to duplicate. The model also *changes* the gate (flat → role) while only keeping the location, so it is not status-quo preservation. The sign-table invariant survived as the cheapest, highest-value piece — the built reads literally derive balances through that table, so a missing entry is a real silent corruption, not a hypothetical.

**What was refined, not killed.** Two claims were correct in spirit but imprecise, and got sharpened. The "dispute = a compensating settlement" claim was refined into the two-level reuse of §7 — this is the single most important correction in the inquiry, because it is exactly where a developer reading the prior finding would build the wrong thing (either forcing a dispute through the per-task-hold engine, or hand-rolling a transfer that forgets the balanced pair and breaks conservation). The "ship the gate seam without the store" claim was refined to state honestly that the interim provides the seam and vocabulary but not yet role *distinction* — correct for solo scale, but not to be oversold.

**What was killed.** Three alternatives died. The `/admin` façade (relocate every action under one router) was killed by the no-route-callers fact and the duplication cost; it survives only as an optional thin presentation layer, never the model. Per-task separation-of-duties *enforced now* was killed because the solo founder holds all roles, so a "same person can't verify and release" block would stop the founder operating at all — it is deferred to the first hire (with a cheap "who verified this" stamp added early). A single merged worklist queue (one inbox with a "kind" field) was killed because the built queue rows are genuinely heterogeneous (a proof reference vs a per-user proof count) — merging would throw away the typed shapes already shipped; the useful kernel survives only as a counts-index over the typed queues.

## Open Questions

### Blocked
- The **dispute and release builds** cannot be sensibly finalized until it is clear that real money is in play — there are no disputes at the points-only, single-operator stage. Both are deferred with explicit revival gates (real-money-near / first-dispute-imminent for dispute; the dashboard release decision for release).

### Refinement Triggers
- **The role store** (`User.role` + the migration) re-opens at the first administrative hire — that is when role *distinction* (moderator ≠ operator ≠ admin), not just the seam, becomes load-bearing.
- **Per-task separation-of-duties enforcement** re-opens at the first hire — the "same person can't verify and release one task" block activates then; until then only the "who verified this" stamp is added.
- **The audit-face** graduates from a minimal read to a full accountability surface (immutable export, per-operator scoping) when there is a second operator or real external scrutiny.

### Research Frontiers
- The **identity-extraction sensitivity tier** (whether, and to which role, the encrypted identity-document bytes are ever exposed in the dashboard) is inherited as open from the roles inquiry. Until decided, the extraction reads stay metadata-only. Resolving it is a privacy/policy decision beyond this structural inquiry.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
R3    Open the STRUCTURAL-layer inquiry (what the seat exposes)    project    teleological    INVESTIGATE-FRONTIER    MED

lets do this , dive deeper and explore meaning gaps

but first make sure to check relevant codes from existing codebase
```

</details>
