---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Admin Dashboard — the structural layer (what the seat exposes)

## Question

Crowdjump is a Telegram marketplace where task-posters ("Launchers") pay verified humans ("Jumpers") in crypto/points for digital tasks, proven by a screen-recording. A human operator runs the trust-and-money work by hand during the cold-start phase. A prior inquiry fixed the *meaning* of the admin dashboard — it IS the **Operator's Seat** (the human doing the jobs the system will later automate, over the same money loop without ever breaking it), with two faces (a Worklist of parked decisions; a State-of-the-World of money/activity oversight) and a set of authorities (verify a proof · release a payment · reverse a dispute · extract identity attributes). Since then the user resolved the open money-decisions: release is **configurable** (auto-pay on verdict, or a separate confirmation); a dispute is an **operator-directed transfer** (the operator picks who eats the loss — system / jumper / launcher — and who is paid back — jumper / launcher); and that "system eats the loss" option forces a **real platform account**.

This inquiry is the next layer: **at the structural level, what does the Operator's Seat EXPOSE?** — the endpoints, the database schema changes, and the seams for later — designed for *now*, with the future graduations left as seams (not built). It does NOT design the operator's step-by-step workflows (that's the next, "process" layer), and it does NOT re-open the meaning.

The read-only half of the seat is **already built** in code (`GET /admin/overview`, `/admin/users`, `/admin/worklist/verdicts`, `/admin/worklist/extractions`); this layer designs the rest — the action surface and the schema it needs.

## Finding Summary

- **The whole exposed surface is an endpoint inventory over FOUR small schema changes** — and each change is a *recombination of a money-loop primitive that already exists*, not new machinery. The only genuinely new database entity is the `Dispute`. This is why a solo founder can build it incrementally.

- **Release (the G1 decision), structurally:** a `Task.auto_release` flag (stamped at funding from a global default, just like the existing `commission_rate`) decides auto-pay vs hold. The global default flips to **manual at launch**. A jump that's verified-but-not-yet-paid is simply *a VERIFIED jump with no settlement record* — so **no new jump status is needed**; the existing `Settlement` row already IS the "paid" marker. The money engine (`settle_jump`) is **unchanged** — only its caller branches (settle now, or defer to a separate `release` action).

- **The dispute transfer (the G2 decision), structurally:** a dispute is resolved by a **balanced pair of ledger rows** — a debit on the loss-bearer and an equal credit on the beneficiary — so money is *conserved by construction* and the append-only ledger is never edited. It is built as a thin, general `record_transfer(from, to, amount, reason)` function, resolved **exactly once** by a lock-and-status-guard on the `Dispute` row (the same pattern the existing `close_out`/`cancel_task` use).

- **The system account (the G3 decision), structurally:** a **reserved `User` row** (a well-known `SYSTEM_USER_ID`). Because the ledger already works on any user, the platform's money is just this user's balance — no new "account" machinery. It carries guard-rails: hidden from the user lists, can't log in or take tasks.

- **One cheap, high-value hardening to add now (the `_SIGN` fix):** the ledger derives every balance from a hand-maintained map of "payment-type → +1/−1 sign." Adding a new payment type (which the dispute transfer does) and *forgetting* its sign would silently corrupt every balance — the single worst hidden trap this inquiry found. A ~3-line assertion that the sign-map covers every payment type kills that trap permanently.

- **Build order (independent threads + one chain):** the **release** work is self-contained and the highest-value first build (it unblocks the payment-release queue). The **dispute** work is a small cluster — the transfer primitive and the system account come first, then the dispute entity that uses both. The extra read views and the seams are independent and can come anytime.

- **One change ripples into already-shipped code:** flipping the release default to manual means the existing money-loop tests (which assume verdict-pays-immediately) must be updated to opt into auto-release. A bounded, required chore — not a redesign.

- **The big future is named and deferred:** all of this is the first step toward standard double-entry bookkeeping (every move a transfer between real accounts). The finding *names* that graduation so the dispute primitive is built as its first brick — but does NOT build it now; it belongs with the eventual crypto-rail rewrite.

## Finding

The goal here is to turn a fixed *meaning* (the Operator's Seat) into a *buildable surface* without over-building — and, along the way, to surface the schema changes the resolved money-decisions force, so the build doesn't hit surprises. The answer below is a "build it now" spec for the near-term surface plus a "seam, don't build" map for the future.

### 1. The endpoint inventory (what the seat exposes)

All operator-gated. A `*` marks what already exists in code.

- **State-of-the-World (read views):** the system overview\* (money positions + busyness) · the users list\* (balances, earnings, task-counts) · a per-user detail view (new) · a per-task detail view (new) · the system account's position (new, folded into the overview).
- **Worklist (queues of parked decisions):** the proof-verdict queue\* · the attribute-extraction queue\* · the **payment-release queue** (new — verified jumps awaiting release) · the **dispute queue** (new — open disputes awaiting resolution).
- **Actions (the authorities):** the proof `verdict`\* · the attribute `extract`\* · `release` (new — pay a verified jump) · `open-dispute` + `resolve-dispute` (new — the operator-directed transfer).

### 2. The four schema-deltas (the new structure the authorities force)

Each is a small migration that reuses an existing pattern.

**Delta 1 — Release config (`Task.auto_release`).** A boolean on the task, stamped at funding from a global setting (default *manual* at launch), exactly the way `commission_rate` is already stamped. In *auto* mode, ruling a proof "verified" settles immediately (today's behavior). In *manual* mode, the verdict marks the jump VERIFIED but does NOT pay; a separate `release` action pays it. "Verified but unpaid" needs no new status — it is just *a VERIFIED jump that has no `Settlement` row yet*, which is also exactly the payment-release queue's query. Critically, the money engine `settle_jump` is untouched; only its caller (`rule_jump`) gains an `if auto_release` branch. (Open sub-point: whether the flag also gates Launcher refunds on rejection — recommended *no*, refunds stay immediate, since they return the Launcher's own money.)

**Delta 2 — The `Dispute` entity.** A new table: which jump it's against, who opened it, its status (open / resolved), the amount, the reason, and the resolution (who bore the loss, who was paid). The dispute is against a *jump* (the jump's payout is what's contested; a task-level view is just its jumps' disputes). At cold-start the *operator* opens disputes (hearing complaints out-of-band); user-filed disputes are a later addition. The **amount is entered by the operator** at resolution — this dissolves a subtle ambiguity (the Jumper received `you_earn` minus commission, while the task held the gross `you_earn`; rather than hard-code which, the operator simply states the amount per case, defaulting to the gross `you_earn`).

**Delta 3 — The transfer (a balanced ledger pair).** Resolving a dispute moves money from a chosen loss-bearer to a chosen beneficiary. Structurally this is **two ledger rows**: a new `DISPUTE_DEBIT` (a −1 type) on the loss-bearer and an equal `DISPUTE_CREDIT` (a +1 type) on the beneficiary, written in one transaction, linked to the dispute. Money is conserved because the pair sums to zero; history is never edited (the meaning layer's inviolable rule). Two rows are *required* — not a stylistic choice — because the ledger assigns each payment-type a single fixed sign, so one type cannot be both the debit and the credit. The whole thing is built as one thin, general function — `record_transfer(from, to, amount, reason)` — so it isn't a dispute-only hack. Exactly-once is guaranteed by locking the `Dispute` row and checking its status (open → resolved) before writing — the same lock-and-guard the existing `close_out` and `cancel_task` use; a second resolve attempt is refused.

**Delta 4 — The system account (a reserved user).** "The platform" becomes a real, debitable balance by reserving one well-known `User` (a `SYSTEM_USER_ID`). Because every ledger operation already keys on a user id, the platform's money is just this user's balance — no separate account type to build. It is guarded: filtered out of the admin user lists, unable to log in (no credentials) or take tasks. (The platform's double-entry self-check *should* include this balance — it's real money.)

### 3. The one hardening to add now: the sign-map totality check

The ledger turns rows into balances using a hand-written map from each payment type to its sign (+1 or −1). Delta 3 adds two new types. If a future type is ever added without its sign entry, the row would be silently *omitted* from every balance — a money-correctness bug that wouldn't announce itself. A three-line assertion that "every payment type has a sign" (checked at startup or in a one-line test) makes that omission fail loudly forever. It is the cheapest high-value change here, and it should land *with* the transfer work.

### 4. The seams (designed, not built)

Two future graduations get a *shape* now so the surface won't need rework later:

- **The audit face** — the code already records an event on every operator action; a single read endpoint over those rows is the seam. Cheap enough to ship whenever; it becomes the operator-accountability view when there's a second operator or real money.
- **Maker-checker** — give the operator-gate an `action` parameter (`require_operator(op, action="release")`). It is ignored today (every action just means "is an operator"), but it is exactly where per-role permissions (a verifier who is not a releaser) attach later.

### 5. The deferred graduation: double-entry

Everything above is the first step toward standard double-entry bookkeeping, where *every* money move — settle, refund, commission, dispute — is a transfer between real named accounts (escrow, revenue, system), and the sign-map disappears because each row carries its own debit/credit direction. That is the eventual, cleaner architecture. It is deliberately **not built now**: it would rewrite the just-built settlement engine, which isn't warranted at the current scale. It is named so that today's `record_transfer` is built as its first brick (general, not a hack), and its natural adoption point is the eventual crypto-rail rewrite, when the engine is being touched anyway.

## Next Actions

From the inquiry's onward route-map (`routelister.md`, kept in this folder). The structural surface is fixed; these are the build steps in dependency order.

### MUST
- **What:** Build the **release** delta — `Task.auto_release` (global default = manual) + the `rule_jump` caller-branch + a `release_jump` action + the payment-release queue endpoint.
  **Who:** a backend build task.
  **Gate:** ready now — it's independent of the dispute work and unblocks the payment-release queue the user asked about.
  **Why:** implements the resolved release decision (G1); self-contained; highest-value first build.
- **What:** **Update the existing money-loop tests** to opt into auto-release (or keep an auto test-default) when the global release default flips to manual.
  **Who:** the same release build task.
  **Gate:** condition-bound — together with the release delta (the default flip breaks the verdict-pays tests otherwise).
  **Why:** prevents the release change from red-lining the existing suite; a bounded chore.
- **What:** Add the **sign-map totality check** (assert every payment type has a sign).
  **Who:** the transfer build task.
  **Gate:** condition-bound — land it *with* the new dispute payment types.
  **Why:** permanently closes the worst hidden trap (a silently sign-less payment type corrupting balances).

### COULD
- **What:** Build the **dispute cluster** — the transfer primitive (`record_transfer` + the two payment types + the dispute link), then the system account (reserved user + guards), then the `Dispute` entity and its open/resolve actions + the dispute queue.
  **Who:** a backend build task (after the release delta).
  **Gate:** condition-bound — after the commission-ripple decision (below) is made.
  **Why:** implements the dispute authority (G2/G3). Designed now; built after release per the dependency order.
  **Depends-on:** MUST item "the sign-map check" (the transfer adds the types) and the commission-ripple decision. GATED — do the sign-map check with it, and decide the ripple first.
- **What:** Build the **read detail views** (per-user, per-task) and the **seams** (the audit-read endpoint; the `action` parameter on the operator-gate).
  **Who:** a backend build task.
  **Gate:** ready anytime — pure additive reads / cheap seams.
  **Why:** rounds out the State-of-the-World face and shapes the FORWARD graduations.

### DEFERRED
- **What:** The **full double-entry** refactor (escrow/revenue/system all real accounts; rows carry their own sign; all moves unify as transfers).
  **Gate:** revival — bundle with the TON crypto-rail rewrite (when the engine is being rewritten anyway).
  **Why (if revived):** the cleaner eventual accounting architecture; conservation becomes structural rather than a derived check.
- **What:** Partial-amount disputes + user-filed disputes.
  **Gate:** revival — when disputes are frequent / real money is in play (not on points at solo scale).
  **Why (if revived):** richer dispute handling once the volume justifies it.

## Reasoning

The surface is the surviving design after the critique stress-tested each piece against the real code and the solo-founder/points reality.

**What survived cleanly.** The release delta survived because keeping `settle_jump` unchanged (the caller branches) preserves the exactly-once money core, and "verified-but-unpaid = a VERIFIED jump with no settlement" reuses the existing settlement row as the marker — no new jump status, single source of truth. The balanced-pair transfer survived because it's the *only* conservation-safe shape given the ledger's fixed-sign-per-type rule, and the lock-and-status-guard is the codebase's existing exactly-once pattern. The sign-map totality check survived as a clean win — a near-zero-cost fix for the worst hidden trap the decomposition found.

**What was refined (not killed).** Three pieces were sound but under-specified, and got sharpened:
- The dispute *amount* was ambiguous (the Jumper's net vs the task's gross); resolved by making the amount **operator-entered** (the operator already picks the parties, so picking the amount per case dissolves the ambiguity).
- The system account as a reserved user needed explicit **guard-rails** (hide from user lists; no login; never a participant) so a non-person "user" doesn't leak into user-facing surfaces.
- The "build `record_transfer` general now" idea risked seducing into building the whole double-entry architecture prematurely; it was **bounded** to a thin function signature, with the full refactor explicitly deferred.

**What was named but deferred.** The double-entry generalization is the genuinely elegant endpoint, but building it now would rewrite the just-shipped settlement engine for a benefit that doesn't pay off at points-scale. Naming it (rather than silently dropping or prematurely building it) is what keeps today's transfer primitive from becoming throwaway.

**Nothing was killed.** The design is a sound, conservation-safe extension of the existing money loop; its only gaps were specifications, which the refinements supplied.

## Open Questions

### Blocked
- The **commission-ripple** decision blocks how the system account is built: does commission revenue *credit* the system account (making "revenue" a real positive balance disputes draw from — but changing the just-built settlement engine and its double-entry test), or stay virtual (the system account simply goes negative when it absorbs a dispute, shown as platform debt)? Recommended: **virtual-first** (don't touch the settled engine); the real-revenue version is part of the deferred double-entry graduation. Decide before building the system account.

### Refinement Triggers
- The **release refund-gate** re-opens when the release delta is built — confirm `auto_release` gates only payouts (recommended), not Launcher refunds.
- The **dispute DB-backstop** re-opens when the transfer is built — confirm whether to add a hard database uniqueness constraint on the dispute transfer as a belt-and-suspenders backstop to the status-lock (recommended yes, for money code).

### Research Frontiers
- The full **double-entry** architecture (named above) — its design is a future inquiry, naturally taken up at the crypto-rail rewrite.

### Monitoring
- After the surface is built (or its near-term subset confirmed), the **process layer** is the next sequential inquiry — the operator's step-by-step workflows and the build sequence over this surface.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
Open the STRUCTURAL-layer inquiry (what the seat exposes)
grain: project-space · kind: teleological · engagement-type: INVESTIGATE-FRONTIER · Priority: MED · Confidence: MED
Movement: the next sequential layer per _branch.md's Layer Commitment plan — the dashboard's schema/views/endpoints/the seat's surface.
WHY: the meaning is now fixed (a stable referent exists); the Layer Commitment explicitly sequenced Meaning → Structural → Process. The NOW/FORWARD split + the 4 authorities + the 2-3 faces are the structural inputs.
Guidance (compact): carry the NOW/FORWARD split in — design the NOW surface; leave seams (not builds) for the FORWARD graduations (audit-face, maker-checker).
do this
```

(Structural inputs resolved by the user during the meaning layer and just before this inquiry: G1 release = configurable auto/manual; G2 disputes = an operator-directed transfer, loss-bearer ∈ {system, jumper, launcher} × beneficiary ∈ {jumper, launcher}; G3 = a real system account, forced by G2.)

</details>
