# Concept-Map Index — Proof Capture + Storage

> Persistent identity-set for this inquiry's onward route-field (routelister-owned; the `_route.md` state file).
> Records ONLY the within-concept concept-map — identities + their own depth/individuation/timestamps.
> No process/control-flow state. Load → integrate → persist across runs.
> Goal: a deep design spec of proof capture + storage (the dropped recording + the clarifier-slots snapshot,
> linked to the jump; PostgreSQL from the beginning), within the settled frame.

## Identity-Set

| Identity | engagement-type | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|
| R1 · the capture flow (intercept + download + hash) | DEVELOP | not drilled | the heaviest piece (the new work); download-the-bytes not the transient file_id; content-hash = storage-integrity NOT authenticity; rests on R8 (getFile cap) | 2026-06-17_09-44 | 2026-06-17_09-44 |
| R2 · the Proof record (Postgres model + migration) | DEVELOP | not drilled | a NEW table distinct from `user_proofs` (identity-KYC); jump_id FK · expected_outcome_ref · locator+storage_backend · content_hash · captured_at · erased_at; write-once; one-to-many+superseding | 2026-06-17_09-44 | 2026-06-17_09-44 |
| R3 · the blob-location indirection (storage_backend+locator) | DEVELOP | not drilled | THE key simplification (E1/E2); the record holds a locator, never the bytes; the object-store graduation = a backend swap, zero model change; launch backend decided in R7 | 2026-06-17_09-44 | 2026-06-17_09-44 |
| R4 · the expected-outcome reference (reuse the Task snapshot) | DEEPEN | not drilled | the snapshot is FREE (the Task consensus snapshot exists); reference not duplicate; per-Jump copy only if tasks editable; completeness checked in R9 | 2026-06-17_09-44 | 2026-06-17_09-44 |
| R5 · the retention / erasure policy | DEVELOP | not drilled | retain-until-dispute-closes (couples to settlement's hold-window≥dispute-window); erase-bytes-keep-metadata (GDPR); light chain-of-custody at launch | 2026-06-17_09-44 | 2026-06-17_09-44 |
| R6 · the Postgres backend swap (DATABASE_URL) | DEEPEN | not drilled | the user's stance; near-free in CODE (the engine ALREADY branches on `_is_sqlite`); real OPS cost; check for SQLite-specific SQL | 2026-06-17_09-44 | 2026-06-17_09-44 |
| R7 · the launch-blob-location decision | REFINE | not drilled | **the critique's load-bearing refine** (E2); bytea-in-Postgres (literal stance) vs object-store; SURFACE TO THE USER (don't silently pick S3); depends on R11 | 2026-06-17_09-44 | 2026-06-17_09-44 |
| R8 · the getFile-cap capture fallback | REFINE | not drilled | the capture-no-loss refine (FP-d); the ~20MB Bot API getFile cap → a local Bot API server / a recording-length cap; no-hole guarantee before capture ships — ↗ devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md (self-hosted Telegram gateway removes the ~20MB cap; recording-length cap now optional) | 2026-06-17_09-44 | 2026-06-18_13-14 |
| R9 · the snapshot-completeness validation | TEST | not drilled | does the Task snapshot capture the FULL expected-outcome the verdict judges against (slots + proof-requirements)? if more, reference/snapshot the fuller artifact | 2026-06-17_09-44 | 2026-06-17_09-44 |
| R10 · the FP-d auditability consolidation | CONSOLIDATE | not drilled | the proof is settlement's FP-d substrate — NECESSARY for dispute adjudication + the false-verified-rate audit, NOT an automated measurement | 2026-06-17_09-44 | 2026-06-17_09-44 |
| R11 · the recording-size distribution | TEST | not drilled | unmeasured; sets R7 (bytea-vs-object-store tenability) + R8 (whether the cap bites); short-clips vs long-screen-recordings | 2026-06-17_09-44 | 2026-06-17_09-44 |

## Individuation History

- **2026-06-17_09-44 (fresh):** 11 identities individuated from the inquiry artifacts.
  - **Splits held (lean-to-split):** R7 (the launch-blob-location decision) kept split from R3 (the indirection builds the abstraction; R7 decides the launch backend — the critique singled it out as the load-bearing surface-to-user refinement); R8 (the getFile-cap fallback) kept split from R1 (capture builds the flow; R8 resolves the external cap). Both flagged uncertain (R3-vs-R7).
  - **Routed to Excluded:** content-authenticity (the verification component's, not storage's); the verification logic; the clarifier; the simpler-Telegram-only path; re-deciding-the-stance.

## Invocation Log

- **2026-06-17_09-44** · mode: root / project-space (breadth) · entry: fresh · 11 identities (teleological 6 / epistemic 5) · high-priority 5 · 0 stale · 1 uncertain-individuation (R3/R7) · verdict: PROCEED.
