# Routelister — Proof Uploading: Onward Route-Field

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_19-58__proof-uploading-design/` (this inquiry's artifacts). goal: "the onward route-field for building the Proof Uploading component — a DATA-MINIMIZATION extraction pipe over the seeded schema: consent + upload ID+selfie → durable+encrypted blob → operator extracts (fields = attributes.py FIELD_*) via the write-service → VerificationData → delete the raw proof at a retention window. Ship blob+upload+write-service BEFORE S3; the review UI lands WITH S3. The PII floor stays a GATE. OPEN: the GDPR-vs-AML retention period (legal). Serve: build-order/what-ships-before-S3 + the legal-OPEN + reuse-the-seeded-schema."

---

## Map Header

- **Run mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 8 routes · **Excluded:** 1
- **High-priority:** 5 (the ship-before-S3 trio R1/R2/R3 + the floor R5 + the legal-OPEN R6)
- **At-a-glance:** the **ship-before-S3 set is R1 (blob) → R2 (upload) → R3 (write-service)** — all S3-independent, buildable now. **R4 (review UI) is the only S3-gated piece.** Two gates before real IDs upload: **R5 (the PII floor)** and **R6 (the legal retention determination — yours/legal)**.

---

## Route Index

| # | Direction | grain | kind | engagement | Priority | Ships |
|---|---|---|---|---|---|---|
| R1 | the durable encryptable blob layer (light) | project | teleological | DEVELOP | **HIGH** | before S3 |
| R2 | the upload flow (bot + gateway, app-level) | project | teleological | DEVELOP | **HIGH** | before S3 |
| R3 | the extraction-WRITE service | project | teleological | DEVELOP | **HIGH** | before S3 (no-fork) |
| R4 | the cockpit review UI (queue + form) | project | teleological | DEVELOP | MED | with S3 |
| R5 | the PII/KYC floor (the gate) | project | epistemic | CONSOLIDATE | **HIGH** | gates real IDs |
| R6 | the retention-period legal determination | project | epistemic | PURSUE-SEED | **HIGH** | gates real IDs [USER/legal] |
| R7 | the re-verification / expiry flow | project | teleological | INVESTIGATE-FRONTIER | LOW | post-MVP |
| R8 | the AI-extraction graduation | project | teleological | INVESTIGATE-FRONTIER | LOW | post-MVP |

---

## Per-Route Records

### R1 — the durable encryptable blob layer (light)  ·  **ships before S3 · foundational**
- **Goal:** durable + encryptable storage for attribute-proof bytes · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** extend `blobstore` to store `UserProof` bytes durably + **encrypted-at-rest** (a parallel blob table, like `ProofBlob`), with `blobstore.delete` as the retention-erasure primitive. NOT the gateway cache (it's delivery, not storage); NOT `UserProof.file_path` on a volume.
- **WHY:** critique E3 correction — any retention window > immediate needs durable+encryptable storage; the gateway file is a delivery cache (deletes on its own schedule). The blob layer + `delete` + `UserProof.expires_at` is the right mechanism.
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** full
  - · "keep the generalization LIGHT" (bc the db-access over-engineering lesson — a parallel blob table beats a full `ProofBlob` rename)
  - · "encryption-at-rest belongs HERE" (bc the byte store is where KYC images live during the window)
  - **Meaning-gaps:**
    - shared `Blob` vs a parallel `UserProofBlob` table — low — build-time; lean parallel
    - the encryption mechanism (column-level vs envelope) — mid — a real crypto choice; resolve with R5
- **Depth-link:** none

### R2 — the upload flow (bot + gateway, app-level)  ·  **ships before S3**
- **Goal:** a user uploads ID+selfie → `UserProof` + stored bytes · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** a Telegram bot flow reusing the R4 file-reference pattern (selfie_video >20MB uses the **gateway** for delivery) → write a `UserProof` (proof_type validated against the seeded ProofTypes, status=uploaded, file_hash, blob locator); **app-level** (per Jumper, not task-scoped); **consent gate FIRST** (the user consents to ID processing before upload).
- **WHY:** the ingest half; reuses the proven R4 pattern + the gateway; the seeded ProofTypes (ID photo ≤10MB / selfie ≤50MB) define the validation.
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** full
  - · "consent BEFORE the upload" (bc KYC legal must — E7; the consent UI is the floor's upload-time face)
  - · "reuse the R4 bot→backend + gateway pattern" (bc selfie_video >20MB needs the gateway; don't rebuild)
- **Depth-link:** the R4 proof-capture work (the pattern to mirror)

### R3 — the extraction-WRITE service  ·  **ships before S3 · the no-fork load-bearing reuse**
- **Goal:** turn an operator's typed attributes into verified state · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** a service `(user_proof, typed_attributes) → writes VerificationData + flips UserVerification.verified (per the seeded requirement logic) + records VerificationProofUsage + VerificationHistory`. **The attribute fields ARE `attributes.py`'s FIELD_* constants** (import them) → field_name mismatch IMPOSSIBLE.
- **WHY:** critique E5 split — build the WRITE logic NOW (callable via a thin operator endpoint/CLI, S3-independent); the cockpit UI (R4) reuses this SAME service → unblocks Proof Uploading WITHOUT forking the cockpit. E6: the FIELD_* binding kills the silent-matching-mismatch.
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** full
  - · "import `attributes.py`'s FIELD_* constants as the form/service field set" (bc matching 'fails silently' on a mismatched field_name — anchor-confirmed)
  - · "the cockpit UI (R4) calls THIS, doesn't reimplement it" (bc the no-fork insight — write logic built once)
  - · "drive the field set from the proof's `extraction_capabilities`" (bc the schema already names what each proof yields)
  - **Meaning-gaps:**
    - the thin operator endpoint shape (API vs CLI vs a minimal admin call) — mid — needs to be operator-usable before the cockpit UI exists
- **Depth-link:** none

### R4 — the cockpit review UI (queue + form)  ·  **with S3**
- **Goal:** the operator reviews proofs in the cockpit · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP · **Priority:** MED · **Confidence:** MED
- **Movement:** a SECOND QUEUE in the S3 cockpit (list pending `UserProof`/`UserVerification`, gated by `OPERATOR_USER_IDS`) + the guided extraction form (view proof → type attributes → call R3's write-service).
- **WHY:** sensemaking — one cockpit, two queues, two review forms (the queue/shell/auth unify with task-review; the form differs). **Gated on S3** (the hard mount dependency).
- **Guidance Mode:** compact · "mounts on S3; the only S3-gated piece" (bc P3/P4 from decomposition need the cockpit shell) · "the form CALLS R3 (the write-service)" (bc no-fork)
- **Depth-link:** the launchable-MVP roadmap S3 (`2026-06-19_13-19__launchable-mvp-next-10-steps`) — the cockpit this mounts on

### R5 — the PII/KYC floor (the gate)  ·  **gates real IDs**
- **Goal:** make handling real IDs safe enough to launch · **grain:** project-space · **kind:** epistemic · **engagement-type:** CONSOLIDATE · **Priority:** HIGH · **Confidence:** MED
- **Movement:** gather the irreversibility/PII safeguards into ONE pre-real-ID gate — consent-at-upload (R2) + encryption-at-rest (R1) + the retention-delete policy (`blobstore.delete` at `UserProof.expires_at`) + operator-access scoping (`OPERATOR_USER_IDS` + audit via `VerificationHistory`).
- **WHY:** critique E4 — the floor is LIGHTER (data-minimization removes indefinite ID storage) but **NOT near-zero; it stays a GATE.** The schema already supports it (`expires_at`, `delete`).
- **Guidance Mode:** compact · "data-minimization = retain-encrypted-for-a-window-THEN-delete, not store-nothing" (bc critique reined in the over-rotation) · "this is a GATE before the first real ID, not polish"
- **Depth-link:** none

### R6 — the retention-period legal determination  ·  **the OPEN [USER/legal]**
- **Goal:** decide how long proofs are retained · **grain:** project-space · **kind:** epistemic · **engagement-type:** PURSUE-SEED · **Priority:** HIGH · **Confidence:** MED
- **Movement:** resolve the **GDPR-minimization (delete ASAP) vs AML/KYC-retention (retain for a regulated period, possibly years)** tension for Crowdjump's jurisdiction(s) → set the retention window (the `expires_at` default).
- **WHY:** critique's load-bearing OPEN — retention timing is a LEGAL determination, NOT an engineering default; it gates the first real ID upload. **The user/legal decides; routelister lists it.**
- **Guidance Mode:** compact · "this is a legal call, not an engineering one" (bc the GDPR-vs-AML tension is jurisdictional) · "it sets the `expires_at` default for R1/R5"
- **Depth-link:** none

### R7 — the re-verification / expiry flow  ·  **post-MVP**
- **Goal:** re-verify when a verification expires · **grain:** project-space · **kind:** teleological · **engagement-type:** INVESTIGATE-FRONTIER · **Priority:** LOW · **Confidence:** MED
- **Movement:** a re-upload flow when `UserVerification` expires (location 365d, identity 730d — seeded).
- **WHY:** innovation E8 DEFERRED — the schema anticipates expiry; the flow is post-MVP.
- **Guidance Mode:** compact · "post-MVP; the schema's expires_at anticipates it"
- **Depth-link:** none

### R8 — the AI-extraction graduation  ·  **post-MVP**
- **Goal:** automate extraction · **grain:** project-space · **kind:** teleological · **engagement-type:** INVESTIGATE-FRONTIER · **Priority:** LOW · **Confidence:** MED
- **Movement:** the AI extractor fills `UserProof.extracted_data` (operator confirms); the delete-after pipe holds (AI = a faster extractor in the same pipe).
- **WHY:** innovation extrapolation — manual extraction is the seed of the AI graduation; `extraction_capabilities` is literally the AI's target schema; lands in the cockpit's 2nd queue (AI-pre-screen).
- **Guidance Mode:** compact · "the manual write-service (R3) is the seam the AI later fills" (bc forward-compatible)
- **Depth-link:** none

---

## Excluded (candidate-concepts considered + rejected, with reasons)

- **Re-plumbing email/phone verification into the pipeline** — **Excluded:** the design explicitly leaves email/phone as-is (they verify into the `User` model, outside the pipeline; they work). Engaging it does NOT advance the Proof Uploading goal (MQ4 exclusion). Re-enters only if a unified verification surface is later wanted.

---

## Telemetry

- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 8 · **routes by kind:** teleological 5 (R1–R4, R7, R8 — wait: R1–R4 + R7 + R8 = 6), epistemic 2 (R5 CONSOLIDATE, R6 PURSUE-SEED) · **high-priority:** 5
- **Individuations made:** 8 · **uncertain-individuations:** 1 (the field_name-FIELD_* binding — folded into R3 as guidance + a guard, NOT split into its own route, since it's how-to-build R3 not a distinct direction) · **stale entries:** 0 (fresh)
- **Convergence:** reached — the 5 pieces + the legal-OPEN + the 2 post-MVP frontiers enumerated; the ship-before-S3 set (R1/R2/R3) + the S3-gated piece (R4) + the 2 gates (R5/R6) all surfaced; a re-sweep yields no new identities.
- **Frontier flags:** 2 (R7 re-verification, R8 AI-extraction — both post-MVP, listed-not-entered)
- **LAYER 1 checked:** Over-merge (no — leaned to split: R3 write-service ≠ R4 review-UI [the no-fork split]; R5 floor ≠ R6 legal-determination) · Under-coverage (no — all 5 pieces + the OPEN + the frontiers) · Wrong-grain (no — identities not manifestations) · Goal-loss (no — every route typed against the build-Proof-Uploading goal, ship-before-S3 tagged) · Type-misassignment (no — verified) · Index-drift (n/a — fresh)
- **LAYER 2 checked:** Selection-creep (no — R6 left to USER/legal; priorities attributive) · Process-coupling (no — routes engage concepts, not the traverse loop) · Description-collapse (no — prescriptive) · Manifestation-dump (no — compact)
- **Self-assessment: PROCEED** — the onward route-field is enumerated, typed, grounded; the **ship-before-S3 trio (R1 blob → R2 upload → R3 write-service)** is the immediate buildable field; R4 (UI) is the only S3-gated piece; R5 (floor) + R6 (the legal retention determination) are the two gates before real IDs.
