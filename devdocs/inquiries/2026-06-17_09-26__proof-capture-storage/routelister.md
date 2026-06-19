# Route-Map — Proof Capture + Storage

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs). goal: "a deep design spec of proof capture + storage (persist the uploaded recording [today dropped] + a point-in-time snapshot of the clarifier's cleaned-up slots, linked to the jump; PostgreSQL from the beginning) — the capture flow, the storage model, the snapshot, the retention/compliance policy, the Postgres backend — serving evidence-integrity / dispute-resolution / compliance / point-in-time-immutability / ship-readiness." Save the route-map to `…/routelister.md`; the index lives at `…/_route.md` (fresh — created this run).

---

## Map Header

- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 11 · **High-priority:** 5 · **Excluded:** 5
- **At-a-glance:** the onward field is **6 build-routes** (DEVELOP/DEEPEN — the 6 decomposition pieces) and **5 sharpen-routes** (REFINE/TEST/CONSOLIDATE — the launch-blob-location decision, the getFile-cap fallback, the snapshot-completeness check, the FP-d-auditability consolidation, the recording-size distribution). The critical path the inquiry settled: **R6+R2+R3 → R1(+R4) → R5** (backend → record + blob-abstraction → capture → retention). The two load-bearing sharpenings the critique surfaced: **R7 (surface the launch-blob-location to the user)** + **R8 (the getFile-cap capture fallback)**.

---

## Route Index

| # | Direction | grain | kind | engagement-type | Priority | Conf |
|---|---|---|---|---|---|---|
| R1 | the capture flow (intercept + download + hash) | project-space | teleological | DEVELOP | HIGH | MED |
| R2 | the Proof record (the Postgres model + migration) | project-space | teleological | DEVELOP | HIGH | HIGH |
| R3 | the blob-location indirection (storage_backend + locator) | project-space | teleological | DEVELOP | HIGH | HIGH |
| R4 | the expected-outcome reference (reuse the Task snapshot) | project-space | teleological | DEEPEN | MED | HIGH |
| R5 | the retention / erasure policy | project-space | teleological | DEVELOP | MED-HIGH | MED |
| R6 | the Postgres backend swap (DATABASE_URL) | project-space | teleological | DEEPEN | MED-HIGH | HIGH |
| R7 | the launch-blob-location decision (bytea-in-Postgres vs object-store) | project-space | epistemic | REFINE | HIGH | MED |
| R8 | the getFile-cap capture fallback | project-space | epistemic | REFINE | HIGH | MED |
| R9 | the snapshot-completeness validation | project-space | epistemic | TEST | MED | MED |
| R10 | the FP-d auditability consolidation (the cross-concept payoff) | project-space | epistemic | CONSOLIDATE | MED | MED |
| R11 | the recording-size distribution | project-space | epistemic | TEST | MED | LOW |

---

## Per-Route Records

### R1 — the capture flow (intercept + download + hash)
- **Goal:** the proof spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build how the dropped recording gets captured — enable `PROOF_UPLOAD_ENABLED`, intercept the Telegram video at submit, **download the bytes** (not the transient `file_id`), content-hash, write the Proof record.
- **WHY:** decomposition's P1 (the heaviest piece — the genuine new work); the recording is **dropped today** (verified: `PROOF_UPLOAD_ENABLED=False`), so capture is the gap the whole concept closes.
- **Priority:** HIGH · **Confidence:** MED (rests on the Telegram `getFile` cap — R8)
- **Guidance Mode:** compact
  - · "download the bytes at capture — the `file_id` is transient (expiry/change); evidence must not depend on someone else's store" (critique FP-d)
  - · "content-hash the bytes at capture (storage-integrity, NOT content-authenticity — that's the verification component's)" (critique E3)
  - **Meaning-gaps:**
    - the `getFile` ~20MB cap for long recordings — high — resolved in R8 (the fallback)

### R2 — the Proof record (the Postgres model + migration)
- **Goal:** the proof spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the new `Proof` table (DISTINCT from the identity-KYC `user_proofs`): `jump_id` FK · `expected_outcome_ref` · `recording_locator` + `storage_backend` · `content_hash` · `captured_at` · `erased_at`; write-once; a migration.
- **WHY:** decomposition's P2; **the record is the truth** (innovation E2) — the standard attachment-pattern record, grounded in the existing `Jump`.
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "a NEW table, distinct from `user_proofs` (identity-KYC) — different subject (a Jump's work, not the user's identity)" (sensemaking A4)
  - · "write-once / immutable; one-to-many proofs per jump with a current/superseding marker (the Jump has UniqueConstraint(task_id, jumper_id))" (critique E9)

