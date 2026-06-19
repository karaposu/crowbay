# Sensemaking — Proof Capture + Storage

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/_branch.md` (with `surfacing.md`'s 35 elements + 6 pivots; the `_branch` declared a **Synthesis Trigger** — inherited commitments are re-tested below). Codebase grounded against `src/db/models/jump.py`, `src/config.py`, `src/db/engine.py`, `src/db/models/task.py`, `src/schemas/clarifier.py`.

---

## SV1 — Baseline Understanding

Proof capture + storage persists the Jumper's uploaded recording (today dropped) plus a snapshot of the task's expected outcome (the clarifier's slots), linked to the jump, on PostgreSQL. The deep-dive = specify the capture, the storage, the snapshot, and the Postgres backend.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C1** — the recording is **DROPPED today** (verified: `PROOF_UPLOAD_ENABLED: bool = False`, "Proof uploads stay stubbed until the verification component lands") — capture is unbuilt; this concept closes that gap.
- **C2** — the **`Jump` model already has the proof lifecycle state** (`SUBMITTED = "proof uploaded, awaiting verification"` + `submitted_at`, `resolved_at`) but **stores NO proof content** — the proof record FKs to the `Jump`; the linkage target exists, the content doesn't.
- **C3** — the project is **SQLite today**, but **`src/db/engine.py` already branches on `DATABASE_URL`** (`_is_sqlite`) — so "Postgres from the beginning" is a **URL swap**; the engine abstraction exists.
- **C4** — the **`Task` already stores the clarifier's consensus snapshot** (`task.py`: "the consensus snapshot's approved run at launch") — the proof's expected-outcome is reachable via `Jump → Task`.
- **C5** — the recording is **large** (a video, MBs); the user wants Postgres "for storage" — a blob in a relational row is the tension.
- **C6** — the existing **`user_proofs` / `proof_types` schema is identity-KYC**, NOT task-completion evidence — distinct; don't conflate.
- **C7** — the proof is the **EVIDENCE behind the `Jump`'s verified/rejected verdict** (consumed by the verification component; reviewed in disputes).

**Key Insights**
- **KI1** — **The Proof RECORD belongs in Postgres; the recording BYTES are a separate decision.** The record (jump FK, the expected-outcome reference, a content-hash, captured_at) is relational and a clean Postgres fit; the bytes are a blob whose *location* is resolved by a **`storage_backend` + `locator` INDIRECTION** so the location is deferrable and swappable.
- **KI2** — **"PostgreSQL from the beginning" = Postgres is the durable system of record** for the proof (the engine already branches on `DATABASE_URL`, so the swap is a URL change; `jsonb` for the snapshot + FK-integrity for the linkage are real Postgres wins). The named object-storage graduation becomes a **backend swap with zero model change** (via the locator indirection) — honoring the stance *and* the graduation at once.
- **KI3** — **The expected-outcome snapshot REUSES the Task's existing consensus snapshot by reference** (via `Jump → Task`), not a per-Jump duplicate — because the task's clarifier-approved slots are frozen at launch and the Jump is against that task. (A per-Jump copy is needed *only if* tasks become editable post-launch.)
- **KI4** — **Capture must DOWNLOAD the bytes from Telegram at submit**, not keep the `file_id` — because the `file_id` is transient (it can expire/change; the bot `getFile` caps ~20MB). The `file_id` is the transport; the durable store is where the proof lives.
- **KI5** — **The proof RESOLVES part of settlement's FP-d.** It doesn't make a verdict *reliable*, but it makes every verdict **auditable and disputable** (replay the recording against the expected outcome) — the substrate the dispute path (settlement's compensating-entry) and the eventual auto-release-reliability measurement (the false-verified rate) both need.
- **KI6** — **Evidence is write-once + retained-until-dispute-closes** (coupling to settlement's two-phase-hold-window ≥ dispute-window), with **GDPR-erasure erasing the bytes while keeping the metadata + hash** (the audit trail "a proof existed" survives erasure).

**Structural Points**
- **SP1** — the **Proof model**: `jump_id` (FK) · `expected_outcome_ref` (→ the Task consensus snapshot) · `recording_locator` + `storage_backend` · `content_hash` · `captured_at`; **immutable**.
- **SP2** — sub-systems: the **capture** (enable the stubbed upload, intercept the Telegram video, download the bytes) · the **blob store** (the indirection: bytea / file_id / object-store) · the **Proof record** (Postgres) · the **retention/erasure policy**.
- **SP3** — the **backend swap**: the engine already branches on `DATABASE_URL` → set a `postgres://` URL; the blob locator indirection → flip `storage_backend` for the object-storage graduation.

