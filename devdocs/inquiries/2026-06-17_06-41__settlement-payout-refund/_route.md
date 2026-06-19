# Concept-Map Index — Settlement (Payout + Fee, or Refund)

> Persistent identity-set for this inquiry's onward route-field (routelister-owned; the `_route.md` state file).
> Records ONLY the within-concept concept-map — identities + their own depth/individuation/timestamps.
> No process/control-flow state. Load → integrate → persist across runs.
> Goal: a deep design spec of settlement (the release side — release a held escrow_hold as payout-minus-commission
> on verified, or refund on rejected/expiry, safely + exactly once), within the public-real-money /
> off|points|real_crypto / custodial / single-rail / TON-first / two-phase-hold frame.

## Identity-Set

| Identity | engagement-type | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|
| R1 · the release engine + exactly-once gate (integrity core) | DEVELOP | not drilled | the heaviest piece; terminal state-transition IS the guard; err-toward-not-released; the concrete mechanism is pinned in R7 | 2026-06-17_07-04 | 2026-06-17_07-04 |
| R2 · the settlement ledger ops | DEEPEN | not drilled | VALIDATED vs code (`PaymentType.PAYOUT`/`COMMISSION`/`WITHDRAWAL` exist; derived balance); commission-at-payout resolves task-funding's blocked Q; rate/who-bears OPEN | 2026-06-17_07-04 | 2026-06-17_07-04 |
| R3 · the refund-send (the one outbound act) | DEVELOP | not drilled | the SOLE irreversible/key-touching act settlement owns; refund-to-sender+override; resumable; rests on R10 | 2026-06-17_07-04 | 2026-06-17_07-04 |
| R4 · the release authorization + operator UX | DEVELOP | not drilled | reuses `OPERATOR_USER_IDS`; operator→auto is a trigger-flip on the same gate; auto-release gates on verdict-reliability (R8), not volume | 2026-06-17_07-04 | 2026-06-17_07-04 |
| R5 · the points-settlement path | DEVELOP | not drilled | mock-money build/test backend; release lifecycle identical to crypto → `real_crypto` adds ONLY the refund-send (R3); mirrors `CLARIFIER_BACKEND` mock-first | 2026-06-17_07-04 | 2026-06-17_07-04 |
| R6 · the Task settle-status + per-slot lifecycle | DEVELOP | not drilled | per-slot (the `Jump` model); partial-settle is normal; settle-status derived; couples to funding_status | 2026-06-17_07-04 | 2026-06-17_07-04 |
| R7 · the DB-level exactly-once mechanism | REFINE | not drilled | **THE load-bearing refine** (critique E2); pin a unique constraint on (jump_id, payment_type) + a SELECT FOR UPDATE row-lock; REFINES R1 | 2026-06-17_07-04 | 2026-06-17_07-04 |
| R8 · the verdict-reliability signal | TEST | not drilled | FP-d (quarantined); the false-verified rate gates auto-release (R4) safety; operator-gated is the safe default until known | 2026-06-17_07-04 | 2026-06-17_07-04 |
| R9 · the one unified money ledger | CONSOLIDATE | not drilled | funding-in/settlement-across/withdrawal-out on one `Payment` table; share the integrity DISCIPLINE not one literal gate (critique split E4) | 2026-06-17_07-04 | 2026-06-17_07-04 |
| R10 · validate the outbound send seam | TEST | not drilled | the one external dependency (quarantine, like @wallet/TON-Connect); shared with withdrawal-send → one signing path to secure; off the points/payout critical path | 2026-06-17_07-04 | 2026-06-17_07-04 |
| R11 · the dispute / re-verdict handling + hold-window | REFINE | not drilled | reversed verdict → a compensating entry (not an un-pay); clean only pre-withdrawal → the two-phase-hold window must be ≥ the dispute window | 2026-06-17_07-04 | 2026-06-17_07-04 |

## Individuation History

- **2026-06-17_07-04 (fresh):** 11 identities individuated from the inquiry artifacts.
  - **Splits held (lean-to-split):** R1 (release engine) / R7 (the DB-level exactly-once mechanism) kept split — the critique singled R7 out as THE load-bearing refine, so it earns a visible route despite being R1's internal mechanism; R3 (the refund-send policy) / R10 (the rail's outbound-seam validation) kept split (settlement's refund logic vs the external rail primitive). Both flagged uncertain — review on a depth run.
  - **Merges:** the dispute-handling + the hold-window constraint → R11 (same concern).
  - **Routed to Excluded:** the commission *rate/policy* (the *mechanism* — a `COMMISSION` row at payout — is in R2); the verdict mechanism, the withdrawal/cash-out, the two-phase-hold design, the rail's send internals, funding/escrow-creation.

## Invocation Log

- **2026-06-17_07-04** · mode: root / project-space (breadth) · entry: fresh · 11 identities (teleological 6 / epistemic 5) · high-priority 5 · 0 stale · 2 uncertain-individuations (R1/R7, R3/R10) · verdict: PROCEED.
