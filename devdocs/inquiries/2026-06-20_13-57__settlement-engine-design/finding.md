---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Settlement Engine Design

## Question

From the user, before building it: *"lets dive deep into this — how it should be and how it shouldn't be, and make sure we don't have meaning gaps."*

The **settlement engine** is build item #1 of the Crowdjump money loop — the code that, when a task resolves, **moves the money exactly once**: on approve, pay the Jumper (their share, minus commission) from the Launcher's held funds; on reject/expiry, refund the Launcher. It's the scariest, highest-correctness piece, built against a **stub verdict** (an operator "approve" button — no gateway or criterion yet) and **backend-agnostic** (points and crypto differ only in the final send). The settlement *spine* already exists (the ledger, the on/off backend flag, the Payment model). The ask: design how the engine should and shouldn't work, and **surface every meaning gap before writing it.**

## Finding Summary

- **The headline: the database enforces "exactly once," not the application code.** The guarantee isn't a Python check (a race or a retry can slip past one) — it's a **unique key the database refuses to insert twice**, written *in the same transaction as the payout*. A duplicate settlement fails on the key, which rolls back the payout. That's the real mechanism.

- **Three money-conservation invariants are the whole "should-be":** (1) **exactly-once** — each jump settles once, *pay or refund, never both*; (2) **conservation** — the total released for a task never exceeds what was held; (3) **completeness** — *every* way a task can end releases its share, so no money is ever stranded.

