# Innovation — Proof Capture + Storage

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/_branch.md` (seed = the 6 decomposition pieces; the user set the backend stance "use PostgreSQL from the beginning").

## Seed + Methodology-Mode

**Seed:** the proof pieces (P1 capture · P2 Proof-record · P3 blob-indirection · P4 snapshot-reference · P5 retention · P6 Postgres-swap), reframed by sensemaking as **capture the dropped recording + reference the expected outcome as immutable evidence, the Postgres record split from a swappable blob backend**. Where are the emergent collapses, inversions, simplifications?
**Inherited mode:** Standard-default. **Alternative named:** Contrarian-rethink — challenge whether the platform should STORE the recording at all (verify-and-discard). **Decision:** Standard-default, route the contrarian work through the **Inherited Frame Audit**.

**Central assumptions (audit):** A1 store the recording · A2 the record is Postgres, the blob is an indirection · A3 reuse the Task snapshot · A4 download the bytes · A5 the proof is the evidence behind the verdict (auditability).

---

## Phase 2 — Generate (7 mechanisms × generic / focused / contrarian)

**1. Lens Shifting (Framer)**
- *generic* — under a **"proof is a content-addressed evidence record"** lens: the content-hash IS the proof's identity; the bytes are addressable by hash (tamper-evidence + dedup for free).
- *focused (P3)* — under a **"`storage_backend` is a storage driver"** lens: the locator indirection is a pluggable storage service (Rails ActiveStorage / Django-storages) — the bytes are abstracted; the model is backend-agnostic.
- *contrarian* — under a **"verify-and-discard"** lens: don't store the recording — verify it in real-time, keep only the verdict + a hash. (challenges A1.) → fails for disputes (no replay) but names the privacy-minimal extreme + the eventual low-risk-task discard.

**2. Combination (Generator)**
- *generic* — **content-hash + the Jump + the Task snapshot = a tamper-evident evidence TRIPLE** (what-was-done [recording-hash] + who [jump] + what-was-expected [task snapshot]).
- *focused* — **the `storage_backend` indirection + Postgres `jsonb` = a queryable evidence record** (the snapshot is `jsonb`; the blob is a pluggable service) — the standard attachment shape.
- *contrarian* — **proof-storage + settlement's dispute path = the proof IS the dispute substrate**; storing it is what makes the compensating-entry (settlement E8) adjudicable. *(near-miss — confirms the FP-d link.)*

**3. Inversion (Framer; depth-checked)**
- *generic* — "the platform downloads + stores the recording" → "the platform stores a POINTER + a hash; the bytes live in a blob service" (component) → again → "**the proof RECORD is the truth; the blob is a replaceable, content-addressed ATTACHMENT — the record + hash survive the blob being moved or erased**" (system; the record-is-truth, blob-is-attachment split).
- *focused (P4)* — "snapshot the expected outcome" → "**the expected outcome is ALREADY snapshotted (the Task consensus snapshot); the proof just REFERENCES it**" (system; the snapshot is *free* — no new capture).
- *contrarian (A1)* — "store the recording" → "store only the hash; the Jumper keeps the bytes" → **fails** (the Jumper could delete/alter; the platform needs the bytes for disputes) → **store-the-bytes confirmed, the hash is the integrity anchor.**

**4. Constraint Manipulation (Framer; both directions)**
- *ADD* — "the proof is write-once / append-only" → immutability by construction (no UPDATE on the recording/hash).
- *ADD* — "every recording is content-hashed at capture" → tamper-evidence + dedup (the same recording stored once).
- *REMOVE* — "remove the blob from the model" → the model holds only a locator + hash; the bytes are external (= Inversion-generic).
- *REMOVE* — "remove the duplicate snapshot" → reference the Task snapshot (= Inversion-focused).

**5. Absence Recognition (Generator; both levels)**
- *patch* — **recording-format validation** (is it a video? duration? codec?) — at capture, to reject junk.
- *patch* — **the resubmission case** — a Jumper re-uploads after a rejection → one-to-many proofs per jump (a new proof supersedes / is appended).
- *redesign (from-scratch)* — proof-storage would be an **evidence ledger / content-addressed attachment store** (Rails ActiveStorage / Django-storages / git-LFS): a record (Postgres) + a pluggable blob service + content-addressing (hash) + a retention lifecycle. The standard "attachment" pattern.
- *redesign (already-present)* — the project **already** has the `Jump` (SUBMITTED + submitted_at), the Task consensus snapshot, the engine `DATABASE_URL` branch → the proof **attaches** to existing structures; it's an attachment + a reference, not a new subsystem.

**6. Domain Transfer (Generator; native + different)**
- *native (web frameworks)* — **Rails ActiveStorage / Django-storages**: a DB record + a pluggable storage service (local / S3 / etc.) + content-addressing. **THE canonical attachment pattern** — maps exactly to P2 (record) + P3 (service) + the hash.
- *native (content-addressed storage)* — **git-LFS / IPFS**: content-addressed blobs (hash = the address) → dedup + tamper-evidence for free. Maps to the content-hash + the locator.
- *different (legal evidence / chain-of-custody)* — evidence has a **chain-of-custody**: captured → hashed → sealed → access-logged → retained → disposed. Validates the immutability + access-control + retention + the audit-trail-survives-erasure.

**7. Extrapolation (Generator)**
- *generic* — volume × recordings = blob growth → the object-storage graduation (the indirection makes it a swap); bytea-in-Postgres would bloat backups → **the indirection is the pressure-relief**.
- *focused* — as the verification component matures, **retained proofs become the reliability-measurement substrate** — the false-verified rate (settlement's auto-release gate) can only be measured if proofs are kept to re-judge.
- *contrarian* — as compliance/liability grows, **the recording (personal data) becomes a liability to HOLD** → the evolution is toward minimal-retention + erasure + (eventually) verify-and-discard for low-risk tasks. The trajectory may be toward LESS storage, not more.

---

## Inherited Frame Audit

| Assumption | Type | Challenged? | By |
|---|---|---|---|
| A1 store the recording | Design | **YES** | verify-and-discard (Lens/Inversion contrarian) FAILED for disputes but names the privacy-minimal + the low-risk-discard graduation |
| A2 record-Postgres / blob-indirection | Belief | **YES → refined** | "bytes in a blob service from the start" → the **record-is-truth, blob-is-attachment** split (the indirection holds) |
| A3 reuse the Task snapshot | Design | **YES → strengthened** | Inversion-focused confirms it (the snapshot is *already there* — free) |
| A4 download the bytes | Belief | **YES → strengthened** | "store only the hash, Jumper keeps the bytes" FAILED (Jumper could alter) → download-confirmed, hash-is-the-anchor |
| A5 the proof = auditability | Belief | **YES → refined** | the less-storage extrapolation → **retain-by-risk** (the proof is auditability WHILE retained) |

All five challenged → audit **strengthens** (the attachment-pattern + content-addressing is the big simplification; the record-is-truth split makes the blob deferrable; the snapshot-reuse makes it free; download + hash survived inversion). No override.

---

## Phase 3 — Test (survivors + dispositions)

| # | Candidate | Nov | Survives | Fertile | Action | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | **Proof-storage is the standard "attachment" pattern** (a Postgres record + a pluggable blob service + content-addressing — ActiveStorage / Django-storages) | HIGH | survives — the canonical web pattern | HIGH | HIGH | domain + absence + combination (3) | **ACTIONABLE** — the headline shape |
| **E2** | **The record is the truth, the blob is a replaceable attachment** (resolved by a content-addressed locator; the record + hash survive blob-movement/erasure) | HIGH | survives — makes the blob-location deferrable | HIGH | HIGH | inversion | **ACTIONABLE** — the key simplification |
| **E4** | **The expected-outcome snapshot is FREE** (already captured as the Task consensus snapshot; the proof just references it) | HIGH | survives — the snapshot exists in code | HIGH | HIGH | inversion + constraint | **ACTIONABLE** — the snapshot-reuse |
| **E5** | **The proof store is settlement's FP-d substrate** (retained proofs enable dispute adjudication AND the false-verified-rate measurement that gates auto-release) | MED-HIGH | survives | HIGH | HIGH | combination + extrapolation | **ACTIONABLE** — the cross-concept payoff |
| **E3** | **The content-hash is the integrity anchor** (tamper-evidence + dedup + the audit-trail-survives-erasure) | MED-HIGH | survives | HIGH | HIGH | lens + domain (git-LFS) | **ACTIONABLE** — the evidence-integrity mechanism |
| **E6** | **"Postgres from the beginning" is near-free** (the engine already branches on `DATABASE_URL`; the record + `jsonb` are clean wins; the blob indirection absorbs the video-blob concern) | MED-HIGH | survives — grounded in the engine code | HIGH | HIGH | absence (already-present) | **ACTIONABLE** — the backend story |
| **E7** | **Chain-of-custody lifecycle** (capture → hash → seal → access-log → retain → erase-bytes-keep-metadata) | MED | survives — the legal-evidence transfer | MED | HIGH | domain | **ACTIONABLE** — fold into P5 |
| **E9** | **Resubmission = a new proof supersedes** (one-to-many proofs per jump) | MED | survives | MED | HIGH | absence | **ACTIONABLE** — fold into P2 |
| **E8** | **Retain-by-risk / eventual verify-and-discard for low-risk tasks** (the privacy-minimal evolution) | MED | survives — the contrarian extrapolation | MED | needs maturity | extrapolation + lens | **DEFERRED** — a future privacy/compliance graduation (revive when retention liability bites) |

**RE-TEST trigger:** E2 (record-is-truth, blob-is-attachment) + E4 (snapshot-is-free) recast the decomposition's "P1 is the heaviest." Re-tested: P1's weight is purely the **Telegram download + the `getFile` cap** — the MODEL (P2+P3+P4) is the standard attachment pattern + a free snapshot reference, so the *conceptual* load is light; the heaviness is the Telegram file-handling alone. ✓ And E6 recasts the "Postgres for a video blob" worry: **the blob never NEEDS to be in Postgres** (the indirection); Postgres holds the record. ✓

---

## Assembly Check — the emergent architecture

Combining the ACTIONABLE survivors:

> **Proof capture + storage is the standard "attachment" pattern applied to task-completion evidence.** A Postgres **Proof record** (the truth: the `Jump` FK, the referenced expected-outcome, a content-hash, `captured_at`) + a **pluggable blob service** (the `storage_backend` + `locator` indirection — bytea / file_id / object-store, swappable) + **content-addressing** (the hash = the integrity anchor; tamper-evidence + dedup + survives-erasure) — exactly like Rails ActiveStorage / Django-storages (E1). The **record is the truth; the blob is a replaceable attachment** (E2) — so "Postgres from the beginning" holds (the record + `jsonb` are clean wins; the engine already branches on `DATABASE_URL`, E6) and the object-storage graduation is a pure backend swap. The **expected-outcome snapshot is free** (already captured as the Task consensus snapshot; the proof references it, E4). Capture **downloads the bytes** (the `file_id` is transient) and **content-hashes** them. The evidence follows a **chain-of-custody lifecycle** (capture → hash → seal → access-log → retain-until-dispute → erase-bytes-keep-metadata, E7), retention coupling to settlement's dispute window; resubmissions append a superseding proof (E9). And the whole store is **settlement's FP-d substrate** (E5): retained proofs make verdicts auditable/disputable AND enable the false-verified-rate measurement that gates safe auto-release.

**Emergent value:** reframing proof-storage as the **standard attachment pattern + content-addressing** dissolves the "scary video-blob-in-Postgres" worry — the record is in Postgres (clean), the blob is a pluggable, content-addressed, swappable attachment, and the snapshot is *free* (reused, E4). The cross-concept payoff is large: the proof store is exactly the **auditability substrate settlement's FP-d was missing** (E5) — it is what lets disputes be adjudicated and the false-verified rate be measured to safely graduate auto-release. And "Postgres from the beginning" is **near-free** because the engine already branches (E6). This serves evidence-integrity (content-hash + immutability + chain-of-custody), ship-readiness (a standard pattern over existing structures — the `Jump`, the Task snapshot, the engine branch), compliance (retain-by-risk + erase-bytes-keep-metadata), and de-risk (the indirection defers the blob-location decision to a config swap). One real constraint: the Telegram `getFile` ~20MB cap on capture (the local-Bot-API-server / length-cap fallback).

---

## Telemetry

- Generators: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers: **3/3** (Lens, Constraint, Inversion)
- **Convergence: YES** — Domain (ActiveStorage / git-LFS) + Combination (the evidence-triple) + Absence (the attachment redesign) + Inversion (record-is-truth-blob-is-attachment) converge on **"the standard attachment pattern + content-addressing"** (E1+E2). High confidence.
- Survivors tested: **9/9** (7 ACTIONABLE [E1/E2/E3/E4/E5/E6/E7/E9], 1 DEFERRED [E8 retain-by-risk]) · RE-TEST fired (P1's weight is the Telegram download alone; the blob never needs to be in Postgres).
- Inherited Frame Audit: fired-and-satisfied (all 5 challenged; A2 refined to record-is-truth/blob-is-attachment, A3/A4 strengthened, A5 refined to retain-by-risk; verify-and-discard FAILED-for-disputes-but-named; no override).
- Failure modes observed: **none** — not premature-eval; not single-mechanism (7); not early-frame-lock (kept going past the attachment pattern to the FP-d-substrate + the chain-of-custody + retain-by-risk); not innovation-without-grounding (ActiveStorage + git-LFS + the repo's `Jump`/Task-snapshot/`DATABASE_URL`-branch); not exhaustion; not survival-bias (the verify-and-discard + hash-only inversions surfaced honestly and failed for disputes).
- **Overall: PROCEED** — the **"standard attachment pattern (a Postgres record + a pluggable content-addressed blob service), the record-is-truth-blob-is-attachment split, the free snapshot-reuse, and the proof-as-settlement's-FP-d-auditability-substrate"** architecture is the headline for Critique, with the Telegram `getFile` cap as its one capture constraint.
