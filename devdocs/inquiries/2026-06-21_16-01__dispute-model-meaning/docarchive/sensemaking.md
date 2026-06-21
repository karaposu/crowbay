# Sensemaking — Dispute model (R6), the meaning layer

## User Input

Consume `surfacing.md` (11 regions + F-1…F-5). MEANING layer (the dispute CONCEPT; mechanics settled, build deferred). Build the stable dispute meaning model SV1→SV6, grounded in the real code + settled findings, preserving policy decisions as flags. Resolve F-1 (the release-state two-regime spine) · F-2 (essence + jump-vs-task attachment) · F-3 (cell-grid semantics + amount + jumper-debt) · F-4 (lifecycle) · F-5 (invariant-placement). [Full SHOULD-BE / SHOULDN'T-BE / PRESERVE guidance in the invocation.]

---

## SV1 — Baseline Understanding

A dispute is "the operator gives money back" — resolved as: the operator picks a loss-bearer and a beneficiary, and the system makes a balanced transfer between them, never editing the ledger. The task is to pin down who-can-be-which and the lifecycle.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints (grounded in code):**
- C1 — The money is in exactly one of two STATES per jump: **HELD** (the share is still in the task's undrawn escrow — `auto_release=false`, or pre-verdict) or **PAID** (the share was drawn out by `settle_jump`). The settlement engine + the just-built `release_jump` make this the operative distinction.
- C2 — A held share can be steered with EXISTING machinery: pay the jumper (`release_jump`) or refund the launcher (`close_out`/`REFUND`). No clawback, no system account, no `DISPUTE_*` types.
- C3 — A paid share is GONE from the hold; reversing it needs a *new* compensating event (the balanced `DISPUTE_DEBIT/CREDIT` pair + the system-User) — the structural finding's mechanics.
- C4 — The ledger has NO debt/negative-balance concept (only spend-guard = funding's `bal < hold`; no withdrawal built; balances are raw signed sums). So "claw back from an empty balance" has no representation.
- C5 — A jump settles EXACTLY ONCE (`Settlement(jump_id)` UNIQUE), and the ledger is append-only / never edited (anti-god-mode).
- C6 — `TaskStatus.DISPUTED` exists but there is no `Dispute` entity and no disputed *jump* status — the dispute's home is undecided in code.
- C7 — Solvency is derived (`reserve` = accumulated commission); a `system`-absorbed loss draws it down, and the solvency view already surfaces `solvent = reserve ≥ 0`.

**Key Insights:**
- K1 — A dispute has ONE trigger (a jump's outcome was wrong; fix the money) but the resolution MECHANISM is determined by the money-state (held vs paid). The release state, not the operator's intent, picks the mechanism.
- K2 — In the HELD regime, "resolving a dispute" is **indistinguishable from re-ruling the verdict before the money leaves** — it reuses the verdict/release/refund path. The dispute-as-a-distinct-object barely exists here.
- K3 — `auto_release=false` (hold) is therefore the dispute model's biggest *risk reducer*: it keeps disputes in the cheap HELD regime, where no clawback, no system account, and no new ledger types are needed.
- K4 — The grid's real meaning is **(beneficiary = who is made whole) × (loss-bearer = who funds the make-whole)** — a who-funds/who-receives pair, not a free 3×2.

**Structural Points:**
- S1 — Essence: a dispute = a JUMP-attached claim that the outcome was wrong + a requested money correction.
- S2 — Two regimes: DEFLECT (held) and REVERSE (paid), selected by the money-state.
- S3 — A dispute is a side-object on a (usually terminal) jump: open → resolved | rejected.
- S4 — fault (who erred) ⟂ funding (who bears the loss) — the operator picks the loss-bearer by policy, not mechanically from fault.

**Foundational Principles:**
- P1 — Anti-god-mode: a dispute is a compensating EVENT, never an edit of the original settlement.
- P2 — Exactly-once is preserved by SEPARATION: 1 settlement (keyed `jump_id`) + N dispute counter-events (keyed `dispute_id`).
- P3 — Least-new-concept at launch: don't invent a debt concept or a hard insolvency floor unless forced.

**Meaning-Nodes:** the CLAIM-OF-WRONG-OUTCOME · the TWO-REGIME spine (DEFLECT/REVERSE) · the who-funds×who-receives grid · the dispute-as-side-object · 1-settlement+N-events.

### SV2 — Anchor-Informed Understanding

The dispute is not primarily "a transfer the operator directs." It is **a claim that a jump's outcome was wrong**, whose *resolution* takes one of two shapes depending on whether the money already moved. When the money is still held, resolving is a re-verdict (cheap, reuses existing machinery); when it's paid, resolving is a true reversal (the compensating pair). The "operator-directed transfer" the original resolution described is really just the REVERSE regime's interface — it silently assumed the hard case.

*Meta-inspection (H4/H5): "DEFLECT/REVERSE", "claim-of-wrong-outcome", "who-funds×who-receives" — real distinctions or gloss? Tested below. H5: the model is built from the whole money-loop + the 6 grounded gaps, not a few examples — low specific-vs-pattern risk.*

---

## Phase 2 — Perspective Checking

- **Technical:** the money-state is a derived fact (does a `Settlement` row exist for the jump, and was it PAYOUT?). So the system can ROUTE a raised dispute to DEFLECT or REVERSE automatically — the operator need not classify it. DEFLECT reuses `release_jump`/`close_out`; REVERSE emits the `DISPUTE_*` pair.
- **Operator/Human:** the operator wants ONE mental model — "this jump's outcome is wrong, fix it" — and to choose who ends up whole and who pays. They should NOT have to know "is this a re-verdict or a dispute?"; the system picks the cheap path.
- **Strategic/Long-term:** keeping disputes jump-attached + regime-routed means the model scales cleanly to real money (where REVERSE becomes common) without re-conceptualizing — only the REVERSE mechanics (already structurally settled) get exercised.
- **Risk/Failure:** the dangerous cell is `loss-bearer=jumper` after payout-and-spend → a negative balance the ledger can't hold. And `system`-absorbs without limit → insolvency. Both are real; both resolve to "cap / surface, don't invent new machinery at launch."
- **Resource/Feasibility:** DEFLECT is ~free (built). REVERSE is the structurally-designed-but-unbuilt 4-tuple. So the cheap regime is already reachable; the model mostly defers the expensive one.
- **Definitional/Internal-consistency:** does "1 settlement + N dispute events" contradict "settled exactly once"? No — exactly-once is about the SETTLEMENT (the jump pays/refunds once); a dispute is a DIFFERENT event keyed `dispute_id`. The original settlement is never edited (anti-god-mode) — the dispute appends a counter-event. Consistent.
- **Frame-exit completeness (gating fires — inherited multi-value terms):** the inquiry inherits "settlement" (held vs drawn), "loss-bearer"/"beneficiary" (3×2 grid), "operator" (the dispute authority). Existence-enumeration of "the money a dispute moves": (STATE) held-undrawn vs paid-drawn; (PARTY) jumper / launcher / system; (AGENT) operator-resolves, but who OPENS is a separate axis (launcher/jumper/operator). Role-assessment: the held-vs-paid STATE is load-bearing — it FORCES the two-regime split (re-locate the dispute's hard/easy distinction from "operator intent" to "money-state"). Verdict-rigor: the clean verdict "a dispute is one transfer operation" FAILS — held and paid are mechanically different operations; the boundary that holds is the money-state, not a single transfer.

### SV3 — Multi-Perspective Understanding

The model sharpens: a dispute is **a jump-attached claim-of-wrong-outcome**; the system ROUTES it by the money-state to DEFLECT (re-verdict on a held share — reuses existing machinery, no dispute object strictly needed) or REVERSE (a compensating counter-event on a paid share — the structurally-settled `DISPUTE_*` pair + system-User). The operator chooses *who is made whole* (beneficiary) and *who funds it* (loss-bearer) from a constrained valid set; the empty-jumper and insolvency edges resolve to cap/surface. Major reframe from SV1: the dispute's hardness lives in the MONEY-STATE, not the operator's choice; "operator-directed transfer" was the REVERSE regime mistaken for the whole.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 (F-1, CENTER) — Is a dispute ONE concept or TWO (DEFLECT vs REVERSE)?
**Strongest counter-interpretation:** they're TWO different things, and "DEFLECT" isn't a dispute at all — steering a still-held share is just re-ruling the verdict before release. A "dispute" only exists once money has actually moved (REVERSE). So the model should say: a dispute IS the reversal; the held case is the ordinary verdict/release flow, not a dispute.
**Why the counter is half-right (and the structural correction it forces):** mechanically, the counter is correct — DEFLECT reuses `release_jump`/`close_out` and creates no new concept; calling it a "dispute" risks a category error. **But it fails as the WHOLE answer on structural grounds:** the TRIGGER is identical in both regimes — "this jump's outcome is wrong; correct the money" — and it arrives the same way regardless of release state. If the model splits at the essence, the operator must pre-classify ("is the money still held?") before acting, which is exactly the knowledge the system already has and should apply for them. So the essence is ONE; the mechanism is TWO; the system routes by money-state.
**Confidence:** HIGH (the trigger-identity + the auto-routability are structural, not stylistic).
**Resolution:** a dispute is **ONE essence** (a jump-attached claim-of-wrong-outcome + requested correction) with **TWO regimes** selected by the money-state — DEFLECT (held) and REVERSE (paid). The counter is honored as a *refinement*: in DEFLECT the dispute **collapses to a re-verdict** (the cleanest implementation re-rules the held jump; a full dispute *object* is only strictly required for REVERSE). The dashboard "operator-directed transfer" is the REVERSE regime's surface.
**What is now fixed?** the dispute's hardness = the money-state, not the operator's intent; DEFLECT = re-verdict, REVERSE = compensating counter-event; the trigger is one concept.
**What is no longer allowed?** treating "dispute" as a single undifferentiated transfer; making the operator pre-classify the regime; calling DEFLECT a distinct money path.
**What now depends on this choice?** the lifecycle (a held jump is always trivially disputable; a paid jump needs the window — F-4); the cells (the system-User + DISPUTE_* only appear in REVERSE — F-3); `auto_release` becomes the lever that keeps disputes in DEFLECT.
**What changed in the model?** the center moved from "a transfer" to "a claim-of-wrong-outcome routed by money-state"; the original resolution is recognized as the REVERSE-only view.

### Ambiguity 2 (F-2) — Is a dispute attached to the JUMP or the TASK?
**Strongest counter-interpretation:** `TaskStatus.DISPUTED` already exists, so disputes are task-level.
**Why the counter fails (structural grounds):** the JUMP is the unit that settles (`Settlement(jump_id)`), the unit a verdict rules, and the unit whose outcome can be "wrong." A task has N jumps that settle independently; a dispute is about one jumper's one outcome. Attaching the dispute to the task would lose which jump's money to move.
**Confidence:** HIGH.
**Resolution:** a dispute is **JUMP-attached**. `TaskStatus.DISPUTED` is either vestigial or means "this task has ≥1 disputed jump" — a *derived rollup* for the dashboard, not the dispute's home. Also fixed: **fault ⟂ funding** — the operator picks the loss-bearer by policy (not mechanically from who erred).
**What is fixed?** the dispute's home = the jump; DISPUTED-task = a derived rollup.
**No longer allowed?** modeling the dispute as a task-level object.

### Ambiguity 3 (F-3a) — Is the loss-bearer×beneficiary grid a free 3×2?
**Strongest counter:** keep all 6 cells for generality.
**Why it fails:** `jumper→jumper` and `launcher→launcher` mean "pay yourself" — a no-op / nonsensical. The grid's meaning is (beneficiary = who is made whole) × (loss-bearer = who funds it); self→self has no make-whole.
**Confidence:** HIGH.
**Resolution:** a **constrained valid set** — {system→jumper, system→launcher, jumper→launcher, launcher→jumper}. The two axes are *who-funds* × *who-receives*; loss-bearer = beneficiary is excluded.
**What is fixed?** ~4 meaningful cells; the grid's semantics named.

### Ambiguity 4 (F-3b) — What does "loss-bearer = jumper" mean when the jumper's balance is empty?
**Strongest counter:** allow it — let the balance go negative (a debt the jumper repays later).
**Why it's costly (structural grounds):** the ledger has NO negative-balance/debt concept (C4); allowing it invents a new ledger primitive (a receivable, repayment, the meaning of a negative balance for funding/withdrawal) — a large new concept for a launch with no disputes yet.
**Confidence:** MED (cap is right *at launch*; allow-debt is a real future option).
**Resolution (preserve as a flag, lean cap):** **CAP-AT-BALANCE** at launch — claw back what the jumper has; the **system absorbs the remainder**. This keeps the no-negative-balance invariant and means: for already-spent money, the only fully-fundable loss-bearer is the **system**. ALLOW-DEBT is preserved as a graduation (needs a debt concept).
**What is fixed?** clawback is bounded by the jumper's balance; system is the backstop loss-bearer.
**No longer allowed?** silently driving a jumper negative.

### Ambiguity 5 (F-4) — The lifecycle: who opens, when, what states?
**Strongest counter:** let any party (launcher/jumper) open a dispute any time.
**Why it's premature (structural grounds):** at solo/points scale the operator IS the trust authority and there are no disputes yet; a party-initiated intake (claims, evidence, SLAs) is a whole sub-system. The operator can open + resolve in one step now.
**Confidence:** MED (operator-only is right at launch; party-initiated is a clear graduation).
**Resolution:** a dispute is a **side-object on a (usually terminal) jump**, states **open → resolved** (with the chosen transfer) **| rejected** (no money moves). Preserve as flags: **who-opens** (lean operator-only at launch; party-initiated = graduation); the **window** (held money is always disputable; paid money needs a bounded window — couples to the regime, and to the unbuilt withdrawal); an **already-settled jump CAN be disputed** (that is the REVERSE regime's whole point).
**What is fixed?** dispute = open/resolved/rejected side-object on the jump; settled jumps are disputable.

### Ambiguity 6 (F-5) — Exactly-once vs reversible; and the solvency floor.
**Strongest counter:** a reversal re-settles the jump (so exactly-once is violated, or must be relaxed).
**Why it fails:** the dispute is a SEPARATE event keyed `dispute_id`, not a re-settlement keyed `jump_id`. The original settlement stays (never edited — anti-god-mode); the dispute appends a compensating counter-event. So a jump = **1 settlement + N dispute events** — exactly-once and reversibility coexist by *separation of keys*.
**Confidence:** HIGH.
**Resolution:** stated as the meaning (1 settlement + N dispute counter-events). **Solvency floor** preserved as a flag, lean **surface-don't-floor**: a `system`-absorbed loss may draw the reserve toward/below 0; the solvency view already shows `solvent`. A hard floor would block a legitimate make-whole — better to let the operator absorb and SEE the insolvency than to refuse the correction.
**What is fixed?** the exactly-once placement; solvency is surfaced, not a hard gate (preserved flag).

### SV4 — Clarified Understanding

A dispute is a **jump-attached claim that the outcome was wrong + a requested money correction**, routed by the money-state into DEFLECT (held → re-verdict, reuses existing machinery) or REVERSE (paid → a compensating `dispute_id`-keyed counter-event). The operator chooses *who is made whole* × *who funds it* from a constrained valid set; the empty-jumper case caps at balance (system backstops), the insolvency case is surfaced not floored. A dispute is a side-object on the jump (open/resolved/rejected), operator-opened at launch. Six ambiguities resolved (3 HIGH, 3 MED); five policy leaves preserved (who-opens, window, full-vs-partial amount, cap-vs-debt, insolvency-floor).

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:**
- Essence = a jump-attached claim-of-wrong-outcome + requested correction (NOT primarily "a transfer").
- The money-state (held vs paid) selects the regime; the system routes (the operator doesn't pre-classify).
- DEFLECT = a re-verdict on a held share (reuses `release_jump`/`close_out`); REVERSE = a compensating `dispute_id`-keyed counter-event (the structurally-settled `DISPUTE_*` pair + system-User).
- The grid = who-funds × who-receives; constrained valid set (no self→self).
- Empty-jumper clawback caps at balance; the system is the backstop loss-bearer.
- 1 settlement + N dispute events (exactly-once ⟂ reversible, by key separation); the original settlement is never edited.
- The dispute is JUMP-attached; DISPUTED-task = a derived rollup.

**Eliminated:** "dispute = one undifferentiated transfer"; a free 3×2 grid; silently driving a jumper negative; task-level dispute home; re-settlement / editing the original; a hard insolvency floor that blocks make-wholes.

**Viable (open leaves):** who-opens (operator-only vs party-initiated); the window (bounded, regime-coupled); full vs partial amount; cap-at-balance vs allow-debt; insolvency surface vs floor.

### SV5 — Constrained Understanding

The dispute meaning is now a **two-regime model on one essence**: ESSENCE (jump-attached claim) → ROUTE by money-state → {DEFLECT: re-verdict on the held share | REVERSE: compensating counter-event on the paid share} → operator picks beneficiary × loss-bearer (constrained set; cap-at-balance for empties; system backstops) → append (never edit), 1 settlement + N dispute events, solvency surfaced. The auto_release lever keeps most disputes in DEFLECT. The five policy leaves are isolated and gate nothing structural.

---

## Phase 5 — Conceptual Stabilization

Model fit: every perspective (technical routing, operator mental-model, risk, frame-exit) reinforced the money-state-routed two-regime structure; no perspective forced a patch. The one genuine tension (is DEFLECT even a dispute?) resolved cleanly into a *refinement* (DEFLECT = re-verdict; the dispute object is the REVERSE regime), not a model break. No Accommodation trigger.

### SV6 — Stabilized Model

**A dispute is a jump-attached claim that a jump's outcome was wrong, plus a requested money correction — resolved in one of two regimes selected by whether the money has already moved.**

1. **Essence.** A dispute is JUMP-attached (the jump is what settles, what a verdict rules, what can be "wrong"). It is a *claim + a requested correction*, not primarily "a transfer." `TaskStatus.DISPUTED` is a derived rollup ("this task has a disputed jump"), not the dispute's home. Fault (who erred) is distinct from funding (who bears the loss) — the operator chooses the loss-bearer by policy.

2. **The two-regime spine (the center).** The money-state routes the resolution:
   - **DEFLECT** — money still HELD (`auto_release=false`, or pre-verdict): steer the undrawn hold the other way — pay the jumper (`release_jump`) or refund the launcher (`close_out`/`REFUND`). No clawback, no system account, no `DISPUTE_*` types. *In this regime a dispute collapses to a re-verdict* — the cleanest implementation simply re-rules the held jump.
   - **REVERSE** — money already PAID: a true compensating counter-event (the structurally-settled balanced `DISPUTE_DEBIT/CREDIT` pair + the system-User), because the hold is gone.
   `auto_release` is the lever: holding money keeps disputes in the cheap DEFLECT regime. The dashboard "operator-directed transfer" is the REVERSE regime's surface.

3. **The cells.** The grid is **(beneficiary = who is made whole) × (loss-bearer = who funds it)** — a constrained valid set {system→jumper, system→launcher, jumper→launcher, launcher→jumper}, not a free 3×2. The empty-jumper case **caps at balance** (claw what's there; the **system backstops** the rest) — so for already-spent money the only fully-fundable loss-bearer is the system.

4. **The lifecycle.** A dispute is a **side-object on the jump**: open → resolved (the chosen transfer) | rejected (no money moves). An already-settled jump CAN be disputed (that is REVERSE's whole point).

5. **Invariant-placement.** A jump settles **exactly once** (`Settlement(jump_id)`); a dispute is a **separate** event (`dispute_id`). So a jump = **1 settlement + N dispute counter-events** — exactly-once and reversibility coexist by key-separation; the original settlement is never edited (anti-god-mode). A `system`-absorbed loss draws down the solvency reserve, which the solvency view already surfaces.

**Difference from SV1:** SV1 saw "the operator directs a balanced transfer (loss-bearer × beneficiary)." SV6 sees a *claim-of-wrong-outcome* whose hardness lives in the **money-state** (held vs paid), routed into a cheap re-verdict or a true reversal — with the original "operator-directed transfer" recognized as only the REVERSE regime's surface, the grid re-read as who-funds×who-receives, and the empty-jumper/insolvency edges resolved to cap/surface.

**Preserved OPEN decisions (policy leaves, not blockers):** (1) who-opens (operator-only at launch vs party-initiated); (2) the dispute window (bounded; regime-coupled; interacts with the unbuilt withdrawal); (3) full-share vs partial amount; (4) cap-at-balance vs allow-debt for the empty jumper; (5) insolvency surface-vs-hard-floor.

**Saturation:** perspective-saturated (technical/operator/strategic/risk/frame-exit converged on the money-state-routed spine; no new anchor TYPES in the last two). Ambiguity-resolution ratio: 6/6 centered ambiguities resolved (3 HIGH, 3 MED), 5 policy leaves explicitly OPEN. SV1→SV6 delta: large (transfer → claim-routed-by-money-state). Anchor diversity: constraints (code) + insights + structural points + principles + meaning-nodes from ≥5 perspectives.
