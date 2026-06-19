---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Proof Uploading — Design + Build Order

## Question

Formalize the design of the **Proof Uploading** component of Crowdjump's Attribute Verification Pipeline — the part where a user uploads identity proofs (ID photo, selfie) so their attributes (age, gender, location) can be verified. The user's constraint: **Attribute Extraction is done manually by an operator at launch** (no AI). The deliverable: the design (the upload→review→extract flow) + five resolved decisions (byte storage; one cockpit vs a separate review tool; which proof types; app-level vs task-level; the PII/KYC trust floor) + a build order.

The deeper *why*: verified attributes are what the matching engine filters on. Today matching reads dev-seeded data — **Proof Uploading is what makes matching real.**

## Finding Summary

- **The design is not greenfield — it's the RUNTIME over an already-built, already-seeded schema.** The 8-table verification schema, the proof types (ID photo + selfie video), the verification types (age/gender/location/identity — which map *exactly* to the matching filters), the requirement logic, and the per-proof `extraction_capabilities` are all already seeded. What's missing is the runtime that fills it.

- **The core reframe: Proof Uploading is a DATA-MINIMIZATION extraction pipe, not a proof store.** The durable artifact is the *extracted attribute*, not the ID image. The proof is held encrypted for a bounded window, the operator extracts from it, then the raw proof is **deleted**.

- **Critical correction (the critique reined in an over-rotation):** "minimize" does **not** mean "store nothing / delete instantly." It means **retain encrypted for a bounded, legally-determined window, then delete.** You DO need durable, encryptable storage (the blob layer) — not the gateway's delivery cache. And the retention period is a **legal determination** (GDPR data-minimization pulls one way; KYC/AML record-retention pulls the other), not an engineering default.

- **The operator's job is a guided form, not free-form.** Each proof's `extraction_capabilities` IS the operator's checklist (the ID photo yields birth_date / gender / nationality). And the form's fields ARE matching's `attributes.py` FIELD_* constants — so a field-name mismatch (which matching fails *silently* on) is impossible.

- **The cockpit-unification holds, refined:** attribute-proof review is a **second queue in the S3 operator cockpit** (same shell, same queue mechanism, same operator auth), with its own review *form* (an extraction form, not a verdict button).

- **The build order has a clean S3 split:** the storage + upload + the extraction-**write-service** ship **before** the cockpit exists (they're S3-independent); only the review **UI** is gated on S3, and it reuses the same write-service (no forked tool).

- **The PII floor stays a GATE** before the first real ID uploads — lighter than "store IDs forever" (because of minimization) but real: consent + encryption + retention-delete + operator-access.

## Finding

### Why this is mostly "fill in the runtime," not "design from scratch"

The verification pipeline's *schema* was built long ago (8 tables in `db/models/verification.py`) and — crucially — the **seed data already specifies the design**. `db/seed.py` seeds:
- **Two proof types:** `government_id_photo` (a photo, ≤10MB) and `selfie_video` (a short video, ≤50MB).
- **Four verification types** that line up one-to-one with what matching filters on: `age_verification`, `gender_verification`, `location_verification`, and `basic_identity`.
- **The requirement logic** (which proofs satisfy which verification — AND/OR).
- **`extraction_capabilities` per proof** — e.g. the ID photo can yield `full_name`, `birth_date`, `gender`, `nationality`. This list is literally the operator's extraction checklist.

So the question isn't "what should the pipeline be" — it's "build the runtime that drives this schema." That runtime is a short flow + a trust floor.

### The design: a data-minimization extraction pipe

```
user CONSENTS + uploads ID + selfie
        │  (Telegram bot; selfie_video >20MB uses the self-hosted gateway for delivery)
        ▼
bytes stored DURABLY + ENCRYPTED in the blob layer   →   a UserProof row (status=uploaded, expires_at set)
        ▼
OPERATOR reviews (a 2nd queue in the S3 cockpit) and extracts via a GUIDED FORM
        │  the form's fields ARE attributes.py's FIELD_* constants (birth_date, gender, location_country…)
        ▼
the extraction-WRITE service writes VerificationData + flips UserVerification → verified
        │  (+ VerificationProofUsage + VerificationHistory audit trail)
        ▼
matching can now filter on this user's real attributes   ←  (this is what makes matching real)
        ▼
the raw proof is DELETED at the retention window  (blobstore.delete; the durable artifact is the ATTRIBUTE, not the ID)
```

The key idea is **data minimization**: you keep the *attribute* (a few strings: birth_date, gender, country) durably; you keep the *raw ID image* only as long as you must, then delete it. This is the industry-standard KYC pattern (Onfido / Persona / Stripe Identity) and it shrinks the most sensitive part of the system — the pile of stored government IDs — toward near-empty.

But "minimize" is not "delete instantly" (this is the correction the critique forced):
- You need the proof retrievable for a **window** — for operator QA/re-review (manual extraction is error-prone) and short-term disputes/fraud.
- That window means you need **durable, encryptable storage** (the blob layer), **not** the gateway's file cache (the gateway deletes its delivery files on its own schedule — it's not storage).
- **How long** the window is is a **legal determination**, not an engineering choice — see the Open Questions.

