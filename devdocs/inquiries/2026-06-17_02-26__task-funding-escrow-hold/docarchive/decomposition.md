# Decomposition — Task Funding + Escrow-Hold

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/_branch.md` (decomposing the SV6 model from `sensemaking.md`: funding = a **reconciliation problem** + an **`escrow_hold` ledger** + a **strict funded-gate** + a **funding flow** + an **operator queue**; TON-Connect-primary; escrow-hold ≠ two-phase-hold).

---

## Step 1–3 — Coupling Map (with top-down + bottom-up validation)

**Atoms (bottom-up, irreducible):** a finalized incoming tx (sender · amount · comment · tx-hash · rail) · a deposit→task match · an `escrow_hold` ledger row · a `Task.funding_status` flag · a TON-Connect payment request · an unmatched-deposit case · a refund send.

**The two seams that bound the concept (interfaces out, per the NOT-list):**
- **Settlement seam (with C3):** settlement transfers value from a task's `escrow_hold` to a Jumper's earned balance (a ledger-internal move). The escrow representation + the refund live here; the *transfer to a Jumper* is C3's.
- **Rail seams (with C4):** funding **consumes** the rail's *receive/confirm* side (the finalized-incoming-tx feed) and **emits** to the rail's *send* side (a refund). The on-chain send internals are the rail's.

```
   C4 rail (receive) ──finalized-tx feed──► [P1 watcher] ──deposit event──► [P2 reconciler + funded-gate]
                                                                                │ write escrow_hold     │ unmatched/under/over
   [P4 funding flow] ──constructs TON-Connect request──► (Launcher approves) ──►│ flip funding_status   ▼
        │ reads status (pending→funded)                                         ▼                   [P5 operator queue]
        ▼                                                              [P3 escrow ledger ops]──refund──► C4 rail (send)
   [P7 Task lifecycle + funding_status]                                  (hold · refund-to-sender+override ·
   [P6 points-funding] ──internal debit──► P3 + P7 (no watcher/reconciler)        settlement-transfer interface → C3)
```

- **Strong coupling kept inside a piece:** match + apply-gate + write-escrow + flip-status (the reconciler owns the whole "is this funded?" decision) → P2. hold + refund + the settlement interface (all escrow ledger movements) → P3.
- **Boundaries cut at low coupling:** the **watcher (P1)** is chain-specific I/O (subscribe, read finalized txs, parse native-comment + jetton-forward-comment) — cleanly separable from the rail-agnostic matching logic via a **finalized-deposit event**. The **points path (P6)** shares only the escrow-ledger + funded-status (no watcher/reconciler) — a separable parallel path.
- **Bottom-up check:** the atoms group into these pieces; the shared `escrow_hold` ledger (P3) is correctly an interface to settlement, not split. Top-down ↔ bottom-up **agree → HIGH confidence**, except the **TON-Connect funding request** (P4) rests on an external unknown (the TON-Connect payment-request + proof API) flagged MED.

---

## Step 4 — Question Tree (the buildable pieces)

**P1 — The deposit watcher.** *How does the platform learn, reliably and once, that a finalized deposit arrived?*
- Verify: [ ] subscribes/polls the platform wallet's incoming txs (native TON **and** USDT-on-TON jetton transfers) · [ ] emits only on **finalized** (not mempool) · [ ] each tx-hash processed **once** (idempotent) · [ ] emits a deposit event `{sender, amount, comment, tx-hash, rail}`.
- *Launch:* poll a TON API (toncenter/TON API) for finalized incoming txs + parse the comment. *Leaner alt:* the operator pastes/confirms a tx by hand (no watcher). *Graduates:* a lite-server subscription; jetton-watch as the USDT fast-follow.

**P2 — The reconciler + funded-gate (the integrity core).** *Given a finalized deposit, which task does it fund, and is the task now truly funded?*
- Verify: [ ] matches the deposit to a task (by comment / TON-Connect correlation) · [ ] applies the **gate**: finalized ✓ + amount **≥ budget** + matched + recorded-once + **rail matches the task's rail** · [ ] on pass → writes `escrow_hold` (P3) + flips `Task.funding_status=funded` (P7) · [ ] **errs toward NOT-funded** (any doubt → the queue, never a false-funded) · [ ] unmatched / under-budget / over-budget / wrong-rail → the operator queue (P5) (over → fund + refund excess).
- *Launch:* comment→task lookup + the gate rule. *Leaner alt:* the operator matches every deposit. *Graduates:* per-task deposit addresses (the address identifies the task) when comment-stripping recurs.

**P3 — The escrow ledger ops.** *How is held money represented, refunded, and handed to settlement — on the existing ledger?*
- Verify: [ ] a hold = an `escrow_hold` `Payment` row (reuse the type) earmarked to the task + carrying the **sender** (for refunds) · [ ] **escrow-hold is a DISTINCT entry kind from the outbound two-phase-hold** (don't conflate) · [ ] a **refund** debits escrow → sends to the captured funding sender, with an **operator-override** for exchange-originated/non-controlled senders · [ ] exposes the escrow→balance **transfer interface** that settlement (C3) calls; never lets a task's escrow be double-spent.
- *Launch:* `escrow_hold` rows + a refund path. *Leaner alt:* operator-executed refunds. *Graduates:* automated refund triggers (expiry/cancel).

**P4 — The funding flow / UX (two clients).** *How does the Launcher pay, with the least chance of error?*
- Verify: [ ] constructs the funding request — **a TON-Connect payment request (to-address + amount + task-comment, all pre-set)** the Launcher approves — so the comment can't be wrong · [ ] **comment + deep-link** (`ton://transfer?...&text=taskid`) as the manual fallback · [ ] a **pending→funded** state (reads `Task.funding_status`) · [ ] bot + web, server-driven (the clarifier-card pattern) · [ ] pins the **rail** in the request (no cross-rail).
- *Launch:* TON-Connect-primary + deep-link fallback. *Leaner alt:* show address + comment to copy (manual). *Graduates:* richer status/receipts.

