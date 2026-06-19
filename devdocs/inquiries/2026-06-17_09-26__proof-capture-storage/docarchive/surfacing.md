# Surfacing — Proof Capture + Storage

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/_branch.md`

Purpose (from `_branch.md` Goal): surface the design elements of **proof capture + storage** (persist the uploaded recording [today dropped] + a point-in-time snapshot of the clarifier's cleaned-up slots, linked to the jump) across capture-mechanism / blob-storage-architecture / snapshot-record / jump-linkage / retention-compliance / integrity-immutability / postgres-backend / anchors / telegram-substrate, within the settled frame + the **PostgreSQL-from-the-beginning** stance; serving **evidence-integrity / dispute-resolution / compliance / point-in-time-immutability / ship-readiness**.

## Mode + Entry

- **Mode:** `possibility` (candidate design elements; grounded in the codebase + the clarifier/Jump/verification context + Postgres/Telegram facts). **Entry:** `signal-first`. **Territory:** `abstract-bounded` (the capture + persistence concept + the Postgres substrate + the user's stance + project anchors). Boundary-discovery **skipped**.
- **Relevance key:** `core` = load-bearing for the design spec · `sub` = a sub-piece · `side` = adjacent/deferrable · `umbrella` = a cross-cutting pivot.

---

## Traversal Trace

| # | Region | Item id | Relevance | Conf | Step note |
|---|---|---|---|---|---|
| 1 | R1 capture | `C-INTERCEPT` (intercept the uploaded recording before it's dropped — the bot's message handler) | core | HIGH | the gap this concept closes ("today it is dropped") |
| 2 | R1 capture | `C-FILE-ID` (the recording arrives as a Telegram video message → a Telegram `file_id`) | core | HIGH | the likely upload shape (the product is a Telegram bot) |
| 3 | R1 capture | `C-DOWNLOAD-VS-POINTER` (download the bytes from Telegram vs keep the `file_id` as the pointer) | umbrella | HIGH | **the capture half of the storage-architecture pivot** |
| 4 | R1 capture | `C-UPLOAD-PATH` (where/how the recording is uploaded today — the handler that currently drops it) | core | MED | **verify** in sensemaking; the capture point |
| 5 | R1 capture | `C-VALIDATE` (validate it is a recording — size, format, duration) | sub | MED | reject junk at capture |
| 6 | R2 blob-arch | `B-IN-POSTGRES-BYTEA` (store the blob as `bytea` in Postgres) | umbrella | HIGH | **the literal "use Postgres for storage" reading** |
| 7 | R2 blob-arch | `B-IN-POSTGRES-LARGEOBJECT` (Postgres large-object API for big blobs) | sub | MED | the big-blob variant of blob-in-Postgres |
| 8 | R2 blob-arch | `B-METADATA+FILEID` (Postgres holds metadata; the blob stays a Telegram `file_id` — Telegram IS the blob store) | umbrella | HIGH | **the leanest reading of "Postgres from the beginning"** (Postgres = the index; Telegram = the bytes) |
| 9 | R2 blob-arch | `B-METADATA+OBJECTSTORE` (Postgres metadata + the blob in S3/R2 — the managed graduation) | core | HIGH | the user's named "managed object storage" graduation |
| 10 | R2 blob-arch | `B-METADATA+FILESYSTEM` (Postgres metadata + the blob on local disk) | sub | LOW | a middle option; ops-heavy |
| 11 | R2 blob-arch | `B-SIZE-PROBLEM` (a video is MBs; `bytea`/rows have practical size + TOAST + backup-bloat concerns) | core | HIGH | **the tension the architecture axis turns on** |
| 12 | R3 snapshot | `S-CLARIFIER-SLOTS` (the snapshot = the clarifier's cleaned-up slots — the expected outcome) | core | HIGH | what the snapshot captures |
| 13 | R3 snapshot | `S-CONSENT-SNAPSHOT-REUSE` (reuse the clarifier's existing consent snapshot vs a separate proof snapshot) | umbrella | HIGH | **the inherited re-test** (card-resolution-fold-in's consent snapshot) |
| 14 | R3 snapshot | `S-POINT-IN-TIME` (frozen at task-time; a later slot-change doesn't alter it) | core | HIGH | the immutability motivation |
| 15 | R3 snapshot | `S-JSONB` (the slots stored as `jsonb` in Postgres) | sub | HIGH | a concrete Postgres win (queryable snapshot) |
| 16 | R4 linkage | `L-PROOF-MODEL` (a new Proof/Submission table: `jump_id`, recording-ref, snapshot, created_at, hash) | core | HIGH | the storage model's shape |
| 17 | R4 linkage | `L-JUMP-FK` (the proof FKs to the `Jump`) | core | HIGH | the linkage; an FK-integrity Postgres win |
| 18 | R4 linkage | `L-ONE-TO-MANY` (one proof per jump vs multiple recordings / resubmissions) | sub | MED | a resubmission can add a second proof |
| 19 | R5 retention | `RC-RETENTION` (how long — until the dispute window closes vs indefinite) | core | HIGH | couples to the two-phase-hold / dispute window (settlement) |
| 20 | R5 retention | `RC-ERASURE` (GDPR right-to-erasure / deletion on request) | sub | MED | a compliance need; tension with evidence-immutability |
| 21 | R5 retention | `RC-COMPLIANCE-GRAD` (managed object storage when volume/compliance needs it) | core | HIGH | the user's named graduation trigger |
| 22 | R5 retention | `RC-ACCESS-CONTROL` (who can view the recording — operator / dispute only) | sub | MED | privacy of the recording |
| 23 | R6 integrity | `I-IMMUTABLE` (the proof is write-once / append-only — evidence shouldn't change) | core | HIGH | evidence-integrity |
| 24 | R6 integrity | `I-HASH` (a content hash of the recording for tamper-evidence) | sub | MED | proves the stored file is the captured one |
| 25 | R6 integrity | `I-EVIDENCE-CHAIN` (the recording + the snapshot together = the verdict's evidence basis) | core | HIGH | **resolves part of settlement's FP-d** (the auditable evidence the verdict needs) |
| 26 | R7 postgres | `P-SQLITE-TO-POSTGRES` (the project uses SQLite today; the user wants Postgres from the beginning) | core | HIGH | **the backend shift** (verify SQLite-today in sensemaking) |
| 27 | R7 postgres | `P-BYTEA-LIMITS` (`bytea`/row size + TOAST + backup-bloat — why blob-in-Postgres is debated) | core | HIGH | the technical case behind B-SIZE-PROBLEM |
| 28 | R7 postgres | `P-POSTGRES-WHY` (jsonb snapshots, FK integrity, concurrency vs SQLite's single-writer — why Postgres earns it) | core | MED | the rationale for the stance (independent of the blob question) |
| 29 | R8 anchor | `A-JUMP-MODEL` (the `Jump` model — the linkage target; `VERIFIED/REJECTED` verified earlier) | core | HIGH | the FK target |
| 30 | R8 anchor | `A-RECORDING-DROPPED` (the recording is uploaded but dropped today — the gap) | core | MED | **verify** the drop point in sensemaking |
| 31 | R8 anchor | `A-CLARIFIER-SNAPSHOT` (the clarifier's consent snapshot / `effective_slots` — the snapshot source) | core | HIGH | the inherited snapshot source (card-resolution-fold-in) |
| 32 | R8 anchor | `A-VERIFICATION-CONSUMER` (the verification component consumes the proof — the downstream) | core | MED | who reads the proof (out of scope to build) |
| 33 | R9 telegram | `T-FILE-ID-AS-STORE` (Telegram stores the file + gives a `file_id` that re-downloads it — a *free* blob store) | umbrella | HIGH | why B-METADATA+FILEID is attractive (no blob infra) |
| 34 | R9 telegram | `T-FILE-ID-EXPIRY` (does the `file_id` persist? Telegram file references can change/expire; the file could be deleted) | core | HIGH | **the risk behind metadata+file_id** — a pointer to someone else's store |
| 35 | R9 telegram | `T-BOT-GETFILE-LIMIT` (the Bot API `getFile` download cap ~20MB — a real limit on download-the-blob) | core | MED | constrains B-IN-POSTGRES / B-METADATA+OBJECTSTORE (must download first) |

---

## State Summary

- **Territory echo:** proof capture + storage — the capture/intercept, the blob-storage architecture (in-Postgres vs metadata+pointer vs object-store), the expected-outcome snapshot, the jump linkage, retention/compliance, integrity/immutability, the Postgres backend, the anchors, the Telegram substrate; within the settled frame + the Postgres stance.
- **Purpose echo:** a deep proof-capture-storage design spec serving evidence-integrity / dispute-resolution / compliance / point-in-time-immutability / ship-readiness.

**Coverage map (per region · aggregate relevance):**
- R1 capture — confirmed · core + umbrella (download-vs-pointer is half the pivot)
- R2 blob-arch — confirmed · core-dominant + umbrella (**the storage-architecture pivot**)
- R3 snapshot — confirmed · core + umbrella (the consent-snapshot reuse re-test)
- R4 linkage — confirmed · core (the Proof model + the Jump FK)
- R5 retention — confirmed · core (retention/compliance + the graduation)
- R6 integrity — confirmed · core (immutability + the evidence-chain → settlement FP-d)
- R7 postgres — confirmed · core (the SQLite→Postgres shift + the bytea-limits tension)
- R8 anchors — confirmed · core (Jump, recording-dropped, clarifier-snapshot, verification)
- R9 telegram — confirmed · core + umbrella (file_id-as-a-free-store + its expiry risk + the getFile limit)

**Confirmed out-of-scope (relevant-but-bounded-out):** the verification LOGIC (how verified/rejected is produced from the proof — the verification component); the clarifier (which produces the slots — the snapshot SOURCE); the simpler Telegram-channel-only-no-storage path (rejected by the Postgres stance); re-deciding the launch stance.

**Concept-names list:** 35 items — 5 capture, 6 blob-arch, 4 snapshot, 3 linkage, 4 retention, 3 integrity, 3 postgres, 4 anchors, 3 telegram.

**Recency distribution:** all 35 are possibility-mode design elements / platform facts → `{source: none, value: null}`. `{all-regions: {no-mtime-count: 35, total-items: 35}}`.

**Frontier flags (the design pivots for sensemaking):**
- **The storage-architecture axis** (`B-IN-POSTGRES-BYTEA` vs `B-METADATA+FILEID` vs `B-METADATA+OBJECTSTORE`) — given the Postgres stance, where do the *bytes* live? The `B-SIZE-PROBLEM` + `P-BYTEA-LIMITS` (a video is MBs) push against blob-in-Postgres; `T-FILE-ID-AS-STORE` makes Telegram a free blob store, but `T-FILE-ID-EXPIRY` makes it an unreliable one. The likely resolution: **Postgres holds the metadata + snapshot + a pointer; the bytes live in a durable blob store (Telegram file_id at launch, object storage at graduation) — "Postgres from the beginning" = Postgres-as-the-index, not Postgres-as-the-filesystem.**
- **The consent-snapshot reuse** (`S-CONSENT-SNAPSHOT-REUSE`) — is the proof's expected-outcome snapshot the clarifier's existing consent snapshot, or a separate point-in-time proof-record? (the inherited re-test from card-resolution-fold-in.)
- **The proof = the verdict's evidence** (`I-EVIDENCE-CHAIN`) — the recording + the snapshot together are what makes a verdict auditable/disputable → **resolves part of settlement's FP-d** (the verdict-reliability open question).
- **The Telegram file_id reliability** (`T-FILE-ID-EXPIRY` + `T-BOT-GETFILE-LIMIT`) — a file_id is a free pointer but to someone else's store (it can change/expire; bot download caps ~20MB) — the risk that pushes toward downloading the bytes into a durable store.
- **Point-in-time immutability** (`S-POINT-IN-TIME` + `I-IMMUTABLE`) — the proof freezes what-was-expected + what-was-done; evidence is write-once.
- **Retention vs erasure** (`RC-RETENTION` + `RC-ERASURE`) — keep evidence until the dispute window closes (couples to settlement's two-phase-hold) vs a GDPR right-to-erasure — a real tension.

**Workspace-populated status:** `{populated: true, populated-at: 2026-06-17_09-3x, extent: 35 design elements across 9 regions, all tagged}`.

---

## Telemetry

- Mode: `possibility` · entry: `signal-first` · sub-phase fired: no
- Cycles: 9 (one per region) · items enumerated: 35 · tagged — core 23, sub 8, side 0, umbrella 4
- Convergence: territory swept at design-element granularity; no item filtered at uncertain-relevance; rejections: none at HIGH-confidence
- Workspace-overload trigger: not fired
- Failure modes checked: Missed-relevance · Surfaced-irrelevance · Over-coverage · Territory-mis-binding · Workspace-overload · Artifact-under-specification · Workspace-artifact-desync · Recency-Equates-Idleness · Recency-Bias-Filter — none fired
- `items_with_mtime`: 0 · `items_without_mtime`: 35
- **Self-assessment verdict: PROCEED**

## Frontier (open for downstream)

- The **storage-architecture axis** (blob-in-Postgres vs Postgres-metadata + a pointer [Telegram file_id → object storage]) — the load-bearing pivot; the video-blob size + the file_id-expiry risk likely resolve it to **Postgres-as-the-index + a durable blob store**.
- The **consent-snapshot reuse** (is the proof snapshot the clarifier's consent snapshot or a separate record) — the inherited re-test.
- The **proof-as-evidence chain** (recording + snapshot = the verdict's auditable basis) — resolving part of settlement's FP-d.
- The **Telegram file_id reliability** (free pointer but expiry/size-capped) + the **download-vs-pointer** capture decision.
- **Retention vs erasure** (keep-until-dispute-closes vs GDPR) + the **managed-object-storage graduation**.
- The anchors to verify (sensemaking): the recording-drop point (the bot handler); the `Jump` model fields; the clarifier consent-snapshot; SQLite-today.