### The five decisions, resolved

1. **Byte storage → the durable, encryptable blob layer (kept light).** Store the proof bytes encrypted in the blob layer (a light extension of the existing `blobstore` — a parallel blob table, not a heavyweight rename), with `blobstore.delete` as the retention-erasure primitive and `UserProof.expires_at` as the window. *Not* `UserProof.file_path` on a volume; *not* the gateway's transient cache.

2. **One cockpit, two queues (refined) + ship the write-service first.** Attribute-proof review is a second queue in the **S3 operator cockpit** — the shell, the pending-queue, and the operator auth (`OPERATOR_USER_IDS`) are shared with task-completion review; only the per-item review *form* differs (an extraction form, not an approve/reject button). And the **extraction-write logic is a service** that ships before the cockpit UI; the UI calls it. No separate/forked review tool.

3. **MVP proof types → ID + selfie (already seeded).** `government_id_photo` (yields birth_date/gender/nationality) + `selfie_video` (liveness/anti-fraud) are the seeded proofs and cover exactly the matching attributes. Social-media credentials are deferred; email/phone stay as-is (they verify into the `User` model, outside this pipeline).

4. **App-level for the MVP.** A Jumper verifies their attributes once; the attributes are reused across all tasks (matching reads `VerificationData` per-user, task-agnostically). Task-level verification (a task demanding a specific extra proof) is supported by the schema but deferred.

5. **The PII/KYC floor is a GATE, not polish — lighter but real.** Before the first real ID uploads: consent-at-upload, encryption-at-rest for the proof bytes + `VerificationData.field_value`, the retention-delete policy, and operator-access scoping (only `OPERATOR_USER_IDS` see proofs; audited via `VerificationHistory`). Minimization removes the heaviest part (indefinite ID storage), but the floor does not vanish.

### Build order

The clean line is the **S3 split** — most of Proof Uploading does not need the cockpit:

| Step | Ships | Why |
|---|---|---|
| 1. The durable encryptable blob layer (light) | **before S3** | foundational; the byte store |
| 2. The upload flow (bot + gateway, app-level, consent-first) | **before S3** | reuses the R4 file pattern + the gateway |
| 3. The extraction-write-service (fields = FIELD_* constants) | **before S3** | the no-fork reuse; callable via a thin operator endpoint now |
| 4. The cockpit review UI (queue + form) | **with S3** | the only S3-gated piece; it calls step 3 |
| 5. The PII floor (consent + encryption + retention-delete + access) | **gates the first real ID** | a gate, build incrementally on test data first |

Two gates stand before real IDs upload: **the PII floor (step 5)** and **the retention-period legal determination (Open Questions).**

## Next Actions

### MUST

- **What:** Resolve the retention-period question (GDPR-minimization vs AML/KYC-retention) for Crowdjump's jurisdiction(s).
  - **Who:** the user / legal counsel.
  - **Gate:** before any real ID is uploaded (it sets the `expires_at` default).
  - **Why:** retention timing is a legal duty, not an engineering default; getting it wrong is a compliance liability in either direction.

### COULD (the build, in order — all reuse the seeded schema)

- **What:** Step 1 — extend `blobstore` to a durable, encrypted blob store for `UserProof` bytes (light; parallel blob table; `delete` is the erasure primitive).
  - **Gate:** anytime; S3-independent; foundational.
  - **Why:** durable encryptable storage for the retention window.

