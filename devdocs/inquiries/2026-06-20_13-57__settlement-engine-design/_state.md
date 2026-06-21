# State: Settlement Engine Design

## Flow-type
articulated-surfacing-routed

## Pipeline
A → Su → S → D → I → C → R (always)

## Progress
- [x] Articulate-Simple
- [x] Surfacing
- [x] Sensemaking
- [x] Decomposition
- [x] Innovation
- [x] Critique
- [x] Routelister

## Iteration
1

## Status
COMPLETE

## Next Discipline
—

## Relationships
- CONTINUES FROM / RELATED: devdocs/inquiries/2026-06-20_01-32__project-progress-gaps-priorities/ (build item #1) + devdocs/inquiries/2026-06-20_02-05__proof-verdict-design/ (the verdict that triggers settlement, stubbed here)
- BUILDS ON: the settlement-backend step-1 spine (ledger + SETTLEMENT_BACKEND flag, committed)

## History
- 2026-06-20_14-16: CONCLUDE. finding.md compiled; 6 upstream outputs archived; routelister.md + _route.md kept in root. Status COMPLETE. One-sentence answer: the settlement engine is a structurally-enforced per-jump conservation release where the DATABASE enforces exactly-once (a per-jump unique key inserted in the SAME transaction as the payout → a duplicate rolls back), under a row-lock, with conservation as a locked derived query and every terminal path settling (no money stranded); the 3 meaning gaps were the schema (add a unique key + a REFUND type, one migration), the refund-trigger enumeration, and — the one USER decision to settle FIRST — the commission model (off-the-top + rate, recommended); proven by a double-entry test oracle; the outbox + reconciliation sweep are cheap crypto/scale seams (keep backend.send() abstracted, don't build them now).
- 2026-06-20_14-12: Critique complete. Verdict PROCEED. Clean SURVIVE: the conservation core (atomic per-jump key+payout + row-lock; conservation as a locked derived query; enumerated triggers; double-entry test oracle). SHARPEST correction: exactly-once = the unique-key inserted IN THE SAME TRANSACTION as the payout (a duplicate → the key insert fails → the payout ROLLS BACK), not just "a unique key exists" — the atomicity-of-key-and-payout is the real mechanism. Conservation: the check + write must be in the SAME lock. RIGHT-SIZE: the OUTBOX (PENDING-intent + sender) + the automated SWEEP are crypto/scale GRADUATIONS — at launch settle writes COMPLETED directly (points send = no-op), keep backend.send() abstracted (the seam), a crash is operator-recoverable via idempotent re-click (the unique-key is the must, the sweep automates it later). Double-entry test oracle = must-build-now. The COMMISSION model is a build-time PREREQUISITE (settle with the user before coding the release). 5 dims STRONG. Next: Routelister.
- 2026-06-20_14-10: Innovation complete. 7 mechanisms, 7 ACTIONABLE → a self-healing, crypto-ready engine: (C1) a per-jump `Settlement{jump_id UNIQUE, outcome, status}` record = the exactly-once anchor (jump_id = the idempotency key); (C2) conservation = a DERIVED query (reuse balance(), no stored field); (C4) the OUTBOX pattern — settle writes PENDING intent atomically + a separate SENDER does backend.send→COMPLETED+tx_ref (decouples txn-ledger from non-txn send; status+tx_ref ALREADY the primitives → half-built); (C3) a reconciliation SWEEP settles terminal-but-unsettled jumps + retries PENDING → completeness + crash-recovery for free (safe because idempotent); (C5) DOUBLE-ENTRY identities as the TEST ORACLE (held=Σreleases per task + global conservation, asserted after random approve/reject/double-click/retry/crash). Honest launch scope: unique-constraint + double-entry-test = must-build-now; sweep + outbox = cheap seams worth laying now (sweep can be a cron/manual; points-sender = no-op). Next: Critique.
- 2026-06-20_14-07: Decomposition complete. 5 clusters (A schema=DB-guarantee / B release-op=core / C commission=USER / D triggers=completeness / E funding-hold=precondition), pieces P1–P5. A│B (unique-key + REFUND-type) = the clean DB-guarantee foundation. Dependency: P1 schema ∥ P5 funding ∥ P3 commission-decision (preconditions) → P2 settle() (the core) → P4 trigger-wiring (stub operator button at launch). Settled (record_payment+backend+txn-discipline) vs NEW (P1 schema + P2 release + P4 triggers) vs USER (P3 commission). Hidden coupling: P5↔P2 hold-accounting — P2's conservation (Σ≤hold) ASSUMES funding recorded the hold correctly → build/test both against the same held=Σreleases identity. Self-eval 7/7, confidence HIGH. Next: Innovation.
- 2026-06-20_14-05: Sensemaking complete. SV1→SV6 large delta. SV6 model: the engine = a structurally-enforced, per-JUMP, conservation-checked release that settles every terminal path exactly once — THE DATABASE enforces exactly-once, not the code. Should-be = 3 invariants: (1) exactly-once = a per-JUMP unique settlement key [DB constraint, retry] + a row-lock [concurrency] — BOTH (A1: row-lock alone misses retry-after-commit); the key is PER-JUMP so a jump settles ONCE — pay OR refund, never both (A2); (2) conservation Σreleases≤hold, computed per-task under lock; (3) completeness — every terminal state settles (VERIFIED→pay; REJECTED/FORFEITED/submission-expiry/unfilled-slots→refund; CANCELLED→refund-remaining; DISPUTED→hold) = no money stranded; + atomicity (one DB txn) + finality (one-way, DISPUTED=claw-back hook). Shouldn't-be = the violations (pay-twice/pay-and-refund/over-release/non-atomic/money-stuck/python-only-idempotency). Gaps resolved: ADD a per-jump unique key + a REFUND(+1) type (one migration); the ONE user decision = the COMMISSION model (recommend off-the-top, configurable rate; invariant held=net+commission holds regardless). Deferred: submitted-never-verified timeout; crypto send-vs-ledger ordering. Structural 7/7. Next: Decomposition.
- 2026-06-20_14-03: Surfacing complete (dual). Read the spine: record_payment (append-only, doesn't commit), the SIGN map (DEPOSIT+1/PAYOUT+1/WITHDRAWAL−1/ESCROW_HOLD−1/COMMISSION−1), the backend (points send=no-op → ledger row IS the settlement), jump states (VERIFIED|REJECTED|FORFEITED), task states (incl. CANCELLED, DISPUTED). 5 frontier flags — the 3 SCHEMA GAPS: F1 (Payment has NO unique constraint → exactly-once not DB-enforceable → MUST add an idempotency key/unique-index + migration; row-lock=concurrency, unique=retry-after-commit, BOTH needed), F2 (NO REFUND +1 type in the vocabulary → add it), F3 (COMMISSION=−1 but recipient/flow ambiguous = the genuine USER decision: off-top vs on-top, platform-account vs netted); + F4 (refund triggers broader than approve/reject: forfeit/submission-expiry/verdict-expiry/unfilled-slots/cancel/dispute — every path must settle, no money stuck; DISPUTED=claw-back hook), F5 (conservation Σreleases≤hold computed per-task under lock, no stored field). PROCEED. Next: Sensemaking.
- 2026-06-20_13-59: Created. Question: deep-dive the settlement-engine design (should-be + shouldn't-be + every meaning gap before building). Articulation: HIGH-PROCEED (Itemize count = 1; flagged: none; carried note = load-bearing axis is the money-conservation invariants [exactly-once · no-over-release · every-path-settles]; meaning-gaps are a first-class deliverable; the COMMISSION model is likely the one genuine USER decision).