**Foundational Principles**
- **FP1** — house style: config knobs, the existing engine/`DATABASE_URL` abstraction, migrations.
- **FP2** — evidence-integrity: write-once, content-hashed, retained-until-dispute.
- **FP3** — defer-the-blob-location: the indirection makes the bytea-vs-object-store decision a backend swap, not a re-model.

**Meaning-Nodes**
- **MN1** the Proof = the auditable evidence record · **MN2** the blob-location indirection · **MN3** the expected-outcome = the reused Task snapshot · **MN4** capture = download-from-Telegram.

*Meta-Inspection after SV2 — H4 (concept names): "the Proof record vs the blob," "the locator indirection," "reuse the Task snapshot," "download-at-capture," "auditable-not-reliable" are grounded structural distinctions (the engine's `DATABASE_URL` branch; the Jump's SUBMITTED state; the Task consensus snapshot — all in code). H5 (motivating examples): the sketch's "store the file + the snapshot" is the launch surface; the deep-dive must split the record (Postgres) from the blob (indirection) and reuse the snapshot.*

### SV2 — Anchor-Informed Understanding
Proof capture + storage is the **evidence layer** beneath the verification verdict. The Proof **record** (jump FK, the expected-outcome reference, a content-hash, captured_at) lives in **Postgres** (a clean swap — the engine already branches on `DATABASE_URL`); the recording **bytes** live behind a **`storage_backend` + `locator` indirection** so "Postgres from the beginning" is honored and the object-storage graduation is a backend swap. Capture **downloads the bytes from Telegram** (the `file_id` is transient). The expected-outcome **reuses the Task's consensus snapshot** (not a duplicate). The proof makes verdicts **auditable/disputable** (resolving part of settlement's FP-d). It is **distinct from `user_proofs`** (identity-KYC).

---

## Phase 2 — Perspective Checking