### R3 — the blob-location indirection (storage_backend + locator)
- **Goal:** the proof spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the `storage_backend` + `locator` abstraction — write(bytes)→locator, read(locator)→bytes, erase(locator) — so the recording bytes live behind a swappable backend.
- **WHY:** decomposition's P3; innovation's E1/E2 — **the key simplification**: the blob is a pluggable, content-addressed attachment (Rails ActiveStorage / Django-storages shape), so "Postgres from the beginning" + the object-storage graduation coexist (the graduation = a backend swap, zero model change).
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "the launch backend is decided in R7; the object-storage graduation is a `storage_backend` flip — NO model change" (the deferred blob-location)
  - · "the record (R2) holds a locator, never the bytes directly (except when the backend IS bytea) — this is the seam that makes the location swappable" (decomposition hidden-coupling)

### R4 — the expected-outcome reference (reuse the Task snapshot)
- **Goal:** the proof spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEEPEN
- **Movement:** wire the Proof's `expected_outcome_ref` to **reference the Task's existing clarifier consensus snapshot** (via `Jump → Task`), not a per-Jump duplicate.
- **WHY:** decomposition's P4; **the snapshot is FREE** (innovation E4) — the Task already stores the consensus snapshot (verified in code), so the proof references it.
- **Priority:** MED · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "reference, don't duplicate — the Task snapshot is frozen at launch; a per-Jump copy ONLY if tasks become editable post-launch" (sensemaking A2)
  - · "verify the snapshot captures the FULL expected-outcome the verdict judges against (see R9)" (critique E4)

### R5 — the retention / erasure policy
- **Goal:** the proof spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the evidence lifecycle — retain until the dispute window closes; access-control (personal data); erase-bytes-keep-metadata on window-expiry/legal-request.
- **WHY:** decomposition's P5; the recording is personal data (GDPR vs evidence-immutability); innovation's E7 chain-of-custody (light at launch).
- **Priority:** MED-HIGH · **Confidence:** MED
- **Guidance Mode:** compact
  - · "retain-until-dispute-closes (couples to settlement's two-phase-hold-window ≥ dispute-window); access operator/dispute-only" (sensemaking KI6)
  - · "erase the recording BYTES (via R3's erase) but KEEP the metadata + content-hash + set `erased_at` — the audit trail survives erasure" (the GDPR-vs-evidence resolution)
  - · "light chain-of-custody at launch (hash + retain + erase + basic access-control); the full seal/audit-log is the compliance graduation" (critique E7)