- **Three concrete schema gaps were found in the existing code — all fixable in one migration.** The Payment table has **no unique constraint** (so exactly-once isn't enforceable yet), the type vocabulary has **no REFUND type** (a refund credits the Launcher but has no clean type), and **COMMISSION is recorded as a debit with no defined recipient** (the commission flow is undecided).

- **The one genuine product decision — and it must be settled before coding the release — is the commission model.** Is commission taken *off the top* (the Jumper earns `you_earn` minus commission) or *on top* (the Launcher pays `you_earn` plus commission)? At what rate? The recommendation is off-the-top with a configurable rate, but it's the user's call, and the payout math depends on it.

- **The refund triggers are broader than "reject" — and every one must settle, or money strands.** Reject, forfeit, the submission deadline passing, unfilled slots when a task closes, cancellation — each refunds its share. (A submitted-but-never-judged jump stays held until the operator rules; the dispute state holds with no settlement until resolved.)

- **The design is self-healing and crypto-ready by construction — but most of that is a cheap seam, not launch machinery.** The unique key makes a retry safe (re-clicking after a crash can't double-pay); the existing `status`/`tx_ref` fields are already the primitives for a future "record intent now, send later" outbox; a reconciliation sweep can later automate crash-recovery. At launch, you build the must-have core and *lay* the seams — you don't build the outbox/sweep infra for a points send that's a no-op.

- **The way you trust this code is a double-entry test oracle.** Rather than hand-written assertions, the test suite asserts accounting identities (per task, money-in = money-out; globally, money is conserved) after random sequences of approve / reject / double-click / retry / crash. That's how you *prove* exactly-once and no-over-release.

## Finding

### Why the framing matters

This is the code where a bug is money quietly going to the wrong place — paid twice (the platform bleeds), paid and refunded (spent twice), or never paid (an honest worker cheated). And the bugs happen under exactly the conditions hardest to get right: double-clicks, network retries, races, crashes. So the user's instinct — *get the meaning gaps out before writing it* — is exactly right.

### The should-be: three invariants, enforced structurally

**1. Exactly-once — the database is the guarantee.** Each jump gets a single **settlement record with a unique key** (its jump id). The release writes that key **in the same transaction** as the payout rows. If the same jump is settled again (a double-click, a retry), the second attempt fails to insert the key, and the database rolls the whole transaction back — including the payout. So a duplicate is a no-op, structurally. A **row-lock** additionally serializes two simultaneous attempts. The key is **per-jump**, not per-(jump, outcome) — so a jump settles **once, total**: *pay or refund, never both*.

The load-bearing detail, stated plainly: it is not enough that "a unique key exists." The unique-key insert and the payout must be **one atomic transaction**, so that a duplicate failing the key takes the payout down with it.

**2. Conservation — released ≤ held, checked under the lock.** A task holds the Launcher's budget (an escrow hold). Each jump's settlement releases a share; the sum of releases must never exceed the hold. There's no stored "remaining" field — it's a **derived query** (`hold − sum-of-releases-so-far`), computed the same way balances are already derived, **inside the same row-lock** as the release so two concurrent settlements can't both pass the check and over-pay.

**3. Completeness — every terminal path settles.** Money must never be stranded. Every way a jump or task can end releases its share:
- jump **verified** → pay the Jumper (net) + record commission;
- jump **rejected / forfeited / submission-deadline-passed** → refund that slot to the Launcher;
- **unfilled slots** when the task closes → refund those shares;
- task **cancelled** → refund the remaining hold;
- task **disputed** → hold (no settlement until resolved — the claw-back hook).

Plus two surrounding properties: **atomicity** (one settlement = one database transaction — on points the send is a no-op, so the ledger row *is* the settlement) and **finality** (settlement is one-way at launch; a wrong verdict becomes a dispute → claw-back, which is deferred).

### The shouldn't-be (the anti-patterns)

Each is a violated invariant: **pay twice** (no unique key); **pay and refund** the same jump (key not per-jump); **over-release** (no conservation check, or it's outside the lock); **non-atomic** (payout written but commission not, on a partial failure); **money stranded** (a terminal path with no settlement); **Python-only idempotency** (a check a race slips past); **float money math** (already avoided — the amount is exact `Numeric`).

### The meaning gaps — found, and resolved

The deep-dive surfaced these against the actual code:

- **No unique constraint (a gap → fix it):** the Payment model has none today, so exactly-once isn't enforceable. Add a per-jump unique settlement key (a small `Settlement` table keyed unique on `jump_id`, or a unique index). One migration.
- **No REFUND type (a gap → fix it):** the type vocabulary is deposit/withdrawal/escrow-hold/payout/commission — a refund (a credit back to the Launcher) has no clean type. Add a `REFUND` (+1) type. Same migration.
- **The commission flow (the USER decision → settle first):** commission is currently a debit with no defined recipient. The *model* is a product choice — **off-the-top** (held = `num_jumpers × you_earn`; the Jumper earns `you_earn − commission`; the platform takes the cut) vs **on-top** (the Launcher pays `you_earn + commission`). Recommendation: off-the-top with a configurable rate. Whatever the choice, the invariant `held-per-jump = net + commission` holds. **This must be decided before coding the release, because the payout math depends on it.**
- **The refund-trigger set (enumerate → no money stranded):** broader than reject, as listed above.
- **Atomicity / finality / conservation-enforcement:** resolved as the invariants above — engineering, not open questions.

### Right-sizing: what to build now vs. lay as a seam

The full self-healing architecture (a settlement record + an outbox for the send + a reconciliation sweep + double-entry tests) is the right *shape* — but most of it is a cheap seam at a points launch, not machinery to build:

- **Build now (the must-have core):** the schema migration (unique key + REFUND type); the release operation (atomic key+payout, row-lock, conservation-in-the-lock, write COMPLETED rows directly); the enumerated triggers (driven by a stub operator button); and the **double-entry test oracle** (the way you trust it).
- **Lay the seam, don't build it (crypto/scale graduations):** keep the `backend.send()` call abstracted (it already is) — that's the **outbox seam**; the existing `status`/`tx_ref` fields are already the primitives for "record intent, send later" when crypto arrives. A crash at launch is **operator-recoverable** (re-click approve — the unique key makes it safe); the **automated reconciliation sweep** that does this without a human is a scale graduation.

So: build the conservation core and the test oracle; keep the send abstracted; defer the outbox and the sweep.

## Next Actions

### MUST
- **What:** Settle the **commission model** with the user (off-the-top + a configurable rate, recommended; on-top is the alternative).
  - **Who:** the user.
  - **Gate:** **before** coding the release — the payout math depends on it.
  - **Why:** the one genuine product decision in the engine.

- **What:** The **schema migration** — a per-jump unique settlement key + a `REFUND` (+1) type.
  - **Who:** backend.
  - **Gate:** the DB-level exactly-once foundation; before the release.
  - **Why:** exactly-once and refunds aren't representable without it.

- **What:** The **release operation** — `settle(jump)`: under a row-lock, insert the unique key + write the COMPLETED payout/commission (or refund) rows in **one transaction** (a duplicate rolls back), conservation-checked in the same lock, calling the abstracted `backend.send()`.
  - **Who:** backend.
  - **Gate:** the core; after the migration + funding + the commission decision.
  - **Why:** the highest-correctness piece of the whole project.

- **What:** The **double-entry test oracle** — assert the accounting identities under random approve/reject/double-click/retry/crash sequences.
  - **Who:** backend tests.
  - **Gate:** alongside the release.
  - **Why:** it's how the scariest code earns trust.

### COULD
- **What:** Wire the **enumerated triggers** (stub operator approve/reject + the refund paths).
  - **Who:** backend.
  - **Gate:** after the release exists.
  - **Why:** completeness — every terminal path settles. **Depends-on:** MUST "the release operation." GATED.

### DEFERRED
- **What:** The **outbox** (record-intent + async sender) and the **automated reconciliation sweep**.
  - **Gate:** revived with the TON rail (outbox) / at scale (sweep).
  - **Why (if revived):** the outbox makes the non-transactional crypto send safe; the sweep automates crash-recovery. At launch, the abstracted send + idempotent re-click suffice.
- **What:** The **submitted-never-verified timeout** policy.
  - **Gate:** revived when verdict latency becomes a real problem.
  - **Why (if revived):** a completeness edge (auto-release was killed as a launch default, so it stays held until the operator rules).

## Reasoning

- **"A unique key = exactly-once" SURVIVED but was sharpened:** the guarantee is the unique key inserted *in the same transaction as the payout* (a duplicate rolls the payout back), plus a row-lock for concurrency — not merely the existence of a key.
- **The outbox + sweep were REFINED to crypto/scale graduations:** for a points launch the send is a no-op, so building the intent/sender/sweep infra now is premature; keeping `backend.send()` abstracted is the cheap seam, and the existing `status`/`tx_ref` are already the primitives.
- **Conservation-as-a-derived-query SURVIVED with a caveat:** the check and the write must be inside the same lock, or two concurrent settlements over-pay.
- **The double-entry test oracle SURVIVED at high confidence** as the must-build-now way to prove money-correctness.

## Open Questions

### Blocked
- The release can't be coded until the **commission model** is chosen (the payout math depends on it).

### Refinement Triggers
- The **outbox** moves from deferred to required when the TON rail lands (a real, non-rollback-able send).
- If the per-task conservation query becomes slow at volume, add an aggregate/index — but only then.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
[recap: "one engine, that runs many settlements over the life of the platform, each guaranteed to pay exactly once."] lets dive deep into this how it should be and how it shouldnt be and make sure we dont have meaning gaps.
```

</details>
