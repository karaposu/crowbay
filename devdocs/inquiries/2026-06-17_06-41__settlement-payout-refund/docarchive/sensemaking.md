# Sensemaking — Settlement (Payout + Fee, or Refund)

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/_branch.md` (with `surfacing.md`'s 45 elements + 6 pivots; the `_branch` declared a **Synthesis Trigger** — inherited commitments are re-tested below). Codebase grounded against `src/db/models/payment.py` + `src/db/models/jump.py`.

---

## SV1 — Baseline Understanding

Settlement pays the Jumper the budget minus commission when their work is verified, and refunds the Launcher when it's rejected or the task expires. At launch an operator clicks pay/refund and the platform signs the send; later it auto-releases on the verdict. The deep-dive = specify it, with money-safety (no double-release) front of mind.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C1** — settlement can only release what is **held**: it acts on an `escrow_hold` the funding concept already confirmed and earmarked (the funding gate guarantees the funds are there).
- **C2** — settlement is **triggered by a verdict**, not initiated freely: a `Jump` resolves to `verified` (→ payout) or `rejected`/expiry (→ refund). The verdict/verification component is upstream and out of scope.
- **C3** — each release must happen **exactly once** per Jump; the held balance is the integrity surface ("no double-release; idempotent on the held balance").
- **C4** — the `Payment` ledger **already defines the types this concept needs**: `PAYOUT`, `COMMISSION`, and `WITHDRAWAL` are distinct members, with **no balance column** (balance is derived) and `status` ∈ {pending, completed, failed} + a `tx_ref` (verified in `src/db/models/payment.py`).
- **C5** — the **payout/refund destinations are asymmetric**: the Jumper's payout accrues to an *internal (derived) balance* (held by the two-phase-hold, cashed out separately — the wallet-linkage concept); the Launcher's refund has *no internal balance* to land in → it is an outbound send to the funding sender.
- **C6** — **single-rail-per-task**: the payout/refund is denominated in the task's coin (the rail the escrow was funded on).
- **C7** — **custodial**: the platform's hot-wallet signs any on-chain send; signing-key security concentrates at the send.

**Key Insights**
- **KI1** — **Settlement is the ledger RELEASE of a held escrow slot — not the on-chain send.** It writes ledger rows (`PAYOUT` + `COMMISSION`, or a refund) that move value out of `escrow_hold`. The actual on-chain movement is the *rail's outbound side*: for a payout that is the Jumper's later **withdrawal** (wallet-linkage); for a refund it is a **refund-send** to the Launcher. The ledger having `PAYOUT` ≠ `WITHDRAWAL` as separate types is the structural proof of this split.
- **KI2** — **Settlement-as-a-ledger-credit is intrinsically safer than settlement-as-a-send.** The boundary resolution (ledger-only for payouts) is *also* the money-safety-optimal one: the irreversible on-chain step is deferred to withdrawal, which carries its own two-phase-hold guard. A ledger credit is correctable; an on-chain send is not. So "where settlement stops" and "money-safety" are the same decision.
- **KI3** — **The unit of settlement is the `Jump` (per-slot), not the task.** A task with N slots settles up to N times — each Jump resolves and settles independently. **Partial settlement is the normal state**, not an edge. (Grounded: the `Jump` model carries the per-slot `verified`/`rejected` verdict.)
- **KI4** — **No-double-release is enforced structurally, not by vigilance:** a state-guard (a Jump can be settled only from an unsettled state; `Payment.status` pending→completed is a terminal transition) + idempotency keyed on the Jump id + a DB transaction/row-lock for concurrency + the err-toward-not-released default.
- **KI5** — **Commission is taken at payout, per slot, as its own ledger row.** held = budget; at each verified Jump, settlement writes a `PAYOUT` (the Jumper's `you_earn`) + a `COMMISSION` (the platform's cut), together accounting for that slot's budget. This **resolves the task-funding finding's blocked open question** (commission-in-escrow → commission-at-payout).
- **KI6** — **The payout and refund branches are asymmetric** (KI1's consequence): payout = a ledger credit to the Jumper's balance (no send at settlement); refund = a ledger debit of escrow_hold **plus** an outbound refund-send to the captured funding sender (because the Launcher has no internal balance to hold).

**Structural Points**
- **SP1** — the release state machine: a held escrow slot → `released (paid)` / `refunded`; per-Jump; terminal and one-way.
- **SP2** — sub-systems: the **release engine** (verdict → release decision + the exactly-once guard), the **ledger ops** (`PAYOUT`+`COMMISSION` / refund rows), the **refund-send** (the outbound seam for the refund branch), the **operator authorization**, and the **points path**.
- **SP3** — points-settlement is degenerate: an internal points transfer escrow→balance; no send, no finality, instant.

**Foundational Principles**
- **FP1** — house style: reuse the `Payment` ledger; operator backstop; config knobs; mock-first (`points`).
- **FP2** — money-safety-first: never double-release; err toward NOT-released.
- **FP3** — defer the irreversible: the on-chain send is the latest, most-guarded step (the withdrawal's two-phase-hold); settlement itself stays reversible (a ledger move).

**Meaning-Nodes**
- **MN1** settlement = the ledger release · **MN2** the `Jump` = the per-slot settlement unit · **MN3** err-toward-not-released = the integrity gate · **MN4** the payout/refund send-asymmetry.

*Meta-Inspection after SV2 — H4 (concept names): "ledger release," "release engine," "err-toward-not-released," "per-slot settlement," "send-asymmetry" are grounded structural distinctions (PAYOUT≠WITHDRAWAL in code; the Jump model). H5 (motivating examples): the sketch's "operator clicks pay, platform signs the send" is ONE (launch) form that conflates settle + send; the deep-dive must separate the ledger release from the on-chain send.*

### SV2 — Anchor-Informed Understanding
Settlement is the **ledger release of a held escrow slot**, triggered per-`Jump` by a verdict: a verified Jump releases a `PAYOUT` (+ a `COMMISSION` row) into the Jumper's internal balance; a rejected/expired Jump refunds its unconsumed slot to the Launcher. The release is the ledger move; the on-chain send is the *separate* outbound step (the Jumper's withdrawal for payouts; a refund-send for refunds). Money-safety is enforced structurally (state-guard + idempotency on the Jump + concurrency lock + err-not-released), and is *helped* by the fact that the payout is a reversible ledger credit, not an irreversible send. Commission is taken at payout. Points-settlement is trivial.

---

## Phase 2 — Perspective Checking

- **Technical** — settlement reads a resolved `Jump` (verified/rejected), and in one DB transaction debits the slot's `escrow_hold` and writes `PAYOUT`+`COMMISSION` (verified) or a refund row (rejected/expiry), idempotent on the Jump id; `Payment.status` pending→completed (→failed) handles a send that doesn't land. *New anchor: the existing `Jump` + `Payment(status, tx_ref)` models already carry the state this needs — settlement is largely an orchestration over them.*
- **Human/User** — the Jumper sees their balance credited ("you were paid"); the Launcher sees "refunded." The marketplace's promise is kept here. *New anchor: the payout being a balance-credit means the Jumper sees money immediately even though the on-chain withdrawal waits for the two-phase-hold — the trust signal and the irreversible send are decoupled (good).* 
- **Strategic** — operator-in-the-loop at launch for every release (money-safety over throughput), graduating to auto-release on verdict when trust/volume warrants. *New anchor: phase-staged — launch: operator authorizes each release; graduate: auto-release on the verdict.*
- **Risk/Failure** — the worst case is a **false-release**: paying a rejected Jump, paying twice, or refunding a slot that was actually completed. **False-release is unrecoverable** (the credit/send is gone); **false-hold is recoverable** (an operator releases it later). *New anchor: err toward NOT-released — the release-side mirror of funding's err-toward-not-funded; AND settlement-as-ledger-credit means even a wrong payout is correctable until the Jumper withdraws (the two-phase-hold is the recovery window).*
- **Resource/Feasibility** — reuses the `Payment` ledger (PAYOUT/COMMISSION/WITHDRAWAL exist), the `Jump` model (verified/rejected), and `OPERATOR_USER_IDS`. The only genuinely new on-chain work is the refund-send (the payout-send is the withdrawal concept's). *New anchor: very buildable; the refund-send is the one outbound piece settlement owns.*
- **Ethical/Systemic** — settlement-as-ledger-credit keeps funds custodially longer (the Jumper's balance sits until withdrawal), but the two-phase-hold already committed to that. The only immediate outflow settlement triggers is the refund-send. *New anchor: settlement adds little new custodial liability beyond what's already accepted.*
- **Definitional/Internal-Consistency** — `PAYOUT` and `WITHDRAWAL` are **distinct `PaymentType` members**, and there is **no balance column** (balance is derived from completed PAYOUT credits minus WITHDRAWALs). This is direct codebase evidence that **settlement (PAYOUT) ≠ withdrawal (WITHDRAWAL)** and that the derived-ledger model holds. *(Inherited-commitment re-test PASSED + grounded.)*
- **Definitional/Frame-exit Completeness** — gating fires (inherited multi-value terms; "send" and "release" and "hold" each used at ≥2 values). **Existence enumeration of "send":** (a) the **refund-send** — settlement's refund branch, on-chain to the Launcher's funding sender; (b) the **withdrawal-send** — the Jumper cashing out their balance (wallet-linkage, downstream); (c) the **funding-deposit** — inbound (task-funding, not a send). **Role assessment:** settlement *triggers* the refund-send (in-scope — the Launcher has no balance) and *credits the balance* that the withdrawal-send (out-of-scope — wallet-linkage) later moves. **Verdict:** the payout-send is correctly RE-LOCATED to withdrawal (not excluded); the refund-send stays IN settlement. The send-asymmetry is the precise frame boundary. *(Frame-exit catch: "send" is overloaded; settlement owns only the refund-send.)*
- **Phase/Calibration-State** (required — the operator→auto release is phase-dependent) — launch: operator authorizes each release (conservative; money-safety); graduate: auto-release on verdict once trust/volume warrants. *New anchor: phase-staged, launch-operator-gated.*

*Meta-Inspection after SV3 — H1 (candidate set): the release-authorization forms are **staged** (operator-clicks-platform-signs / operator-sends-from-wallet-and-marks → auto-release), not co-equal siblings. H2 (frame): in = the release engine + ledger ops + refund-send + the exactly-once guard + commission-at-payout + the operator authz + points; out = the verdict mechanism (upstream), the withdrawal/cash-out (downstream — the payout-send), funding (inbound). H3: "settlement" is accurately named (the release of held funds), but it is NOT "the payout-send" — that's withdrawal. H7: phase-staged handled.*

### SV3 — Multi-Perspective Understanding
Settlement resolves into a **release engine** (per-`Jump`, verdict-triggered, exactly-once) + **ledger ops** (`PAYOUT`+`COMMISSION` to the Jumper's balance, or a refund) + a **refund-send** (the one outbound step settlement owns) + **operator authorization** (launch) / **auto-release** (graduation) + the trivial **points** path. The load-bearing resolution: **settlement is the ledger release, not the on-chain send** — `PAYOUT`≠`WITHDRAWAL` in the schema proves the split; the payout lands in the Jumper's internal balance (the send is the separate withdrawal), while the refund, lacking a balance to land in, is a ledger debit plus a refund-send. Money-safety is structural (state-guard + Jump-keyed idempotency + concurrency lock + err-toward-not-released) and is reinforced by the payout being a reversible credit. Commission is taken at payout.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 (the load-bearing axis) — does settlement STOP at the ledger transfer, or INCLUDE the on-chain send?
**Strongest counter-interpretation:** the user said "the platform signs the send" — settlement *is* the act of sending the coins to the Jumper; treating it as a mere ledger credit hides the real, risky operation (the on-chain transfer).
**Why the counter fails (structural):** (1) the schema has `PAYOUT` and `WITHDRAWAL` as **distinct** `PaymentType` members — if settlement were the send, there'd be no reason for two types; the two exist precisely because the payout (credit to balance) and the cash-out (send) are different operations. (2) The **two-phase-hold** (inherited, settled) holds the Jumper's *paid* balance for N days before it's withdrawable — an **irreversible on-chain send at settlement could not implement a hold**; the held thing must be an internal balance, which means settlement credits a balance, not a wallet. (3) Money-safety: making settlement a reversible ledger credit defers the irreversible step to withdrawal (which has its own guard) — the safer design. The user's "platform signs the send" is the **launch conflation**: an operator doing settle-then-send by hand experiences them as one action; the structure separates them.
**Confidence:** HIGH (schema + the two-phase-hold + money-safety all converge). **Resolution:** **settlement = the ledger release of a held escrow slot; the on-chain send is the rail's outbound side — the Jumper's separate withdrawal for payouts, a refund-send for refunds.** **No longer allowed:** modeling the payout as an on-chain send at settlement (it would break the two-phase-hold and the derived-balance model).

### Ambiguity 2 — the unit of settlement: per-task or per-slot?
**Strongest counter-interpretation:** a task is funded as one escrow; settle it once when the task completes.
**Why the counter fails (structural):** the `Jump` model carries a **per-Jump** `verified`/`rejected` verdict, and a task has `num_jumpers` independent slots resolved at different times. A single per-task settlement can't express "3 of 20 slots verified, 2 rejected, 15 still open." Releasing must track the held escrow **per slot**.
**Confidence:** HIGH (grounded in the `Jump` model). **Resolution:** **settlement is per-`Jump` (per-slot); a task settles piecemeal as each Jump resolves; partial settlement is the normal mid-life state.** **What's fixed:** the held escrow is accounted per-slot; each Jump's release is independent and idempotent.

### Ambiguity 3 — how is "no double-release / idempotent on the held balance" enforced?
**Strongest counter-interpretation:** check "has this been paid?" before paying.
**Why the counter fails (structural):** a read-then-write check races under concurrency (two operators, or operator + auto-release) — both read "not paid," both pay. A check is not a guard.
**Confidence:** HIGH. **Resolution:** enforce exactly-once **structurally**: (a) a **state-guard** — a Jump is settled only from an unsettled state, and the slot's `escrow_hold` → released is a terminal, one-way transition (`Payment.status` pending→completed); (b) **idempotency keyed on the Jump id** — a duplicate release request is a no-op; (c) a **DB transaction / row-lock** on the escrow_hold for concurrency; (d) **err-toward-not-released** — any doubt holds, never double-releases. **What now depends on this:** the release engine (SP2) and the operator/auto authorization paths both go through this guard.

### Ambiguity 4 — the commission model: where and how is the platform's cut taken?
**Strongest counter-interpretation:** hold budget + commission separately, or take commission at funding.
**Why the counter fails (structural):** the task-funding finding already resolved **held = budget** and deferred commission to "at payout" — and that finding's open question was explicitly **blocked on this concept**. Taking commission at funding would double-handle it and contradict the settled held=budget. The ledger has `COMMISSION` as a distinct type, made to be written at payout.
**Confidence:** HIGH for the **mechanism** (commission-at-payout, per-slot, a distinct `COMMISSION` row alongside the `PAYOUT`, together accounting for the slot's budget). **Resolution:** commission-at-payout, resolving task-funding's blocked question. **Flagged sub-ambiguity (OPEN, out of scope per the NOT-list):** the commission *rate/policy* and **who bears it** (is the Jumper's `you_earn` net-of-commission, or is commission the `total_budget − you_earn×num_jumpers` slack?) — the exact policy is set elsewhere; what's fixed here is only that commission is a distinct ledger row taken at payout.

### Ambiguity 5 (load-bearing concept test) — is "settlement" the same as "withdrawal" / "the payout-send"?
**No.** Settlement (the verdict-triggered ledger release of a held escrow slot) and withdrawal (the Jumper-initiated on-chain cash-out of their accrued balance, after the two-phase-hold) are **distinct operations at different lifecycle points with different triggers** (a verdict vs the Jumper) and different agents. The `PaymentType` split (`PAYOUT` vs `WITHDRAWAL`) is the codebase proof. This inquiry is settlement (the release + the refund-send); the payout-send is wallet-linkage's. **Confidence:** HIGH.

### Ambiguity 6 (re-test inherited refund-to-sender) — does refund-to-sender carry into settlement's refund branch?
**Strongest counter-interpretation:** refund to a Launcher balance, like the Jumper's payout.
**Why the counter fails (structural):** Launchers don't accrue earnings — there's no Launcher balance in the model; a refund must reach the Launcher's external wallet. The wallet-linkage finding already established refund-to-the-captured-funding-sender (+ exchange-override). So the refund branch = a ledger debit of escrow_hold + a `WITHDRAWAL`-type refund-send to the funding sender.
**Confidence:** HIGH. **Resolution:** **refund branch = debit escrow_hold + refund-send to the captured funding sender (refund-to-sender + exchange-override, inherited).** *(Inherited commitment holds, carries cleanly.)*

### SV4 — Clarified Understanding
Settlement = a **release engine** (per-`Jump`, verdict-triggered, exactly-once via state-guard + Jump-keyed idempotency + concurrency lock + err-not-released) + **ledger ops** + the **refund-send**. **Settlement is the ledger release, not the on-chain send** (PAYOUT≠WITHDRAWAL; the two-phase-hold needs an internal balance to hold): a verified Jump → `PAYOUT`+`COMMISSION` into the Jumper's derived balance (the send is the separate withdrawal); a rejected/expired Jump → a refund debit + a refund-send to the funding sender. Per-slot; partial settlement is normal. Commission taken at payout. Operator-authorized at launch → auto-release graduation. Points-settlement is a trivial internal transfer.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** release engine + ledger ops + refund-send · **settlement = ledger release, NOT the on-chain send** (payout credits the Jumper's internal balance; the send is withdrawal) · per-`Jump` (per-slot) unit; partial settlement normal · exactly-once via state-guard + Jump-keyed idempotency + concurrency lock + err-toward-not-released · commission-at-payout as a distinct `COMMISSION` row (held=budget) · refund = debit + refund-send to the funding sender (refund-to-sender + exchange-override) · operator-authorized release at launch → auto-release graduation · points-settlement = a trivial internal transfer · reuses `Payment`(PAYOUT/COMMISSION/WITHDRAWAL) + `Jump`(verified/rejected) + `OPERATOR_USER_IDS`.

**Eliminated:** settlement-as-the-on-chain-payout-send (breaks the two-phase-hold + derived-balance) · per-task (not per-slot) settlement · read-then-write "has it been paid?" checks (race) · commission-at-funding or held-separately · refund-to-a-Launcher-balance.

**Open:** the **commission rate/policy + who-bears-it** (`you_earn` net vs the budget slack — set elsewhere) · the **auto-release graduation trigger** (what trust/volume threshold; a calibration knob) · the **refund-send execution** (does settlement reuse the same outbound send seam the withdrawal will use, or its own — coupled to the rail's send side, validated like the @wallet/TON-Connect quarantines).

### SV5 — Constrained Understanding
The solution space is **release-engine (verdict-triggered, per-Jump, exactly-once) + ledger-ops (PAYOUT+COMMISSION / refund) + refund-send**, with **settlement = the ledger release (not the send)**, commission-at-payout, operator→auto staging, points trivial. Open: the commission rate/who-bears-it, the auto-release trigger, the refund-send's outbound seam.

---

## Phase 5 — Conceptual Stabilization

**Accommodation check:** converged — the boundary axis resolved cleanly the moment the codebase showed `PAYOUT`≠`WITHDRAWAL` and no balance column; the per-slot unit fell out of the `Jump` model; the inherited commitments (settlement-is-a-ledger-transfer, internal-balance, err-toward-not-X, commission-at-payout, refund-to-sender) all re-tested cleanly with the send-asymmetry as the one frame revision. No thrash.

### SV6 — Stabilized Model

**Settlement is the verdict-triggered, per-slot ledger RELEASE of a held escrow — not the on-chain send.** When a `Jump` (one Jumper's claim on one task slot) resolves `verified`, settlement debits that slot's `escrow_hold` and writes a `PAYOUT` row (the Jumper's `you_earn`) plus a `COMMISSION` row (the platform's cut) — crediting the Jumper's **internal, derived balance**, which the two-phase-hold then holds and the separate **withdrawal** concept later sends on-chain. When a Jump resolves `rejected` (or the slot expires unfilled), settlement debits the slot's escrow and **refund-sends** it to the captured funding sender (refund-to-sender + exchange-override) — because the Launcher, unlike the Jumper, has no internal balance to credit. This **payout/refund send-asymmetry** is the precise shape of the concept's boundary: settlement owns the *ledger release* of both branches and the *outbound send* of the refund branch only; the payout's on-chain send is re-located to withdrawal.

The codebase confirms the split: `PaymentType` carries `PAYOUT` and `WITHDRAWAL` as **distinct** members with **no balance column** (balance is derived), so a `PAYOUT` is a ledger credit and a `WITHDRAWAL` is the cash-out — different operations. This is not just a schema nicety; it is **money-safety-optimal**, because it defers the one irreversible step (the on-chain send) to the most-guarded, latest point (withdrawal's two-phase-hold), keeping settlement itself a reversible ledger move.

Because settlement is **per-`Jump`**, a task settles **piecemeal** — partial settlement (some slots paid, some refunded, some open) is the normal mid-life state, not an edge. The **money-safety core** is enforced structurally: a Jump settles only from an unsettled state (a terminal, one-way `escrow_hold`→released transition via `Payment.status` pending→completed), idempotent on the Jump id, under a DB row-lock for concurrency, and **erring toward NOT-released** (a false-release is unrecoverable; a false-hold is a recoverable operator action). **Commission is taken at payout** as its own `COMMISSION` row (held = budget), resolving the task-funding finding's blocked commission-in-escrow question. At **launch** an operator authorizes each release (the platform signs the refund-send); this **graduates to auto-release on the verdict** when trust/volume warrants. **Points-settlement** is the degenerate path — a trivial internal points transfer, no send, no finality.

**How SV6 differs from SV1:** SV1 read settlement as "pay the Jumper / refund the Launcher; the operator signs the send." SV6 reframes it as **the per-slot ledger RELEASE of held escrow, distinct from the on-chain send** (PAYOUT≠WITHDRAWAL; the two-phase-hold needs an internal balance); reveals the **payout/refund send-asymmetry** (payout → balance credit, the send is withdrawal; refund → a send, no balance); names the **per-Jump unit** (partial settlement is normal); makes the **no-double-release** a structural state-guard rather than a check; resolves **commission-at-payout**; and shows that the boundary resolution is the **money-safety-optimal** one (defer the irreversible send).

**Inherited Commitments re-test (for CONCLUDE):**
- **"settlement = a ledger transfer escrow→balance"** (task-funding finding): RE-TESTED — **confirmed but frame revised** — confirmed for the **payout** branch (escrow→the Jumper's internal balance, a `PAYOUT` row); frame-revised for the **refund** branch (no Launcher balance → a ledger debit + a refund-send to the sender). Settlement is uniformly "the ledger release"; the destination differs (a balance for payout, a send for refund).
- **internal-balance / withdrawal-is-separate** (wallet-linkage finding): RE-TESTED — **confirmed + strengthened** — the codebase has `PAYOUT` (credit) and `WITHDRAWAL` (send) as distinct types with no balance column; settlement writes `PAYOUT`, the withdrawal concept writes `WITHDRAWAL`, the two-phase-hold sits between them. Settlement ≠ withdrawal, grounded in code.
- **err-toward-not-X integrity discipline** (task-funding finding): RE-TESTED — **confirmed** — transfers to the release side as **err-toward-not-released** (false-release unrecoverable; false-hold recoverable), enforced by the state-guard + Jump-keyed idempotency + concurrency lock.
- **commission-at-payout** (task-funding finding's blocked open question): RE-TESTED — **confirmed/resolved** — held = budget; at each verified Jump, settlement writes `PAYOUT` + `COMMISSION` accounting for the slot budget; `COMMISSION` is a distinct existing `PaymentType`. (The rate/who-bears-it stays OPEN, set elsewhere.)
- **refund-to-funding-sender (+ exchange-override)** (wallet-linkage finding): RE-TESTED — **confirmed** — the refund branch refund-sends to the captured funding sender, with the operator-override for exchange-originated senders.

**Open (flagged):** the commission rate/policy + who-bears-it (`you_earn`-net vs the budget slack); the auto-release graduation trigger (trust/volume threshold — calibration); the refund-send's outbound seam (reuse the withdrawal/rail send side; validate like the @wallet/TON-Connect quarantines).

---

## Telemetry

- **SV delta (SV1→SV6):** large — "pay the Jumper / refund the Launcher, operator signs the send" → "the per-slot ledger RELEASE of held escrow, distinct from the on-chain send, with a payout/refund send-asymmetry and a structural no-double-release guard."
- **Perspective saturation:** Definitional/Internal-Consistency (PAYOUT≠WITHDRAWAL; derived balance), Risk (false-release-is-unrecoverable + ledger-credit-is-safer), and Technical (the Jump + Payment models already carry the state) produced the load-bearing anchors; Frame-exit caught the overloaded "send." Approaching saturation.
- **Ambiguity resolution ratio:** 6 collapsed (5 HIGH, 1 HIGH-mechanism/OPEN-policy); 3 OPEN (commission rate/who-bears, auto-release trigger, refund-send seam). Plus 5 inherited commitments re-tested (1 confirmed-frame-revised, 4 confirmed/strengthened).
- **Anchor diversity:** all five types across nine perspectives.
- **Failure modes watched:** Status-quo (n/a) · Premature-stabilization (the boundary axis tested against the counter — "platform signs the send" — and beaten on schema + two-phase-hold grounds, not by precedent) · Anchor-dominance (the ledger-release framing is load-bearing, but the per-slot unit, the send-asymmetry, the structural idempotency, and commission-at-payout are independent pillars) · Perspective-blindness (Frame-exit caught the overloaded "send"; Definitional grounded the split in code) · Clean-resolution (Ambiguity 4 kept the rate/who-bears OPEN rather than forcing it) · Self-reference (n/a).
- **Verdict: PROCEED** to Decomposition (the release engine, the ledger ops, the refund-send, the exactly-once guard, the operator/auto authorization, the points path — as buildable pieces).
