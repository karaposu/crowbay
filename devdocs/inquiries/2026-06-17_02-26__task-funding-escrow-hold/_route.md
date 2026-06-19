# Concept-Map Index — Task Funding + Escrow-Hold

> Persistent identity-set for this inquiry's onward route-field (routelister-owned; the `_route.md` state file).
> Records ONLY the within-concept concept-map — identities + their own depth/individuation/timestamps.
> No process/control-flow state (no cycles, verdicts, terminate/widen/merge). Load → integrate → persist across runs.
> Goal: a deep design spec of task funding + escrow-hold (inbound: deposit → match → hold), within the
> public-real-money / off|points|real_crypto / custodial / single-rail-per-task / TON-first / two-phase-hold frame.

## Identity-Set

| Identity | engagement-type | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|
| R1 · the invoice / expected-deposit object | DEVELOP | not drilled | meaning-gaps: the invoice↔`escrow_hold`↔`Task.funding_status` 3-structure boundary [high]; the lifecycle + expiry-vs-finality race [mid] | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R2 · the reconciler + funded-gate (integrity core) | DEVELOP | not drilled | the heaviest piece; gate = finalized+≥budget+matched+once+rail, err-not-funded; invoice-paid → confirmation-not-search | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R3 · the deposit watcher (two-mode) | DEVELOP | not drilled | two-mode (per-invoice finality poll + chain-watch); chain-watch NOT optional; native-TON + jetton parsing | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R4 · the escrow ledger ops | DEEPEN | not drilled | VALIDATED vs codebase (`PaymentType.ESCROW_HOLD` exists); refund-to-sender+override; earmark invariant; settlement-transfer seam to C3 | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R5 · the funding flow / UX | DEVELOP | not drilled | rests on R10 (quarantined); comment-fallback is first-class; pin the rail; meaning-gap: TON-Connect request+proof shape [high] | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R6 · the operator queue | DEVELOP | not drilled | reuses `OPERATOR_USER_IDS` + clarifier operator-gated pattern; dust/spam folded in | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R7 · the points-funding path | DEVELOP | not drilled | role REFRAMED by critique: mock-money build/test backend, NOT a real-money-launch deferral; mirrors `CLARIFIER_BACKEND` mock-first | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R8 · the Task lifecycle + funding-gate | DEVELOP | not drilled | VALIDATED vs codebase (no funding fields; "launch unfunded" today); `funding_status` derived gate, not source-of-truth; funding-precedes-visibility | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R9 · per-task deposit addresses | PURSUE-SEED | not drilled | DEFERRED; revival trigger = a large exchange/comment-stripped segment (R12) → may graduate early | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R10 · the TON-Connect funding API validation | TEST | not drilled | QUARANTINED (FP-b; no API access); same shape as the outbound @wallet quarantine; comment-fallback is the floor | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R11 · the money-integrity chain | TEST | not drilled | spans R2/R3/R4; adversarial set: seen-not-final / under-budget / double-tx / wrong-rail / wrong-task / post-expiry; the err-not-funded regression suite | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R12 · the funding-mix ratio | TEST | not drilled | unmeasured; absorbs E7 (exchange-hard-segment); re-weights R5 primary/fallback + pulls R9 earlier/later | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R13 · the finality / confirmation threshold | REFINE | not drilled | calibration knob in R3/R2; trades latency vs reorg-safety; couples to R1/R8 expiry race | 2026-06-17_02-54 | 2026-06-17_02-54 |
| R14 · commission-in-escrow | REFINE | not drilled | held=budget vs +commission upfront; leans budget+commission-at-payout; must agree with settlement (C3) | 2026-06-17_02-54 | 2026-06-17_02-54 |

## Individuation History

- **2026-06-17_02-54 (fresh):** 14 identities individuated from the inquiry artifacts.
  - **Merges:** E7 (exchange-hard-segment) → R12 (funding-mix) — same referent; refund-to-sender + exchange-override → R4 (facet of escrow ledger ops); the E5 reframe → R7 (a role-correction already made, not a pending route).
  - **Splits held (lean-to-split):** the invoice object (R1) / the `escrow_hold` row (R4) / `Task.funding_status` (R8) kept as three distinct data structures (different lifecycle stages: expected → confirmed-held → gate-flag). R1 (invoice data) / R2 (reconciler logic) kept split (data-structure vs behavior) — flagged uncertain, review on a depth run.

## Invocation Log

- **2026-06-17_02-54** · mode: root / project-space (breadth) · entry: fresh · 14 identities (teleological 9 / epistemic 5) · high-priority 8 · 0 stale · 1 uncertain-individuation (R1/R2) · verdict: PROCEED.
