# Decomposition — Settlement (Payout + Fee, or Refund)

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/_branch.md` (decomposing the SV6 model from `sensemaking.md`: settlement = the **verdict-triggered, per-`Jump` ledger RELEASE** of held escrow — NOT the on-chain send; payout → `PAYOUT`+`COMMISSION` into the Jumper's internal balance; refund → a debit + a refund-send to the funding sender; exactly-once is structural; commission-at-payout; operator→auto authz; points trivial).

---

## Step 1–3 — Coupling Map (with top-down + bottom-up validation)

**Atoms (bottom-up, irreducible):** a resolved `Jump` (verified/rejected/expired + its slot amount) · the verdict→branch decision (payout vs refund) · the exactly-once guard (state-guard + Jump-keyed idempotency + lock) · a `PAYOUT` row · a `COMMISSION` row · a refund debit · a refund-send (outbound, on-chain) · an operator authorization · the auto-release trigger · a points internal transfer · the `Task` settle-status rollup.

**The three seams that bound the concept (interfaces out, per the NOT-list):**
- **Verdict seam (in, from the verification component):** settlement **consumes** a resolved `Jump` (verified/rejected/expired); *producing* the verdict is the verification component's (upstream, out).
- **Withdrawal seam (out, to wallet-linkage):** for a **payout**, settlement **stops at the `PAYOUT` ledger credit** to the Jumper's internal balance; the two-phase-hold + the on-chain withdrawal-send are wallet-linkage's (downstream, out).
- **Rail seam (out, refund branch only):** the **refund** branch **emits** a refund-send to the rail's *outbound* side; the on-chain send internals are the rail's.

```
  verification ──resolved Jump (verified/rejected)──► [P1 release engine + exactly-once gate]
   component                                              │ decide branch · gate · write
                                                          ├──PAYOUT+COMMISSION──► [P2 ledger ops] ──credit──► (Jumper internal balance → two-phase-hold → withdrawal: wallet-linkage, OUT)
   [P4 authz + operator UX] ──triggers release──►        ├──refund debit────────► [P2 ledger ops]
        │ operator pay/refund (launch) / auto (graduate) ├──flip per-slot──────► [P6 Task settle-status]
        ▼                                                 └──refund-send────────► [P3 refund-send] ──► rail (send), OUT
   [P6 Task settle-status + per-slot accounting]
   [P5 points-settlement] ──internal points transfer──► P2 + P6 (reuses P1 gate; no P3, no finality)