**P5 — The operator queue.** *What happens to a deposit the system can't auto-resolve?*
- Verify: [ ] an admin surface listing unmatched / under-budget / over-budget / wrong-rail / late deposits · [ ] the operator can **match-to-task**, **refund** (P3), or **resolve** · [ ] reuses the operator role (`OPERATOR_USER_IDS`) · [ ] dust/spam filtered out.
- *Launch:* a thin admin list + match/refund actions. *Leaner alt:* the operator works from raw tx data + manual ledger entries. *Graduates:* auto-resolution rules as patterns emerge.

**P6 — The points-funding path.** *How is a task funded in the `points` backend (no crypto)?*
- Verify: [ ] debits the Launcher's points balance · [ ] writes an `escrow_hold` (in points) + flips funded — **no watcher, no reconciler** · [ ] instant-funded (no finality wait).
- *Launch:* an internal points debit. *Leaner alt:* the same. *Graduates:* n/a (this is the trivial path).

**P7 — The Task lifecycle + funding-gate model change.** *How does the task model + launch path change so funding precedes go-live?*
- Verify: [ ] `Task` gains a `funding_status` (unfunded → funding_pending → funded → settled/refunded) — a **derived gate flag**, not the money source-of-truth (the ledger is) · [ ] the launch path changes: **create → funding_pending (not immediately open) → funded (open to Jumpers) only when P2 confirms** · [ ] an **unfunded-task expiry** (a funding deadline) · [ ] a migration.
- *Launch:* the status enum + the gated launch path + an expiry. *Leaner alt:* a single `is_funded` bool. *Graduates:* a richer funding state machine.

---

## Step 5 — Interface Map

