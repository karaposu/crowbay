# Surfacing — Dispute model (R6), the meaning layer

## User Input

territory: this inquiry's `_branch.md` + the Crowdjump codebase (the money-loop the dispute concept sits on). MEANING layer — what a DISPUTE IS (essence/object, lifecycle, the release-state structure, the cell meanings, the invariant-placement). The dispute MECHANICS are settled (structural-surface finding); surface them only as substrate. Center on: the dispute ESSENCE · the RELEASE-STATE two-regime spine (deflect-hold vs reverse-payout) · the cell-grid semantics · the lifecycle · the invariant-placement (exactly-once + solvency).

**Mode:** artifact + possibility (dual) · **Entry point:** signal-first. **Workspace:** populated (the money-loop code was read firsthand this session: settlement.py, ledger.py, verdict.py incl. the just-built `auto_release`/`release_jump`, funding.py, admin.py `_solvency`, task.py, jump.py, payment.py).

---

## Traversal Trace

| # | Region | Item identifier(s) — NOT content | Relevance | Conf | Note |
|---|---|---|---|---|---|
| 1 | R-RELEASE | `Task.auto_release` + `verdict.rule_jump` branches (verified+auto→pay now / verified+hold→VERIFIED money HELD / reject→refund) + `release_jump` | core | HIGH | the HELD-vs-PAID state is the dispute's pivot |
| 2 | R-RELEASE | `JumpStatus` = PENDING/ACTIVE/SUBMITTED/VERIFIED/REJECTED/FORFEITED — **no disputed status** | core | HIGH | the jump has no "disputed" terminal state |
| 3 | R-ENGINE | `settlement.settle_jump` — draws a share from the TASK's escrow hold; exactly-once `Settlement(jump_id UNIQUE)`; conservation Σ(PAYOUT+REFUND) ≤ hold | core | HIGH | the dispute must NOT reuse this hold-draw (paid disputes have no hold) |
| 4 | R-ENGINE | `settlement.close_out` (refunds the undrawn remainder hold − released) + `REFUND` | core | HIGH | the DEFLECT-regime tool: a held jump refunds via this, no DISPUTE_* needed |
| 5 | R-LEDGER | `ledger.balance` = signed sum over `_SIGN`; only spend-guard = `funding.fund_task` (`bal < hold`); **no `withdraw` built**; balances can go negative with nothing handling a debt | core | HIGH | grounds the jumper-debt gap — clawback-from-empty has no meaning yet |
| 6 | R-LEDGER | `PaymentType` = DEPOSIT/WITHDRAWAL/ESCROW_HOLD/PAYOUT/COMMISSION/REFUND — **no DISPUTE_***; WITHDRAWAL exists as a type but no withdrawal flow | sub | HIGH | the reversal-regime's types are unbuilt (structural-settled) |
| 7 | R-SOLVENCY | `admin._solvency` — reserve = assets−liabilities = accumulated commission; solvent = reserve≥0 | core | HIGH | a `system`-absorbed loss draws the reserve down → the solvency-floor question |
| 8 | R-ASYMMETRY | `TaskStatus.DISPUTED` EXISTS, but no `Dispute` entity, no DISPUTE_* type, no disputed *jump* status — vestigial | core | HIGH | a TASK-level disputed status while disputes are JUMP-level → grain mismatch |
| 9 | R-INVARIANT | anti-god-mode: every money action = a new ledger event, never an edit (dashboard meaning) | core | HIGH | a dispute is a COMPENSATING event, not a re-write |
| 10 | R-ESSENCE | a dispute = **a claim that a jump's settled/about-to-settle outcome was WRONG + a requested money correction** | core | HIGH | the object's essence — center |
| 11 | R-ESSENCE | jump-vs-task ATTACHMENT: a jump is the unit that settles, but `TaskStatus.DISPUTED` is task-level — is a dispute against a JUMP or a TASK? | core | HIGH | grain decision; lean jump-attached (the settling unit) |
| 12 | R-HEADLINE | the RELEASE-STATE two-regime spine — **DEFLECT** (money HELD → steer the undrawn hold: release-to-jumper / refund-to-launcher; reuses release_jump/close_out; no clawback/system/DISPUTE_*) vs **REVERSE** (money PAID → a true compensating counter-event: the balanced DISPUTE pair + system-User) | core | HIGH | THE spine; "operator-directed transfer" hides these two |
| 13 | R-HEADLINE | emergent: in the DEFLECT regime a "dispute" ≈ **re-ruling the verdict before release** — barely a distinct concept; the dispute-as-its-own-thing only fully emerges in REVERSE | core | HIGH | sharpest insight — auto_release keeps disputes in the cheap regime |
| 14 | R-HEADLINE | `auto_release` as the LEVER: holding money (auto_release=false) means most disputes never leave the DEFLECT regime | core | HIGH | the just-built feature is the dispute model's biggest risk-reducer |
| 15 | R-CELLS | the grid loss-bearer ∈ {system,jumper,launcher} × beneficiary ∈ {jumper,launcher}: degeneracy (jumper→jumper, launcher→launcher nonsensical) | core | MED | only ~4 of 6 cells meaningful |
| 16 | R-CELLS | cell SEMANTICS: beneficiary = who is made whole; loss-bearer = who funds the make-whole; the meaningful set = {system→jumper, system→launcher, jumper→launcher, launcher→jumper} | core | HIGH | reframes the grid as (who-funds, who-receives) |
| 17 | R-CELLS | the AMOUNT gap — full share vs partial (half-done work) | sub | MED | unspecified; partial adds meaning + complexity |
| 18 | R-CELLS | the JUMPER-DEBT gap — loss-bearer=jumper after payout with an empty balance → negative balance the ledger can't model; cap-at-balance (system absorbs rest) vs allow-debt (a receivable) | core | HIGH | a policy decision AND a structural gap (no debt concept) |
| 19 | R-LIFECYCLE | who OPENS — launcher / jumper / operator-only? | core | MED | a genuine policy decision |
| 20 | R-LIFECYCLE | the WINDOW — only while HELD? after payout? time-bounded? (the window interacts with the regime) | core | MED | window-vs-regime coupling |
| 21 | R-LIFECYCLE | STATES — open → resolved/rejected; the dispute's states vs the jump's terminal status (a VERIFIED+PAID jump being disputed) | core | MED | the dispute is a side-object on a terminal jump |
| 22 | R-EXACTLY-ONCE | a jump settles once (`Settlement(jump_id)`); a dispute is a SEPARATE event (`dispute_id`) → a jump = 1 settlement + N dispute counter-events | core | HIGH | how "settled once" and "reversible" coexist — state as the meaning |
| 23 | R-SOLVENCY | the insolvency-floor question — can `system` absorb past reserve=0 (platform goes negative)? cap vs allow | sub | MED | couples the dispute to the solvency view |
| 24 | R-ESSENCE | who is WRONGED determines the beneficiary; who was at FAULT suggests (but needn't equal) the loss-bearer — surface fault-vs-funding as distinct | sub | MED | the operator chooses loss-bearer by policy, not mechanically from fault |

---

## State Summary

- **Territory echo:** the Crowdjump money-loop (release states, settlement engine, ledger, solvency, the vestigial DISPUTED status, the anti-god-mode invariant) + the dispute MEANING space.
- **Purpose echo:** surface what a dispute IS + the release-state two-regime structure + the cell semantics + the lifecycle + the invariant-placement, for the dispute meaning-model.

**Coverage map (per region):**
| Region | Coverage | Aggregate relevance |
|---|---|---|
| R-RELEASE (auto_release / HELD-vs-PAID) | confirmed | core |
| R-ENGINE (settle_jump / close_out / REFUND) | confirmed | core |
| R-LEDGER (no-debt reality) | confirmed | core |
| R-SOLVENCY (reserve) | confirmed | core/sub |
| R-ASYMMETRY (vestigial DISPUTED) | confirmed | core |
| R-INVARIANT (anti-god-mode) | confirmed | core |
| R-ESSENCE (dispute object) | confirmed | core |
| R-HEADLINE (the two-regime spine) | confirmed | core |
| R-CELLS (the grid semantics) | confirmed | core |
| R-LIFECYCLE (open/window/states) | confirmed | core |
| R-EXACTLY-ONCE (1 settlement + N events) | confirmed | core |

**Confirmed-absent:** no `Dispute` entity; no DISPUTE_* PaymentType; no disputed *jump* status; no withdrawal flow; no negative-balance/debt concept; no insolvency floor. (All structural-settled-but-unbuilt, or genuine concept-gaps.)

**Concept-names list (provenance → trace#):**
- *dispute-essence* (#10) — a jump-attached claim that the outcome was wrong + a requested money correction.
- *the two regimes: DEFLECT vs REVERSE* (#12, #13) — held-money steer vs paid-money compensating reversal.
- *dispute ≈ re-verdict (in DEFLECT)* (#13) — the cheap regime is barely a distinct concept.
- *auto_release as the lever* (#14) — holding keeps disputes cheap.
- *cell semantics: who-funds × who-receives* (#16) — the grid's real meaning.
- *jumper-debt* (#18) — clawback-from-empty; cap-vs-debt.
- *jump-vs-task attachment grain* (#11, #8) — the vestigial DISPUTED is task-level.
- *1 settlement + N dispute events* (#22) — exactly-once + reversible coexist.
- *fault-vs-funding* (#24) — loss-bearer is a policy choice, not mechanical.

**Frontier flags (for sensemaking):**
- **F-1 (CENTER):** the RELEASE-STATE two-regime spine (#12–14) — is the dispute concept ONE thing or genuinely TWO (DEFLECT a held hold vs REVERSE a paid payout)? And is the DEFLECT regime just "re-rule the verdict before release" (so the distinct dispute concept lives only in REVERSE)? Resolve this — it reframes everything else.
- **F-2:** the dispute ESSENCE + attachment grain (#10, #11, #8) — a jump-attached claim of wrong outcome; reconcile with the vestigial task-level `DISPUTED`.
- **F-3:** the cell-grid semantics (#15–18) — the valid pair-set (who-funds × who-receives), the amount (full/partial), and the jumper-debt resolution (cap-at-balance vs allow-debt).
- **F-4:** the lifecycle (#19–21) — who opens, the window (regime-coupled), the states, the dispute-as-side-object on a terminal jump.
- **F-5:** the invariant-placement (#22, #23, #9) — 1 settlement + N dispute counter-events (exactly-once ⟂ reversible); the solvency floor (system-absorbs past reserve=0?).

**Workspace-populated status:** `{populated: true, extent: "all regions read against the real money-loop code firsthand; the release-state regime split + the no-debt reality + the vestigial DISPUTED confirmed"}`.

**Recency distribution (descriptive):** R-RELEASE / R-SOLVENCY = newest (the auto_release + solvency built this session); R-ENGINE / R-LEDGER = settlement-engine commit (earlier); R-ESSENCE / R-HEADLINE / R-CELLS / R-LIFECYCLE = `source: none` (possibility — the meaning space). Recency not used to weight relevance.

---

## Telemetry

- Mode: artifact + possibility (dual) · entry: signal-first.
- Cycles: 11 regions · items enumerated: 24 · core: 18 · sub: 6 · side: 0 · umbrella: 0.
- Sub-phase (boundary-discovery): not fired (explicit-bounded).
- Convergence: territory swept at identity resolution; a second sweep surfaced only #24 (fault-vs-funding, added). 
- `items_with_mtime`: ~13 (code) · `items_without_mtime`: ~11 (possibility/meaning candidates).
- Workspace-overload: not triggered.
- Failure modes checked: Missed-relevance (mitigated — surfaced the DEFLECT≈re-verdict insight + the jump-vs-task grain mismatch a plain reading misses); Over-coverage (avoided — the spine/cells/lifecycle tagged core, amount/floor sub); Territory-mis-binding (held to MEANING — did not re-open the dispute MECHANICS); Interpretive-overstep (avoided — the two-regime split is named as a frontier to resolve, not yet adjudicated).
- **Self-assessment: PROCEED** — the dispute-meaning territory is enumerated + code-grounded; the center (the release-state two-regime spine + the essence + the cells + the lifecycle + the invariant-placement) is surfaced and handed to sensemaking as F-1…F-5.