- **What:** Step 2 — the bot upload flow (consent gate first; reuse the R4 pattern + gateway for selfie_video) writing `UserProof` + bytes.
  - **Gate:** after step 1; S3-independent.
  - **Why:** the ingest half; app-level.

- **What:** Step 3 — the extraction-write-service (import `attributes.py`'s FIELD_* constants as the field set; write `VerificationData` + flip `UserVerification` + usage + history), callable via a thin operator endpoint.
  - **Gate:** after step 2; S3-independent.
  - **Why:** the no-fork reuse — the cockpit UI later calls this; the FIELD_* binding makes a silent matching-mismatch impossible.

- **What:** Step 4 — the cockpit review UI (a 2nd queue + the guided form) calling the step-3 service.
  - **Gate:** **GATED on S3** (the cockpit shell).
  - **Why:** the operator's review surface; reuses the write-service.
  - **Depends-on:** the S3 operator cockpit (the launchable-MVP roadmap). This COULD is GATED — do not build the review UI until S3 exists; the write-service (step 3) is the S3-independent substitute until then.

- **What:** Step 5 — the PII floor (consent + encryption-at-rest + retention-delete + operator-access).
  - **Gate:** in place before the first real ID upload; buildable incrementally on test data.
  - **Why:** the trust gate.

### DEFERRED

- **What:** the re-verification / expiry flow (verifications expire — location 365d, identity 730d).
  - **Gate:** revived post-MVP (the schema's `expires_at` anticipates it).
- **What:** the AI-extraction graduation (the AI fills `extracted_data`, the operator confirms; the delete-after pipe holds).
  - **Gate:** revived when manual extraction volume justifies it; the manual write-service (step 3) is the seam the AI later fills.

## Reasoning

The design survived adversarial testing; the notable decisions:

- **"Greenfield design" was rejected** — the seed data already specifies the proofs, verification types, requirements, and extraction checklist. The work is the runtime, not the design.

- **The data-minimization reframe survived, but its aggressive form was corrected.** Innovation proposed "extract-then-delete / store nothing / a near-zero floor." Critique caught two problems: (1) **KYC/AML record-retention** can legally *require* keeping evidence for a period (the opposite of GDPR-minimization) — so deletion timing is a legal call, not a fast default; (2) **the gateway file is a delivery cache, not storage** — any retention window needs the durable encryptable blob layer. So the design is *minimize* (the direction) realized as *retain-encrypted-for-a-bounded-window-then-delete*, and the PII floor stays a gate (lighter, not near-zero).

- **The cockpit-unification was refined, not adopted whole.** The two review jobs share the queue/shell/auth but differ in the review form. And the *write logic* is separated into a service that ships before the cockpit — so Proof Uploading isn't fully blocked on S3, and there's no forked review tool.

- **The silent-mismatch trap was closed by construction.** Matching "fails silently" on a field-name it doesn't recognize (its own warning). Binding the extraction form's fields to `attributes.py`'s FIELD_* constants makes the mismatch impossible.

All claims were checked against the real code (the seeded proof/verification types, `extraction_capabilities`, `blobstore.delete`, `UserProof.expires_at`, the FIELD_* constants, the gateway-is-a-cache fact), so the design rests on the actual state.

## Open Questions

### Blocked
- **The retention period (GDPR-minimization vs AML/KYC-retention)** cannot be set without a legal determination for Crowdjump's operating jurisdiction(s). It gates the first real ID upload and sets the `expires_at` default. This is the one genuinely-open, non-engineering decision.

### Refinement Triggers
- **If the legal determination requires multi-year retention,** the "minimization" framing weakens and the encryption/secure-storage surface grows — revisit the PII floor's weight (it becomes heavier, closer to "store-securely-for-years").

### Research Frontiers
- **The exact encryption mechanism** (column-level vs envelope encryption for the proof bytes + `VerificationData.field_value`) — a build-time/security-design choice within step 5.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
[/traverse] Formalize the design of the Proof Uploading component of Crowdjump's Attribute Verification Pipeline. USER CONSTRAINT: Attribute Extraction is done MANUALLY by an operator at launch (no AI extraction). [+ grounded current state, the cockpit-unification hypothesis to test, and the 5 decisions. Full text in _branch.md.]
```

</details>
