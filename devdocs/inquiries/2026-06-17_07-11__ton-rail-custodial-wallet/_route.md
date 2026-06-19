# Concept-Map Index — The TON Rail (Custodial Hot-Wallet)

> Persistent identity-set for this inquiry's onward route-field (routelister-owned; the `_route.md` state file).
> Records ONLY the within-concept concept-map — identities + their own depth/individuation/timestamps.
> No process/control-flow state. Load → integrate → persist across runs.
> Goal: a deep design spec of the TON rail (the chain-I/O substrate beneath the money ledger), within the
> custodial / off|points|real_crypto / single-rail-per-task / TON-first / two-phase-hold frame.

## Identity-Set

| Identity | engagement-type | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|
| R1 · the custodial wallet + key custody (security core) | DEVELOP | not drilled | top-weighted (D1); float-bounding-not-key-hardening; ENFORCED cap+sweep (critique E3); launch form decided in R8 | 2026-06-17_07-32 | 2026-06-17_07-32 |
| R2 · the send primitive (sign-and-send + seqno) | DEVELOP | not drilled | unified outbound (refund+withdrawal); seqno = on-chain exactly-once (complements settlement's DB exactly-once); serial-wallet ceiling; retry-same-seqno | 2026-06-17_07-32 | 2026-06-17_07-32 |
| R3 · the watch/confirm primitive (deposit-watcher) | DEVELOP | not drilled | **the FIRST near-immediate automation** (critique E2); finality + tx-hash-idempotency + Payment.status; rests on R9 | 2026-06-17_07-32 | 2026-06-17_07-32 |
| R4 · the deposit-comment reconciliation (parse) | DEVELOP | not drilled | **parse-not-match** (rail parses, funding matches); native+jetton; comment-floor inherits the exchange-stripped failure class | 2026-06-17_07-32 | 2026-06-17_07-32 |
| R5 · the @username resolver | DEVELOP | not drilled | Telegram-Wallet (@wallet, quarantined — R9) + paste floor (typo-loss class); rail resolves, withdrawal owns the destination | 2026-06-17_07-32 | 2026-06-17_07-32 |
| R6 · the rail interface + multi-rail registry | DEVELOP | not drilled | the Provider/Signer/Resolver adapter shape (web3, E1); bidirectional (E6); keep THIN/TON-shaped/YAGNI; USDT reuses the same wallet | 2026-06-17_07-32 | 2026-06-17_07-32 |
| R7 · the manual-floor launch slice | DEVELOP | not drilled | **the launch slice — a ledger + an operator runbook with ZERO platform-side TON code** (E2); the loop closes; graduates into R3 (the watcher) | 2026-06-17_07-32 | 2026-06-17_07-32 |
| R8 · the key-custody model decision | REFINE | not drilled | **load-bearing security sharpening**; operator's-wallet bootstrap (TRUSTED-FOUNDER only, time-boxed — critique E5) → platform-key+controls → MPC; enforced cap+sweep | 2026-06-17_07-32 | 2026-06-17_07-32 |
| R9 · validate the external APIs | TEST | not drilled | @wallet · TON-Connect · the TON-API/SDK choice — the 3 quarantines + the API pick; ALL OFF the critical path (the manual floor ships without them) | 2026-06-17_07-32 | 2026-06-17_07-32 |
| R10 · the graduation roadmap | CONSOLIDATE | not drilled | operator→auto→MPC→contract-escrow (away from custody, E8); USDT light-jetton; contract-escrow = a discontinuous non-custodial re-architecture (likely a separate inquiry) | 2026-06-17_07-32 | 2026-06-17_07-32 |
| R11 · the float-accumulation curve | TEST | not drilled | unmeasured; small-amounts ≠ small-float (un-withdrawn balances + concurrent escrow accumulate); sets the cap+sweep cadence (R1/R8) | 2026-06-17_07-32 | 2026-06-17_07-32 |

## Individuation History

- **2026-06-17_07-32 (fresh):** 11 identities individuated from the inquiry artifacts.
  - **Splits held (lean-to-split):** R7 (the manual-floor launch slice) kept split from R1–R6 — it is the launch *configuration* + the operator runbook + the ledger-recording path, the highest-near-term buildable, distinct from the automation; R1 (build the wallet/key) / R8 (decide the custody model + bootstrap) kept split (build vs decide) — flagged uncertain.
  - **Merges:** the operator-as-custodian bootstrap + the enforced-cap/sweep + the expiry-triggers → R8 (one coherent custody-decision route).
  - **Routed to Excluded:** contract-escrow-as-a-launch-build (R10 names it as a graduation); the money-accounting/release-logic; the withdrawal destination; re-deciding the stance; a heavy multi-rail framework (YAGNI).

## Invocation Log

- **2026-06-17_07-32** · mode: root / project-space (breadth) · entry: fresh · 11 identities (teleological 7 / epistemic 4) · high-priority 5 · 0 stale · 1 uncertain-individuation (R1/R8) · verdict: PROCEED.