```

- **Strong coupling kept inside a piece:** the verdict→branch decision + the exactly-once gate + the atomic ledger write (**the release engine owns the whole "release this slot, once, correctly" decision** — the gate is *enforced by* the atomic ledger transition, so they can't be separated) → P1. The `PAYOUT`/`COMMISSION`/refund-debit row mechanics + the commission computation + the `Payment.status` lifecycle (the reusable ledger substrate) → P2.
- **Boundaries cut at low coupling:** the **refund-send (P3)** is outbound/rail-specific I/O — cleanly separable from the rail-agnostic release logic via a "refund instruction." The **authorization (P4)** is *who fires* a release — separable from *the release itself* (P1). The **points path (P5)** shares only the gate + ledger + status (no send, no finality) — a separable parallel path.
- **Bottom-up check:** the atoms group into these pieces; the shared ledger (P2) is correctly an interface (reused by payout, refund, and points), not split. Top-down ↔ bottom-up **agree → HIGH confidence**, except the **refund-send (P3)** rests on the rail's outbound side (the same external unknown as the wallet-linkage/withdrawal send) — flagged MED.

---

## Step 4 — Question Tree (the buildable pieces)

**P1 — The release engine + exactly-once gate (the integrity core).** *Given a resolved Jump, which branch releases its slot, and how is it guaranteed to release exactly once?*
- Verify: [ ] consumes a resolved `Jump` (verified → payout; rejected/expired → refund) · [ ] applies the **exactly-once gate**: a slot settles only from an **unsettled** state (the `escrow_hold`→released transition is terminal/one-way; `Payment.status` pending→completed), **idempotent on the Jump id**, under a **DB row-lock** on the slot's escrow_hold for concurrency · [ ] **errs toward NOT-released** (any doubt → leave held, never double-release) · [ ] drives the atomic ledger write (P2) + the per-slot status flip (P6) in one transaction.
- *Launch:* the gate + the verdict→branch decision. *Leaner alt:* operator confirms each release by hand (still through the gate). *Graduates:* auto-release on verdict (the gate is unchanged; only the trigger changes — P4).

**P2 — The settlement ledger ops.** *How is a release/refund represented on the existing `Payment` ledger, balanced, and (for payout) split into pay + commission?*
- Verify: [ ] a verified release writes a `PAYOUT` row (the Jumper's `you_earn`) **+** a `COMMISSION` row (the platform's cut), together accounting for the slot's budget — **commission-at-payout** (held=budget; resolves the task-funding finding's blocked question) · [ ] a refund writes the escrow debit · [ ] reuses the existing `PaymentType` (`PAYOUT`/`COMMISSION`/`WITHDRAWAL`); **balance is derived** (no balance column) · [ ] `Payment.status` pending→completed/failed carries the per-row lifecycle · [ ] never lets a slot's escrow be released twice (the ledger half of P1's gate).
- *Launch:* `PAYOUT`+`COMMISSION` / refund-debit rows. *Leaner alt:* operator-entered ledger rows. *Graduates:* richer commission policy. **OPEN (out of scope):** the commission *rate/who-bears-it* (`you_earn`-net vs the budget slack) — set elsewhere.

**P3 — The refund-send (the outbound seam).** *How does a refunded slot actually reach the Launcher's wallet?*
- Verify: [ ] emits a refund-send (a `WITHDRAWAL`-type outflow) to the **captured funding sender** (refund-to-sender, inherited) · [ ] **operator-override / Launcher-confirmed address** for exchange-originated senders · [ ] `Payment.status` pending→completed/failed on the send; a failed send does **not** lose the held balance (resumable) · [ ] pins the task's rail.
- *Launch:* operator-executed refund-send (the operator signs). *Leaner alt:* operator sends from a wallet app + marks it settled. *Graduates:* platform-signed automated refund-send. **This is the ONE outbound step settlement owns** (the payout-send is withdrawal's, OUT).

**P4 — The release authorization + operator UX.** *What authorizes a release at launch, when does it auto-fire, and how does the operator act?*
- Verify: [ ] launch: an **operator** authorizes each release (operator-clicks → platform signs the refund-send · or operator-sends-from-a-wallet-app → marks settled) · [ ] reuses `OPERATOR_USER_IDS` + the clarifier's operator-gated pattern · [ ] an admin surface lists **settle-eligible resolved Jumps** with pay/refund/mark actions · [ ] **graduation: auto-release on verdict** when trust/volume warrants (the trigger flips operator→auto; P1's gate is unchanged) · [ ] notifies the Jumper ("you were paid") + the Launcher ("refunded").
- *Launch:* operator surface + manual authz. *Leaner alt:* operator works from raw resolved-Jump data. *Graduates:* the auto-release trigger. **OPEN:** the auto-release graduation threshold (trust/volume — calibration).

**P5 — The points-settlement path.** *How is a slot settled in the `points` backend?*
- Verify: [ ] a verified slot → an internal **points** transfer escrow→the Jumper's points balance (`PAYOUT`+`COMMISSION` in points) · [ ] a rejected/expired slot → an internal points refund to the Launcher's points · [ ] reuses **P1's gate** (exactly-once) + P2 (ledger) + P6 (status) — **no P3 refund-send, no finality wait** · [ ] instant.
- *Launch:* internal points transfer. *Leaner alt:* the same. *Graduates:* n/a (the trivial / mock-money build-test path).

**P6 — The Task settle-status + per-slot lifecycle.** *How does the `Task` model track per-slot settlement and roll up to settled?*
- Verify: [ ] the held escrow is accounted **per-slot** (which slots paid / refunded / open) · [ ] a `Task` settle-status: funded → **settling** (partial) → **settled** (all slots resolved) · [ ] couples to the funding `funding_status` (from the task-funding concept) without duplicating money truth (the ledger is the source of truth) · [ ] a migration.
- *Launch:* the per-slot accounting + the settle-status. *Leaner alt:* derive settle-status from the ledger + Jump states (no new field). *Graduates:* a richer settlement state machine.

---

## Step 5 — Interface Map

| Source → Target | What flows | Direction |
|---|---|---|
| verification component → P1 | a resolved `Jump` (verified/rejected/expired + slot amount) | one-way (in, the seam) |
| P1 release engine → P2 ledger | write `PAYOUT`+`COMMISSION` (verified) or a refund debit (rejected) | one-way (write) |
| P1 release engine → P6 | flip the slot's settle-state (released/refunded) | one-way (write) |
| P1 release engine → P3 refund-send | a refund instruction (amount, sender, rail) [refund branch only] | one-way (call) |
| P2 ledger (PAYOUT credit) → withdrawal (wallet-linkage) | the Jumper's internal **balance** credit (→ two-phase-hold → withdrawal) | one-way (out, the seam) |
| P3 refund-send → rail (send) | a send-instruction to the captured funding sender (+override) | one-way (out) |
| P4 authz/UX → P1 | triggers a release (operator action at launch; auto on verdict at graduation) | one-way (call) |
| P5 points → P1 + P2 + P6 | reuse the gate + write points `PAYOUT`/`COMMISSION`/refund + flip status (no P3) | one-way (write) |
| P6 settle-status ↔ funding_status (task-funding) | the Task lifecycle continues funded → settling → settled | one-way (read funded) |

**Hidden-coupling (assumptions) check:** (a) **the exactly-once gate spans P1 + P2** — the state-guard is enforced by P2's atomic `Payment.status` terminal transition AND P1's Jump-keyed idempotency + lock; both named, one transaction. (b) **the verdict is trusted** — P1 assumes the `Jump`'s verified/rejected state is final (a re-verdict after settle is the `E-DOUBLE-VERDICT` edge → operator/dispute, not auto-reversible). (c) **the payout STOPS at the balance credit** — P1/P2 must NOT trigger an on-chain send for payouts (that's withdrawal); only the refund branch calls P3. (d) **held=budget** — P2's `PAYOUT`+`COMMISSION` must sum to the slot budget the funding concept held (the commission-at-payout agreement). (e) **per-slot, not per-task** — P6 accounts each slot; P1 settles each Jump independently.

---

## Step 6 — Dependency Order

- **Tier 0 (data layer):** **P6** (Task settle-status + per-slot accounting) + **P2** (ledger ops — the `PAYOUT`/`COMMISSION`/refund representation + commission-at-payout). The substrate everything writes to.
- **Tier 0.5 (external validation, parallel):** validate the **refund-send's outbound seam** (P3 — the rail's send side; the same quarantine shape as the @wallet/TON-Connect ones). Off the critical path for a points launch (P5 has no send) and for the payout branch (no send).
- **Tier 1 (the core):** **P1** (release engine + exactly-once gate) ← the verdict seam (a resolved Jump) + P2 (ledger write) + P6 (status flip).
- **Tier 2 (parallel):** **P4** (authz + operator UX) ← triggers P1 · **P3** (refund-send) ← called by P1's refund branch + the rail · **P5** (points-settlement) ← reuses P1's gate + P2 + P6, skips P3.

No circular dependencies. Critical path: **P6 → P2 → P1 → (released)** — model → ledger → release-and-gate. P3/P4/P5 hang off. The verdict component (in), the withdrawal/two-phase-hold (out, payouts), and the rail-send (out, refunds) are interfaces out.

---

## Step 7 — Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** Each piece works via its interfaces; the shared ledger (P2) is an explicit substrate (reused by payout/refund/points, not duplicated); the exactly-once gate spanning P1+P2 is named as one atomic transaction.
- **Completeness — PASS.** Covers the release decision + the exactly-once gate + the ledger ops + the refund-send + the authorization/UX + the points path + the task lifecycle. The **verdict production**, the **payout's on-chain send (withdrawal)**, and the **rail's send internals** are correctly interfaces out, per the `_branch` NOT-list — not gaps.
- **Reassembly — PASS.** A resolved Jump arrives (verified) → P1 gates + decides payout → P2 writes `PAYOUT`+`COMMISSION` into the Jumper's balance + P6 flips the slot → (the balance flows to wallet-linkage's withdrawal, OUT). A rejected/expired Jump → P1 gates + decides refund → P2 debits + P3 refund-sends to the sender + P6 flips. P4 triggers each release (operator→auto); P5 is the points variant. The concept reconstructs.

**Determination-mechanism check:** the two runtime determinations — "which branch? (payout vs refund)" and "is this slot already settled? (exactly-once)" — both have an explicit mechanism in **P1** (the verdict→branch decision + the state-guard/idempotency/lock). Not missing.

**Full (4 more):**
- **Tractability — PASS (notes):** P5/P6 are small; P2/P3/P4 are single-focus; **P1 (the release engine + exactly-once gate — the integrity core) is the heaviest** — a coherent piece; likely recursively decomposes at build time (the gate's atomicity + concurrency).
- **Interface clarity — PASS.** All cross-piece flows + the three seams (verdict-in, withdrawal-out, rail-send-out) + the five hidden-coupling spots are explicit.
- **Balance — PASS (lean):** P1 carries more than the rest — honest, since the exactly-once money-safety gate is genuinely where the concept's difficulty concentrates (the user's stated focus).
- **Confidence — PASS.** Top-down SV6 sub-systems ↔ bottom-up atoms agree; the one MED is P3's refund-send external unknown (the rail's outbound side; operator-executed fallback at launch).

**Verdict: PROCEED to Innovation.** Settlement decomposes into 6 pieces around one idea — *release a held escrow slot to the right destination exactly once, erring toward not-released.* Innovation should focus on (a) the heaviest piece P1 (the exactly-once gate's structural enforcement + err-not-released) and (b) emergent simplifications (e.g. does the payout-as-ledger-credit collapse settlement's risk surface to just the refund-send — the only irreversible step; does the per-slot release + the existing `Jump`/`Payment` models let settlement be a thin orchestration; could points-settlement + the gate ship the whole release lifecycle with zero on-chain send).