- **Technical** — the engine branches on `DATABASE_URL` (a clean Postgres swap); the Proof table (`jump_id` FK, `jsonb` for/towards the snapshot, `recording_locator` + `storage_backend`, `content_hash`); capture downloads the Telegram video (Bot API `getFile`, ~20MB cap). *New anchor: the swap is cheap; the `getFile` ~20MB cap is a real capture constraint for long recordings → may need a local Bot API server / MTProto, OR cap the recording length.*
- **Human/User** — the Jumper uploads a recording; it is now retained (today dropped); the Launcher/operator reviews it in a dispute. *New anchor: the proof is invisible until a dispute, then it is the adjudication substrate — its value is latent until contested.*
- **Strategic** — build it once and it unblocks the verification loop (which settlement's auto-release depends on) AND the dispute path. *New anchor: phase-staged — launch: a Postgres record + download-the-bytes + the indirection; graduate: object storage when volume/compliance bites (a backend swap).*
- **Risk/Failure** — the recording is lost (today's state); the `file_id` expires before download (download-at-capture closes that window); the blob bloats Postgres backups (the indirection + the object-store graduation bound it); GDPR-erasure vs evidence-retention. *New anchor: download-at-capture closes the loss window; the indirection bounds the bloat; erase-bytes-keep-metadata reconciles GDPR with the audit trail.*
- **Resource/Feasibility** — the Proof table + the capture handler + the download are a known build; the engine swap is config; object storage is the graduation. *New anchor: buildable; the heaviest part is capture+download (Telegram file handling + the `getFile` cap).*
- **Ethical/Systemic** — the recording is **personal data** (a screen recording of the Jumper's actions); access-control + retention + erasure are privacy obligations. *New anchor: access-controlled (operator/dispute only), retained-until-dispute, erasable.*
- **Definitional/Internal-Consistency** — the task-completion **Proof is DISTINCT from `user_proofs`** (identity-KYC); the expected-outcome **REUSES the Task consensus snapshot**; the engine's `DATABASE_URL` branch makes the Postgres swap consistent with the existing abstraction. *(Consistent; grounded in code.)*
- **Definitional/Frame-exit Completeness** — gating fires (inherited multi-value terms; **"proof"** + **"snapshot"** each used at ≥2 values). **Existence enumeration of "proof":** (a) the **task-completion recording** (this concept); (b) the existing **`user_proofs`** (identity-KYC); (c) the verification component's **verdict** (the judgment). **Role:** the rail owns (a); (b) is a separate pre-existing identity table; (c) is the downstream consumer. **"snapshot":** (a) the **Task consensus snapshot** (clarifier-approved slots — REUSED by reference); (b) a per-Jump **proof snapshot** (only if tasks become editable). **Verdict:** distinct — this concept owns the recording + references the Task snapshot; `user_proofs`, the verdict, and the clarifier are separate. *(Frame-exit catch: "proof" + "snapshot" overloaded.)*
- **Phase/Calibration-State** (required — the storage is explicitly phase-staged) — launch: a Postgres record + download-the-bytes + the indirection (bytea or a local store); graduate: object storage (volume/compliance). *New anchor: phase-staged via the locator indirection — the graduation is a backend swap, not a re-model.*

*Meta-Inspection after SV3 — H1 (candidate set): the blob-location forms are **staged via the indirection** (launch store → object-store), not co-equal. H2 (frame): in = capture + the Proof record + the blob indirection + retention; out = the verification logic, the clarifier, `user_proofs`. H3: "proof capture + storage" is accurately named. H7: phase-staged handled.*

### SV3 — Multi-Perspective Understanding
Proof capture + storage resolves into **(capture[download-from-Telegram] + the Proof record[Postgres] + the blob-location indirection + retention/erasure)**, where the load-bearing resolutions are: (1) **the record is Postgres, the bytes are an indirection** (`storage_backend` + `locator`) so "Postgres from the beginning" holds and the object-store graduation is a backend swap; (2) **the expected-outcome reuses the Task consensus snapshot** by reference; (3) **capture downloads the bytes** (the `file_id` is transient); (4) the proof makes verdicts **auditable/disputable** (resolving part of settlement's FP-d). The Proof is **distinct from `user_proofs`** (identity-KYC).

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 (the load-bearing axis) — what does "use PostgreSQL from the beginning" mean for a video blob?
**Strongest counter-interpretation:** the literal reading — store the recording bytes IN Postgres (`bytea`/large-object) from day one, deferring object storage.
**Why the indirection wins (structural):** a screen recording is MBs–tens-of-MBs; `bytea` in a relational row brings TOAST + backup-bloat + memory pressure, and the user *also* named "managed object storage" as the graduation — so they don't intend Postgres to be the permanent filesystem. The faithful resolution honors both: **the Proof RECORD is in Postgres (the system of record — and a clean swap, since the engine already branches on `DATABASE_URL`), and the recording BYTES sit behind a `storage_backend` + `locator` indirection.** "Postgres from the beginning" is satisfied (the record + the launch bytes via the indirection), and the object-storage graduation is a backend swap with zero model change.
**Confidence:** HIGH for the indirection (it makes the blob-location *deferrable*). **Resolution:** **the Proof record in Postgres + a blob-location indirection.** **What's fixed:** the model is the same whether the bytes are `bytea` / a `file_id` / an S3 key. **What's no longer allowed:** a hard, model-baked blob-in-Postgres-vs-object-store decision at launch. **OPEN (for the critique):** the *exact* launch blob location (`bytea`-in-Postgres for short start-small recordings vs a local/object store) — the indirection defers it, but the recommendation leans to *download-the-bytes + store via the indirection*, with `bytea` acceptable only for small recordings.

### Ambiguity 2 (re-test the consent snapshot) — is the proof's expected-outcome the clarifier's consent snapshot, or a separate capture?
**Strongest counter-interpretation:** snapshot the slots per-Jump at submit (a fresh point-in-time copy on the Proof row).
**Why reuse-by-reference wins (structural):** the **`Task` already stores the clarifier's consensus snapshot** (the approved slots, frozen at launch), and a Jump is *against that task* — the expected outcome the Jumper was judged against IS the task's approved slots, reachable via `Jump → Task`. Duplicating it on the Proof row would store the same bytes twice and risk divergence. The card-resolution-fold-in finding already froze the consent snapshot at approval, so it is stable.
**Confidence:** HIGH. **Resolution:** **the expected-outcome REUSES the Task consensus snapshot by reference (via `Jump → Task`), not a duplicate.** **Caveat / what depends on this:** *if tasks become editable post-launch*, the Proof must snapshot the slots at submit-time (a per-Jump copy) to preserve point-in-time immutability — flagged.

### Ambiguity 3 — the capture mechanism for the dropped recording?
**Strongest counter-interpretation:** keep the Telegram `file_id` as the stored pointer (Telegram is a free blob store).
**Why download-the-bytes wins (structural):** a `file_id` is a pointer to *someone else's* store — it can expire/change, the file can be deleted, and the bot `getFile` caps ~20MB. Evidence that may need to survive a dispute weeks later cannot depend on a transient external reference. So capture must **download the bytes at submit** into the durable store; the `file_id` is only the transport.
**Confidence:** HIGH. **Resolution:** **enable the stubbed proof-upload (`PROOF_UPLOAD_ENABLED`); intercept the Telegram video at submit; DOWNLOAD the bytes; write the Proof record.** **OPEN:** the `getFile` ~20MB cap for long recordings (a local Bot API server / MTProto, or a recording-length cap).

### Ambiguity 4 (load-bearing concept test) — is the task-completion Proof the same as `user_proofs`?
**No.** `user_proofs` (with `proof_types`) is **identity-KYC** (verifying the *user*); the task-completion proof is **evidence of a Jump's work** (a recording + the expected outcome), linked to a `Jump`. Different subject, different lifecycle, different table. **Confidence:** HIGH. **Resolution:** a **new Proof/Submission table distinct from `user_proofs`.**

### Ambiguity 5 (re-test settlement FP-d) — does proof-storage resolve the verdict-trustworthiness open question?
**Partially.** Settlement's FP-d worried that the verdict (`Jump.status` verified/rejected) is trusted-but-unverifiable, gating safe auto-release. Proof-storage doesn't make a verdict *reliable*, but it makes every verdict **auditable and disputable** — you can replay the recording against the expected outcome. That is exactly the substrate FP-d's dispute path (settlement's compensating-entry) and the eventual **false-verified-rate measurement** (which needs retained proofs to re-judge) require.
**Confidence:** HIGH. **Resolution:** **proof-storage is the auditability substrate that partially resolves FP-d — it enables dispute + reliability-measurement, not verdict-reliability itself.**

### Ambiguity 6 — retention vs erasure?
**Counter:** keep evidence forever (maximal disputability).
**Structural:** the recording is personal data → GDPR right-to-erasure applies, in tension with evidence-immutability. Resolution: **retain until the dispute window closes** (coupling to settlement's two-phase-hold-window ≥ dispute-window) at minimum, longer for compliance; on erasure (window-expiry or legal request), **erase the recording bytes while keeping the Proof metadata + content-hash** — the audit trail "a proof existed, hash H" survives erasure.
**Confidence:** MED-HIGH. **Resolution:** as stated.

### SV4 — Clarified Understanding
Proof capture + storage = capture (download-from-Telegram) + the Proof record (Postgres: jump FK, expected-outcome-ref → the Task consensus snapshot, recording locator + storage_backend, content-hash, captured_at, immutable) + the blob-location indirection + retention/erasure. "Postgres from the beginning" = Postgres-the-record (a clean `DATABASE_URL` swap) + the launch bytes via the indirection; the object-store graduation is a backend swap. The expected-outcome **reuses** the Task snapshot. The proof makes verdicts **auditable/disputable** (partially resolves settlement FP-d). Distinct from `user_proofs`. Retain-until-dispute + erase-bytes-keep-metadata.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** the Proof record in Postgres (jump FK · expected-outcome-ref → the Task consensus snapshot · recording_locator + storage_backend · content_hash · captured_at · immutable) · the blob-location **indirection** (bytea / file_id / object-store — swappable) · "Postgres from the beginning" = Postgres-the-system-of-record (the engine already branches on `DATABASE_URL`; `jsonb` + FK-integrity are the wins) · **download-the-bytes at capture** (the `file_id` is transient) · **REUSE the Task consensus snapshot by reference** · the Proof is **DISTINCT from `user_proofs`** · retained-until-dispute + **erase-bytes-keep-metadata** (GDPR) · the proof makes verdicts **auditable/disputable** (partially resolves settlement FP-d) · the object-storage graduation = a backend swap.

**Eliminated:** the simpler-Telegram-channel-only-no-storage (user rejected) · duplicating the Task snapshot per-Jump (reuse by reference) · depending on the `file_id` as durable storage · conflating with `user_proofs` · a hard model-baked blob-in-Postgres-vs-object-store decision at launch (the indirection defers it).

**Open:** the exact **launch blob location** (`bytea`-in-Postgres for short recordings vs a local/object store — the critique weighs the `bytea`-size concern) · the **`getFile` ~20MB cap** for long recordings (a local Bot API server / MTProto / a length cap) · the **retention window value** (couples to the dispute window) · whether **tasks can be edited post-launch** (forces a per-Jump snapshot copy).

### SV5 — Constrained Understanding
The solution space is **capture(download) + a Postgres Proof record + a blob-location indirection + retention/erasure**, with the expected-outcome reused-by-reference from the Task snapshot, the proof as the audit substrate for verdicts, distinct from `user_proofs`. Open: the launch blob location, the getFile cap, the retention window, task-editability.

---

## Phase 5 — Conceptual Stabilization

**Accommodation check:** converged — splitting the Proof record (Postgres) from the blob (indirection) resolved the "Postgres for a video blob" tension cleanly; the consensus snapshot reuse fell out of the existing Task model; the FP-d partial-resolution and the user_proofs distinction grounded in code. No thrash.

### SV6 — Stabilized Model

**Proof capture + storage is the evidence layer beneath the verification verdict.** It captures the Jumper's uploaded recording — today *dropped* (proof-upload is stubbed: `PROOF_UPLOAD_ENABLED = False`) — by intercepting the Telegram video at submit and **downloading its bytes**, so the proof does not depend on the transient Telegram `file_id`. It pairs that recording with the **expected outcome**, which it **reuses by reference** from the Task's existing clarifier **consensus snapshot** (the approved slots, frozen at launch, reachable via `Jump → Task`) rather than duplicating it. The record of all this is a new **Proof row in PostgreSQL**, linked to the existing `Jump` by foreign key, carrying a content-hash, a `captured_at`, and the expected-outcome reference — **write-once**.

**"PostgreSQL from the beginning" resolves cleanly** because the project's engine already branches on `DATABASE_URL` (the swap is a URL change; `jsonb` snapshots and foreign-key integrity are real wins over the current SQLite). The one load-bearing nuance is **where the recording bytes live**: a video blob is a poor fit for a relational row, so the Proof row carries a **`storage_backend` + `locator` indirection** — at launch the bytes sit in the simplest durable store the stance allows, and the user's named **managed-object-storage graduation becomes a backend swap with zero model change**. The proof is **retained until the dispute window closes** (coupling to settlement's two-phase-hold-window ≥ dispute-window), and **GDPR erasure erases the bytes while keeping the metadata + hash** — the audit trail survives erasure.

Critically, this layer **resolves part of settlement's FP-d** (the verdict-trustworthiness open question): it does not make a verdict *reliable*, but it makes every verdict **auditable and disputable** — replay the recording against the expected outcome — which is exactly the substrate the dispute path (settlement's compensating-entry) and the eventual false-verified-rate measurement both need. And the task-completion Proof is **distinct from the existing `user_proofs`** (identity-KYC).

**How SV6 differs from SV1:** SV1 read it as "store the file + the snapshot on Postgres." SV6 **splits the Proof record (Postgres, a clean `DATABASE_URL` swap) from the recording bytes (a `storage_backend` + `locator` indirection)** — so "Postgres from the beginning" holds *and* the object-storage graduation is a backend swap; **reuses the Task consensus snapshot** rather than duplicating it; insists capture **downloads the bytes** (the `file_id` is transient); recognizes the proof as the **auditability substrate that partially resolves settlement's FP-d**; and distinguishes it from the identity-KYC `user_proofs`.

**Inherited Commitments re-test (for CONCLUDE):**
- **the clarifier consensus/consent snapshot** (card-resolution-fold-in): RE-TESTED — **confirmed, REUSE-by-reference** — the proof references the Task's existing consensus snapshot via `Jump → Task`; not duplicated. A per-Jump copy is needed *only if* tasks become editable post-launch.
- **settlement FP-d (verdict-trustworthiness)** (settlement finding): RE-TESTED — **partially resolved** — proof-storage makes verdicts auditable/disputable (the substrate FP-d's dispute path + reliability-measurement need), not verdict-reliable.
- **the settled frame / maturity-staging** (launch finding): RE-TESTED — **confirmed, frame-revised** — the user's Postgres-from-the-beginning overrides the simpler-Telegram path; the object-storage graduation is preserved as a backend swap (the locator indirection).

**Open (flagged):** the exact launch blob location (`bytea` vs a local/object store); the `getFile` ~20MB cap for long recordings; the retention-window value; whether tasks can be edited post-launch (forces a per-Jump snapshot copy).

---

## Telemetry

- **SV delta (SV1→SV6):** large — "store the file + the snapshot on Postgres" → "an evidence layer that **splits the Postgres Proof record from a blob-location indirection**, **reuses the Task snapshot**, **downloads the bytes**, and is the **auditability substrate** for verdicts."
- **Perspective saturation:** Technical (the `DATABASE_URL` branch + the `getFile` cap), Definitional (the Proof-vs-`user_proofs` distinction; the snapshot reuse), and Risk (the `file_id` transience; GDPR-vs-evidence) produced the load-bearing anchors; Frame-exit caught the overloaded "proof"/"snapshot." Approaching saturation.
- **Ambiguity resolution ratio:** 6 collapsed (5 HIGH, 1 MED-HIGH); 4 OPEN (launch blob location, the getFile cap, the retention window, task-editability). Plus 3 inherited commitments re-tested (1 confirmed-reuse, 1 partially-resolved, 1 confirmed-frame-revised).
- **Anchor diversity:** all five types across nine perspectives.
- **Failure modes watched:** Status-quo (n/a) · Premature-stabilization (the storage-architecture axis tested against the literal blob-in-Postgres reading and resolved to the indirection on structural grounds — the bytea-size + the user's own object-store graduation) · Anchor-dominance (the indirection is load-bearing, but the snapshot-reuse, the download-at-capture, and the FP-d-auditability are independent pillars) · Perspective-blindness (Frame-exit caught the overloaded "proof"; Definitional caught the user_proofs distinction) · Clean-resolution (Ambiguity 1 kept the exact launch blob location OPEN, not forced) · Self-reference (n/a).
- **Verdict: PROCEED** to Decomposition (the capture/download, the Proof record, the blob-location indirection, the snapshot-reference, the retention/erasure — as buildable pieces).
