# Branch: Dispute model (R6) — the meaning layer

## Source Input

```text
R6 — the DISPUTE MODEL (G2), MEANING layer. We just built G1 (Task.auto_release /
configurable release). The dispute was "resolved" as: operator-directed transfer —
loss-bearer ∈ {system, jumper, launcher} × beneficiary ∈ {jumper, launcher}; a
balanced compensating transfer, never an edit. But the MEANING is under-specified.
Resolve the dispute model's meaning — dive deep into the meaning gaps.
```

(Full context + the six starting-substrate gaps + the layer boundary are in `articulate_simple.md`'s User Input.)

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-21_16-01__dispute-model-meaning/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` (the dispute model's meaning)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Grounded Code State (checked firsthand)

- **No-debt reality:** the ONLY spend-guard is `services.funding.fund_task` (`bal < hold` rejects). There is **no `withdraw` function** built, and no general negative-balance guard — a balance is a raw signed sum over `_SIGN`, so a draw can push it negative with nothing to handle the resulting "debt." (A jumper can still spend their balance by funding their own task, so clawback-from-empty is real even without withdrawal.)
- **Status asymmetry:** `TaskStatus.DISPUTED = "disputed"` EXISTS in the enum, but there is **no `Dispute` entity, no `DISPUTE_*` PaymentType, and no disputed *jump* status** — a vestigial value with nothing driving it.
- **The release states (just built):** `Task.auto_release` — a VERIFIED verdict either pays now (auto, default) or HOLDS in escrow until `verdict.release_jump`. So a jump's money is either HELD (settle-able / refundable trivially) or PAID (drawn from the task hold). `settle_jump` keys exactly-once per jump (`Settlement(jump_id)`); `close_out` refunds the undrawn hold remainder.
- **Solvency (just built):** `admin._solvency` / `_money_positions` derive a `reserve` (= accumulated commission); a `system`-absorbed loss would draw it down.

## Question

**Literal statement (I1):** "R6 — resolve the dispute model's MEANING (what a dispute is, when it arises, what the loss-bearer×beneficiary cells mean); dive deep into the meaning gaps. Meaning layer; structural side settled; build deferred."

**What KIND of ask this carries (MQ1, preserved as ambiguities):**
- `define-the-dispute-concept` — what a dispute IS as an object/essence, not just how the operator closes one ·
- `resolve-the-release-state-structure` — the held-vs-released two-operation meaning (the HEADLINE): is "dispute resolution" one thing or two? ·
- `define-the-lifecycle` — who opens it, the window, against what (jump? held vs paid?), its states ·
- `adjudicate-the-cell-meanings` — the loss-bearer×beneficiary grid: valid pair-set, amount (full vs partial), the jumper-debt question ·
- `locate-on-invariants` — anti-god-mode + exactly-once (1 settlement + N dispute counter-events) + solvency ·
- `preserve-genuine-decisions` — flag the real policy choices, don't invent answers.

**What action-endpoint is sought (MQ3, WHAT-axis, preserved as ambiguities):**
- `produce-a-meaning-model` (a finding fixing the concept) · `resolve-the-release-state-ambiguity` (one operation or two?) · `partition-the-cell-grid` (valid pairs + meanings + amount) · `specify-the-dispute-as-an-object` (lifecycle + states; reconcile the vestigial DISPUTED).

**MQA joint axis (load-bearing):** the **breadth of the meaning resolution** — the full dispute concept (object + lifecycle + cells + invariants) vs the **release-state-dependency as its load-bearing CENTER**. Reconciled: the full model, with the held-vs-released two-operation structure as its spine. Openness preserved.

## Goal

**Deliverable shape (Deconstruct):** a dispute MEANING model — a finding. **Kinds:** dispute essence/object · lifecycle · the release-state two-operation structure · the cell-grid semantics (valid set + amount + debt) · the invariant-placement (exactly-once + solvency). **Bounds: the dispute CONCEPT; excludes the structural mechanics, the build, the settled dashboard/roles meanings, the engine internals.**

**Motivations a good answer might serve (WHY-axis, preserved as ambiguities):**
- `correctness-foundation` — fix the concept BEFORE the build, so the eventual build isn't wrong.
- `avoid-the-hard-case-by-design` — the release-state insight is a design lever (holding money makes most disputes trivial); the meaning should make that exploitable.
- `honesty/coherence` — "operator-directed transfer" hides a two-operation reality; make the model honest.
- `invariant-safety` — the dispute must sit correctly on anti-god-mode + exactly-once + solvency.
- `decision-surfacing` — separate the settled meaning from the genuine policy choices the user must make.

**Context the answer needs (MQ2, preserved as ambiguities):**
- **verdict (priors to inherit + re-test):** the structural-surface finding (the dispute mechanics — settled, not re-opened); the dashboard-meaning + roles findings; the just-built `auto_release` (HELD vs PAID); the ledger's no-debt reality; the `TaskStatus.DISPUTED`-but-no-entity asymmetry.
- **kinds:** dispute essence/object · lifecycle · the release-state split · the cell-grid semantics · the invariant-placement.
- **stance:** MEANING layer (not the schema/engine — settled; not the build — deferred); solo-founder points-scale (no disputes yet); settled-meaning vs preserved-policy-decision.

**Negative spec — what would FAIL the ask (MQ4 exclusions):**
- Re-opening the STRUCTURAL dispute mechanics (dispute_id key, the balanced pair, `_SIGN`, system-User, the hold-draw rule — settled).
- Re-opening the dashboard / roles MEANING (settled).
- BUILDING the dispute (deferred — no disputes at points-scale).
- Touching the money-loop / settlement engine internals (built).

## Considered Articulations

**Item I1 — the dispute model's meaning:**
1. Define the dispute as a concept (object + lifecycle + cell semantics) on the settled invariants, with the release-state two-operation structure as its center, preserving policy decisions as flags.
2. Resolve the HEADLINE specifically: "dispute resolution" is two operations (held-money = trivial release/refund; released-money = a true reversal), with `auto_release` as the lever — make this the spine.
3. Adjudicate the loss-bearer×beneficiary grid: the valid pair-set (drop self→self), the amount (full vs partial), and the jumper-debt meaning (clawback from an empty balance).
4. Specify the dispute lifecycle as a first-class object: who opens it, the window, against held vs paid money, its states — reconciling the vestigial `TaskStatus.DISPUTED`.
5. Map the whole dispute meaning (essence + lifecycle + release-state structure + cells + invariant-placement) as one model the deferred build follows (the superset).

## Scope Check

**Question covers goal.** The Question (what a dispute is + its lifecycle + the release-state structure + the cell meanings + the invariant-placement) maps onto the Goal's deliverable (a dispute MEANING model) within the bounds (the concept; excludes the mechanics/build/settled-meanings/engine). MQ4 exclusions honored.

**Specific-vs-pattern check:** the user points at "the dispute model's meaning" broadly (with six example gaps as substrate). Default applied: address the WHOLE dispute concept as one model, using the six gaps as the surfaced facets to resolve — not just one gap in isolation.

## Layer Commitment

**Trigger present** — the ask is to DEFINE a model ("resolve the dispute model's meaning"); MQ1 surfaces `define-the-dispute-concept`.

**Primary layer — MEANING.** What a dispute IS: its essence/object, lifecycle, the release-state-dependent structure, the cell-grid semantics, and its placement on the invariants. The disciplines adjudicate the concept, not the schema or the build.

**Other layers — explicitly OUT of scope for THIS run:**
- **Structural** — the dispute schema/engine mechanics (`Dispute` entity shape, `DISPUTE_*` types, `dispute_id` key, `_SIGN`, the system-User, the balanced pair). SETTLED by the structural-surface finding (`2026-06-21_11-49`); this run consumes them, doesn't re-open them.
- **Process / Build** — building the dispute surface. DEFERRED (no disputes at points-scale); this run fixes the concept so the build has a settled meaning.

**Sequential plan:** Meaning (this run — the dispute concept) → (already-done) Structural (the mechanics) → Process/Build (deferred until disputes/real-money). Unusually, the structural layer was settled *ahead of* this meaning layer (the structural-surface inquiry's R4 designed the mechanics); this run fills the concept underneath them, and may feed back a meaning that refines the structural assumptions.

## Synthesis Trigger

This inquiry consolidates / re-tests prior commitments:
- `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md` — commits to: the dispute as a compensating event reusing the engine's PATTERNS (exactly-once `dispute_id` key, row-lock, append-only) + a globally-balanced `DISPUTE_DEBIT/CREDIT` pair, NOT `settle_jump`'s per-task hold-draw; the system-User as the required DEBIT counterparty; the `_SIGN` totality invariant.
- `devdocs/inquiries/2026-06-20_23-09__admin-dashboard-meaning/finding.md` — commits to: anti-god-mode (every money action a new ledger event, never an edit); reverse = a compensating entry; G2 (dispute) preserved as a user-decision (loss-bearer + lifecycle).
- `devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md` — commits to: the operator owns dispute/reverse (a MONEY authority).
- BUILT code — the `auto_release` HELD-vs-PAID release states; the no-debt ledger reality; the solvency reserve; the vestigial `TaskStatus.DISPUTED`.

CONCLUDE will require an `## Inherited Commitments Re-test` section: each commitment re-tested with cited evidence (does the dispute MEANING this inquiry settles still fit the structural mechanics — esp. does the release-state two-operation insight align with "reuse patterns not the hold-draw"?) or flagged inherited-without-re-test. Sensemaking + Critique must do the re-testing.