### R6 — the Postgres backend swap (DATABASE_URL)
- **Goal:** the proof spec · **grain:** project-space · **kind:** teleological · **engagement-type:** DEEPEN
- **Movement:** move the project from SQLite to PostgreSQL (the user's stance) — set `DATABASE_URL` to a `postgres://` URL; verify the migrations run on Postgres; use `jsonb` + FK-integrity.
- **WHY:** the user's explicit "PostgreSQL from the beginning"; **near-free in CODE** — the engine **already branches on `DATABASE_URL`** (`_is_sqlite`, verified).
- **Priority:** MED-HIGH · **Confidence:** HIGH (the code swap; the ops is real)
- **Guidance Mode:** compact
  - · "the CODE swap is near-free (the engine branches; Alembic migrations are portable with batch mode) — but the OPS cost (running + backing up Postgres) is real, and the user opted into it" (critique E6)
  - · "verify no SQLite-specific SQL/pragmas leaked into queries; keep SQLite usable for local/CI tests" (critique E6)

### R7 — the launch-blob-location decision (bytea-in-Postgres vs object-store)
- **Goal:** the proof spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFINE
- **Movement:** decide where the recording bytes live AT LAUNCH (behind R3's indirection) — bytea-in-Postgres (the literal "Postgres for storage") vs a local/object store — and **surface this to the user**.
- **WHY:** **the critique's load-bearing refinement** (E2) — "Postgres from the beginning" is satisfied for the RECORD (R2); the BLOB's launch location is the open sub-decision, and the indirection enables either. Defaulting silently to object storage would quietly reinterpret the user's stance.
- **Priority:** HIGH · **Confidence:** MED (the indirection defers it; the recommendation needs the user)
- **Guidance Mode:** compact
  - · "default to bytea-in-Postgres at launch (the literal stance) IF recordings are short/start-small; the indirection (R3) keeps the object-store swap free — but surface the choice to the user, don't silently pick S3" (critique E2)
  - · "the decision depends on the recording-size distribution (R11)" (the size tension)

### R8 — the getFile-cap capture fallback
- **Goal:** the proof spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFINE
- **Movement:** resolve the Telegram Bot API `getFile` ~20MB download cap — so capture (R1) has no hole for long recordings: a local Bot API server / MTProto, or a recording-length cap.
- **WHY:** the critique's capture-no-loss refinement (FP-d) — if `getFile` blocks the download, the recording is lost anyway (the very failure this concept exists to prevent).
- **Priority:** HIGH · **Confidence:** MED
- **Guidance Mode:** compact
  - · "either run a local Bot API server (raises the cap) OR cap the recording length so it stays under ~20MB — decide before capture ships" (the no-hole guarantee)

### R9 — the snapshot-completeness validation
- **Goal:** the proof spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** validate that the Task consensus snapshot (R4) captures the FULL "expected outcome" the verification component judges against (the slots + any proof-requirements), not just the cleaned-up slots.
- **WHY:** the critique's E4 caveat — if the verdict judges against more than the snapshot, the proof's expected-outcome reference is incomplete (and the dispute substrate is weaker).
- **Priority:** MED · **Confidence:** MED
- **Guidance Mode:** compact
  - · "if the verdict judges against more than the slots, reference (or snapshot) that fuller artifact" (critique E4)

### R10 — the FP-d auditability consolidation (the cross-concept payoff)
- **Goal:** the proof spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** CONSOLIDATE
- **Movement:** consolidate how the proof store serves settlement's FP-d — the retained proof is the substrate for dispute adjudication (settlement's compensating-entry) AND for the false-verified-rate measurement that gates safe auto-release.
- **WHY:** innovation's E5 — the cross-concept payoff; the proof is the **necessary** auditable substrate FP-d was missing.
- **Priority:** MED · **Confidence:** MED
- **Guidance Mode:** compact
  - · "the proof is the NECESSARY substrate (enables a human/oracle audit of a proof sample), NOT an automated reliability measurement — that's a separate downstream activity" (critique E5)

### R11 — the recording-size distribution
- **Goal:** the proof spec · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** measure how large task-completion recordings actually are (short clips vs long screen-recordings) — which sets the launch-blob-location (R7) and whether the getFile cap (R8) bites.
- **WHY:** the critique's unexplored region — bytea-in-Postgres is tenable only for small recordings; the cap bites only for large ones; the size distribution decides both.
- **Priority:** MED · **Confidence:** LOW (an empirical distribution, no data yet)
- **Guidance Mode:** compact
  - · "observable once recordings flow; tightens R7 (bytea-vs-object-store) + R8 (the cap fallback)" (the size tension)

---

## Excluded (candidate-concepts considered + rejected, with reasons)

| Candidate | Why excluded |
|---|---|
| **The verification LOGIC** (how verified/rejected is produced from the proof) | `_branch` NOT-list — the verification component judges the proof; this concept *provides* the evidence, it doesn't judge it. |
| **The clarifier** (which produces the consensus snapshot) | `_branch` NOT-list — the snapshot SOURCE; this concept *references* it (R4), it doesn't produce it. |
| **Content-authenticity** (is the recording genuine / un-staged?) | The verification component's problem, not storage's — the content-hash (R1) is storage-integrity (the stored = the captured), NOT authenticity (critique E3). |
| **The simpler Telegram-channel-only-no-storage path** | Explicitly the *simpler* form the user REJECTED (they want real storage + Postgres). |
| **Re-deciding the launch stance / the maturity-staging** | Settled; out of scope. |

---

## Telemetry

- **Mode:** root / project-space (breadth) · **Entry:** fresh (created `_route.md` this run)
- **Identities enumerated:** 11 · **Routes by kind:** teleological 6 (R1–R6) / epistemic 5 (R7–R11) · **High-priority:** 5 (R1, R2, R3, R7, R8)
- **Engagement-type distribution:** DEVELOP 4 · DEEPEN 2 · REFINE 2 · TEST 2 · CONSOLIDATE 1
- **Individuations made:** kept R7 (the launch-blob-location decision) split from R3 (the indirection builds the abstraction; R7 decides the launch backend — the critique singled it out as the load-bearing surface-to-user refinement); kept R8 (the getFile-cap fallback) split from R1 (the capture builds the flow; R8 resolves the external cap); routed content-authenticity to Excluded (the verification component's, not storage's).
- **Uncertain individuations flagged:** R3 (build the indirection) vs R7 (decide the launch backend) — review on a depth run if they prove inseparable.
- **Stale entries:** none (fresh).
- **Convergence:** swept at identity resolution; a second sweep yielded no new goal-relevant identities. Frontier flags: none.
- **Failure modes checked** — LAYER 1: Over-merge (guarded — R7/R8 split as the two load-bearing refinements) · Under-coverage (all 6 pieces + the 6 critique corrections + the open flags covered) · Wrong-grain (identities, not manifestations) · Goal-loss (every route biased to the proof-spec goal) · Type-misassignment (each verb partitioned by kind + checked) · Index-drift (fresh) — none fired. LAYER 2: Selection-creep (no winner chosen — Priority attributive) · Process-coupling (no control-flow routes — the critical path R6+R2+R3→R1→R5 is a header signal, not a route) · Description-collapse (prescriptive directions) · Manifestation-dump (one route per identity) — none fired.
- **Self-assessment verdict: PROCEED** — the onward route-field is enumerated, typed, and guided; ready for the consumer.