| Source → Target | What flows | Direction |
|---|---|---|
| C4 rail (receive) → P1 | the finalized-incoming-tx feed (the rail's receive side) | one-way (in) |
| P1 watcher → P2 reconciler | a finalized-deposit event `{sender, amount, comment, tx-hash, rail}` | one-way |
| P2 reconciler → P3 escrow | write `escrow_hold(task, amount, sender)` | one-way (write) |
| P2 reconciler → P7 | flip `Task.funding_status = funded` | one-way (write) |
| P2 reconciler → P5 queue | unmatched / under / over / wrong-rail events | one-way |
| P3 escrow → settlement (C3) | the escrow→Jumper-balance **transfer interface** | one-way (out, the seam) |
| P3 refund → C4 rail (send) | a send-instruction to the captured sender (+override) | one-way (out) |
| P4 flow → P2 / P1 | constructs the funding request (TON-Connect/deep-link); the Launcher's approval → a deposit P1 sees | indirect (via the chain) |
| P4 flow → P7 | reads `funding_status` to show pending→funded | one-way (read) |
| P6 points → P3 + P7 | write `escrow_hold`(points) + flip funded (no P1/P2) | one-way (write) |
| P5 queue → P2 / P3 | operator resolution → match (P2) or refund (P3) | one-way (call) |

**Hidden-coupling (assumptions) check:** (a) **idempotency spans P1 + P2** — recorded-once is enforced at the tx-hash level (P1) AND the task level (P2 double-deposit); both named. (b) **sender capture** — P2 records the sender from P1's event → P3's refund uses it → must be the controlling wallet (the exchange-override nuance in P3/P5). (c) **escrow-hold ≠ two-phase-hold** — P3 keeps them distinct ledger entry kinds (the frame-exit catch). (d) **single-rail-per-task** — P1's event carries the rail; P2 checks it matches the task's rail (E-WRONG-RAIL).

---

## Step 6 — Dependency Order

- **Tier 0 (data layer):** **P7** (Task lifecycle + `funding_status` + the gated launch path) + **P3** (escrow ledger ops — the `escrow_hold` representation + refund). The substrate everything writes to.
- **Tier 0.5 (external validation, parallel):** validate the **TON-Connect funding API** (construct a payment request + receive a sender proof) — gates P4's TON-Connect-primary; comment-fallback if absent (same quarantine shape as the @wallet one outbound).
- **Tier 1 (the core):** **P1** (watcher) ← the rail's receive feed · **P2** (reconciler + funded-gate) ← P1's events + P3 (escrow write) + P7 (status flip).
- **Tier 2 (parallel):** **P4** (funding flow) ← P2/P7 + the Tier-0.5 validation · **P5** (operator queue) ← P2 + P3 · **P6** (points-funding) ← P3 + P7 (no P1/P2).

No circular dependencies. Critical path: **P7 → P3 → P1 → P2 → (funded)** — model → escrow → watch → reconcile-and-gate. P4/P5/P6 hang off.

---

## Step 7 — Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** Each piece works via its interfaces; the shared `escrow_hold` ledger (P3) is an explicit seam to settlement (not duplicated); the funded-gate idempotency spanning P1+P2 is named.
- **Completeness — PASS.** Covers watch + reconcile + gate + escrow + flow + queue + points + lifecycle. The **settlement transfer (escrow→balance) and the rail's on-chain send** are correctly interfaces out, per the `_branch` NOT-list — not gaps.
- **Reassembly — PASS.** The Launcher funds (P4 constructs the TON-Connect request) → approves → the deposit lands → P1 sees the finalized tx → P2 reconciles (match + gate) → P3 writes `escrow_hold` + P7 flips funded → the task opens to Jumpers; unmatched → P5; refund → P3→rail; points → P6. The concept reconstructs.

**Determination-mechanism check:** the three runtime determinations — "which task owns this deposit?" (P2 matching), "is the task funded?" (P2 gate rule), "is the deposit final?" (P1) — each have an explicit mechanism/piece. Not missing.

**Full (4 more):**
- **Tractability — PASS (notes):** P6/P7 are small; P3/P4/P5 are single-focus; **P2 (reconciler + gate — the integrity core) and P1 (watcher — chain I/O incl. jetton) are the heaviest** — coherent pieces; both will likely recursively decompose at build time.
- **Interface clarity — PASS.** All cross-piece flows + the rail-receive/settlement seams + the four hidden-coupling spots are explicit.
- **Balance — PASS (lean):** P1 + P2 carry more than the rest — honest, since the reconciliation + integrity-gate + chain-I/O is genuinely where the concept's difficulty lives.
- **Confidence — PASS.** Top-down SV6 sub-systems ↔ bottom-up atoms agree; the one MED is P4's TON-Connect funding-API external unknown (comment-fallback defined).

**Verdict: PROCEED to Innovation.** Task funding decomposes into 7 pieces around one idea — *reliably match a finalized deposit to a task and hold it on the ledger, erring toward not-funded.* Innovation should focus on (a) the heaviest pieces P2 (the gate's err-not-funded integrity + the matching) and P1 (the watcher + finality), and (b) emergent simplifications (e.g. does TON-Connect-initiated funding let P1+P2 nearly collapse — the platform *knows* the expected deposit, so matching becomes a correlation, not a search; could points-funding + the escrow ledger let a `points`-first launch defer the whole watcher/reconciler).
