# Decomposition — Proof Uploading Design

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_19-58__proof-uploading-design/_branch.md` (+ prior `surfacing.md`, `sensemaking.md`)

**The whole (from SV6):** the Proof Uploading **runtime** over the seeded schema — a 3-piece data flow (upload → operator review queue → manual extraction) + a cross-cutting PII/KYC floor; the operator pieces mount on the S3 cockpit.

---

## 1. Coupling Map

**Elements:** BLOB (durable byte store) · UPLOAD (ingest) · REVIEW-QUEUE (the cockpit's verification queue) · EXTRACT-FORM (the guided manual-extraction write) · FLOOR (PII/KYC) · and the EXTERNAL dependency **COCKPIT(S3)**.

**Coupling:**
- A **linear data spine:** BLOB → UPLOAD → REVIEW-QUEUE → EXTRACT-FORM (bytes/rows flow through, one-way).
- **FLOOR is cross-cutting** — it wraps BLOB (encrypt bytes + retention/delete), EXTRACT-FORM (encrypt `field_value`), and REVIEW-QUEUE (operator-only access). Moderate, diffuse coupling.
- **COCKPIT(S3) is an external shared dependency** — REVIEW-QUEUE + EXTRACT-FORM *mount on it* (the 2nd queue + the review form). Strong one-way dependency (they need the shell/auth).

**The dominant structure:** a **storage→ingest→review→write spine**, wrapped by a cross-cutting floor, with the review half gated on the S3 cockpit. The cut points are the data-flow seams + the floor's cross-cut.

---

## 2. Boundaries (top-down) + 3. Validation (bottom-up)

**Boundaries:** BLOB | UPLOAD | REVIEW-QUEUE | EXTRACT-FORM | FLOOR.

**Bottom-up atom check:** BLOB = extend `blobstore` + a light blob table; UPLOAD = a bot upload handler + the `UserProof` write + the gateway-read for selfie_video; REVIEW-QUEUE = the pending-list query + the cockpit mount; EXTRACT-FORM = the guided form + the `VerificationData`/`UserVerification`/`VerificationProofUsage`/`VerificationHistory` writes; FLOOR = encryption + retention-policy + access-scoping. Each atom lands cleanly in one piece. The REVIEW-QUEUE vs EXTRACT-FORM split is real (it maps to the sensemaking insight: *the queue/shell/auth UNIFY with task-review; the review FORM DIFFERS*). Top-down + bottom-up agree → **HIGH confidence.**

---

## 4. Question Tree (the 5 pieces)

**P1 — BLOB: "How are attribute-proof bytes stored durably + encryptably?"**
*Verify:* extend `blobstore` to store `UserProof` bytes in a **durable, light** form (a parallel blob table, bytea-in-DB like `ProofBlob`) — **NOT `UserProof.file_path` on the gateway volume** (not durable/encryptable); `UserProof` carries the locator; the generalization stays LIGHT (no full `ProofBlob` rename).

**P2 — UPLOAD: "How does a user upload a proof → a `UserProof` + stored bytes?"**
*Verify:* a Telegram bot flow reusing the **R4 file-reference pattern** (selfie_video >20MB uses the **gateway**) → write a `UserProof` (proof_type, status=uploaded, file_hash, locator) + store bytes via BLOB; **app-level** (the Jumper's proof, not task-scoped); proof_type validated against the seeded ProofTypes (ID photo ≤10MB, selfie ≤50MB/15s).

**P3 — REVIEW-QUEUE: "How does an operator see pending verifications in the cockpit?"**
*Verify:* a **SECOND QUEUE in the S3 cockpit** listing pending `UserProof`/`UserVerification`, gated by `OPERATOR_USER_IDS`; the queue/shell/auth **reuse the cockpit** (the unified part); the operator opens a proof to view it (read bytes via BLOB).

**P4 — EXTRACT-FORM: "How does an operator manually extract attributes + mark verified?"**
*Verify:* a **guided form driven by the proof's `extraction_capabilities`** (the checklist) — operator types birth_date/gender/nationality(country) → writes `VerificationData` rows + flips `UserVerification.status=verified` (per the seeded requirement logic) + records `VerificationProofUsage` + `VerificationHistory`. The verification-specific review FORM (distinct from the task verdict-button). **Must write the field_names matching's `attributes.py` FIELD_* constants expect.**

**P5 — FLOOR: "What makes handling real IDs+selfies safe enough to launch?"**
*Verify:* encryption-at-rest for the proof bytes + `VerificationData.field_value`; a **retention/erasure** policy (reuse `blobstore.delete` — e.g. drop the raw proof after extraction, keep only the extracted attributes); **operator-access scoping** (only `OPERATOR_USER_IDS` view proofs; audit via `VerificationHistory`) + consent/ToS at upload. The GATE before real IDs.

---

## 5. Interface Map

| Source → Target | What flows | Direction | Assumptions-not-data check |
|---|---|---|---|
| **BLOB → UPLOAD** | the store/locator interface | one-way | UPLOAD stores the locator on `UserProof`; assumes BLOB returns a durable locator (NOT a volume path). |
| **UPLOAD → REVIEW-QUEUE** | the pending `UserProof` row | one-way | QUEUE lists what UPLOAD created; assumes the status lifecycle (uploaded→processing→verified/rejected). |
| **REVIEW-QUEUE → EXTRACT-FORM** | the selected proof + its `extraction_capabilities` + bytes | one-way | the form acts on the queued item; assumes the queue hands the checklist that drives the form. |
| **EXTRACT-FORM → matching** | `VerificationData` (verified attributes) | one-way (closure; out-of-scope) | **LOAD-BEARING: the operator-written `field_name` MUST equal matching's `attributes.py` FIELD_* constants (location_country / location_city / birth_date / gender) — else matching "fails silently" (its own warning). Reuse the FIELD_* constants in the form.** |
| **FLOOR ↔ {BLOB, EXTRACT-FORM, REVIEW-QUEUE}** | encryption / retention / access | cross-cutting | the floor wraps storage (encrypt+delete), write (encrypt field_value), access (operator-only). |
| **COCKPIT(S3) ↔ {REVIEW-QUEUE, EXTRACT-FORM}** | the cockpit shell + auth + queue mechanism | one-way (mount) | **the review half has NO home until S3 exists — S3 is the hard dependency.** |

**Hidden-coupling caught:** the **EXTRACT-FORM → matching `field_name` vocabulary** — if the operator form writes a field_name matching doesn't recognize, matching silently won't match. Mitigation: the extraction form's fields ARE `attributes.py`'s FIELD_* constants (import them; don't free-type).

---

## 6. Dependency Order

- **BLOB first** (UPLOAD needs it).
- **UPLOAD after BLOB** — and **independent of S3** (storage+ingest can be built NOW, before the cockpit).
- **REVIEW-QUEUE + EXTRACT-FORM** after UPLOAD **AND gated on COCKPIT(S3)** (they mount on it); EXTRACT-FORM after/with REVIEW-QUEUE.
- **FLOOR** cross-cutting; its encryption+access parts **gate the first REAL upload** (build the flow on test data first, then the floor before real IDs).

**Critical path:** **BLOB → UPLOAD → [S3 cockpit] → REVIEW-QUEUE + EXTRACT-FORM → FLOOR → first real verification.**
**Parallel slack:** BLOB + UPLOAD build before/independent of S3; FLOOR's policy can be drafted in parallel. **The key sequencing fact: P1/P2 (storage+upload) are buildable now; P3/P4 (review) are GATED on S3.**

---

## 7. Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** Each piece separable via its interface; the cross-cutting FLOOR is the one with diffuse interfaces (flagged).
- **Completeness — PASS.** Covers store (BLOB) + ingest (UPLOAD) + surface (QUEUE) + extract (FORM) + protect (FLOOR). The seeded schema (types/requirements) is the substrate, not a piece; matching is the out-of-scope consumer.
- **Reassembly — PASS.** The 5 pieces = the working runtime (upload → review+extract → `VerificationData` → matching real). Determination-mechanism check: the runtime determination "which UserVerifications a proof satisfies" is addressed in EXTRACT-FORM (operator marks them, guided by the seeded `VerificationProofRequirement`).

**Full (4 more):**
- **Tractability — PASS (mostly):** the heaviest pieces are **FLOOR** (encryption + retention + legal — cross-cutting) and **EXTRACT-FORM** (the guided form + the 4-table write) — flagged for build-time care.
- **Interface clarity — PASS (the one load-bearing coupling named):** EXTRACT-FORM → matching's `field_name` vocabulary (reuse FIELD_* constants); + S3 is the hard mount dependency.
- **Balance — PASS (roughly):** BLOB small, UPLOAD medium, QUEUE small (reuses the cockpit), FORM medium-heavy, FLOOR heavy. Reasonable spread; FORM + FLOOR are the heavy two.
- **Confidence — HIGH.** Top-down (spine + cross-cut floor) + bottom-up (atoms) agree.

**Heaviest pieces / Innovation focus:** (a) **the S3 dependency** — can P1/P2 (storage+upload) be built + de-risked BEFORE S3, so Proof Uploading isn't fully blocked on the cockpit? (b) **the field_name-vocabulary coupling** — make mismatch impossible (the form's fields ARE the FIELD_* constants). (c) **the FLOOR** — is there a LIGHTER MVP form (e.g., *delete the raw ID after extraction* → you never store IDs long-term, shrinking the encryption/retention surface to near-zero)? Failure modes checked: premature-decomp (no — sensemaking first), wrong-boundaries (no — cut at data-flow seams + the floor cross-cut), hidden-coupling (caught — the field_name vocabulary + the S3 mount), missing-pieces (no — reassembly holds; the determination-mechanism addressed), over-decomp (no — 5 for a real runtime), ignoring-deps (no — the S3-gate + the parallel slack explicit), imbalanced (mild — FORM/FLOOR heavier, flagged). **Verdict: PASS (7/7).**
