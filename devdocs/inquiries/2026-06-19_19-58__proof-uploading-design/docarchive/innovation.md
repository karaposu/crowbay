# Innovation — Proof Uploading Design

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_19-58__proof-uploading-design/_branch.md` (+ prior `surfacing.md`, `sensemaking.md`, `decomposition.md`)

---

## Seed + Methodology Mode

**Seed (Question/Constraint):** decomposition's Innovation focus — (a) can P1/P2 (storage+upload) be built before the S3 cockpit? (b) make the EXTRACT-FORM → matching field_name mismatch impossible; (c) a LIGHTER PII floor (delete the raw ID after extraction).

**Methodology-mode consideration:**
- **Inherited mode:** Standard default — elaborate the committed 5-piece runtime.
- **Alternative:** Contrarian-rethink (Framer-weighted) — challenge "store proofs durably (the blob layer)" + "the review half must wait for S3" + "we must protect stored IDs."
- **What follows under the alternative:** foregrounds "store ZERO IDs (extract-then-delete)" + "ship storage+upload before S3."
- **Decision:** **default mode**, the contrarian force-applied via the **Inherited Frame Audit** (the decomposition commissioned exactly these challenges).

---

## Generate (7 mechanisms)

### Lens Shifting (Framer)
- **generic:** build-velocity vs compliance-safety — under velocity, P1/P2 ship now; under compliance, the FLOOR leads.
- **focused:** under "**smallest PII surface**" — if you DELETE the raw ID after extraction (keep only birth_date/gender/country), there's almost NO sensitive data at rest (a few attribute strings, not a government-ID image). The floor shrinks from "encrypt+secure-store+retain IDs" to "extract-then-delete."
- **contrarian (THE reframe):** "Proof Uploading **stores** proofs" → "Proof Uploading is a **TRANSIENT extraction pipe** — the proof exists only long enough to extract from, then it's gone." The durable artifact is the `VerificationData` (the attributes), NOT the ID image. This inverts decision #1: transient storage, not a durable blob layer.

### Combination (Generator)
- **generic:** UPLOAD + the gateway → selfie_video (>20MB) reuses the gateway.
- **focused:** the EXTRACT-FORM + `attributes.py`'s FIELD_* constants → **the form's fields ARE the matching constants** (import them) → field_name mismatch is **impossible by construction** (the decomposition's coupling fix).
- **contrarian:** the EXTRACT-FORM + the task-verdict form → are they two forms or ONE parameterized "evidence → structured-output" component (verdict = a 1-field output; extraction = an N-field output)? A possible *deeper* cockpit-unification — but the outputs differ enough that forcing it risks over-engineering; noted, not pursued.

### Inversion (Framer)
- **L1 (component):** "store the proof durably" → "store it transiently (delete after extract)."
- **L2 (system):** "Proof Uploading is a data-**COLLECTION** pipeline (gather + store proofs)" → "Proof Uploading is a data-**MINIMIZATION** pipeline (extract the minimum, discard the source)." The durable artifact is the ATTRIBUTE; the proof is a transient means. This is the *compliant* framing (GDPR data-minimization).
- **existence-axis (could stored-IDs = ZERO?):** nearly YES — delete-after-extract trends the count of stored government-ID images toward zero (only a short dispute-window buffer). **Store ZERO IDs long-term** → the PII-at-rest surface → near-zero.

### Constraint Manipulation (Framer) — both directions
- **ADD:** "the raw proof must be deleted within N hours of extraction" → forces the transient-pipe + shrinks the floor.
- **REMOVE:** "drop the assumption the review half must wait for S3" → a **thin operator-verify endpoint** (not the full cockpit) can ship UPLOAD + a minimal verify path NOW; the full cockpit-queue is the graduation. Proof Uploading isn't fully S3-gated.

### Absence Recognition (Generator) — both levels
- **patch-level:** ABSENT — a **consent/ToS gate at upload** (the user must consent to ID processing — a legal must for KYC).
- **redesign-level:** ABSENT — the **extract-then-delete retention default** (designed-from-scratch, you'd never keep an ID longer than extraction needs) + a **re-verification/expiry flow** (verification types expire — location 365d, identity 730d).
- **already-present-in-different-form:** the **task-completion proof flow (R4) IS the transient-file pattern already** (the gateway delivers a file, the backend reads it, the gateway's copy is ephemeral) — attribute-proofs can mirror it; AND **`blobstore.delete` already exists** (the erasure primitive is there).

### Domain Transfer (Generator) — native + different
- **native (KYC SaaS — Onfido / Persona / Stripe Identity):** the standard pattern is **capture → verify → MINIMIZE** — extract the attributes + a pass/fail, then many **delete the raw document** per data-minimization. Extract-then-delete is the **industry-standard KYC pattern**, not a hack.
- **different (GDPR / data-protection law):** "data minimization" + "storage limitation" literally mandate collect-only-what-you-need, keep-only-as-long-as-needed → extract-then-delete is the **legally-aligned** design.
- **different (darkroom):** the negative (the ID) is developed into the print (the attributes); discard the negative.

### Extrapolation (Generator)
- at launch: operator extracts manually + deletes the proof. At 10×: the AI extractor fills `extracted_data` (operator confirms) — and **extract-then-delete still holds** (AI extracts, then delete). The transient-pipe is forward-compatible with AI extraction (the AI is just a faster extractor in the same pipe); the cockpit's 2nd queue is where AI-pre-screen lands.

---

## Inherited Frame Audit — FIRED + SATISFIED

**Central assumptions challenged:**
- **A1 (Design choice):** "store proofs durably (the blob layer)." → REVERSED by Inversion (transient) + Domain (KYC-minimization) + Constraint-ADD (delete within N hours): the proof should be **TRANSIENT, not durably stored.** Decision #1 flips from "durable blob layer" → "transient storage + delete-after-extract."
- **A2 (Constraint):** "the review half must wait for S3." → CHALLENGED by Constraint-REMOVE: a **thin operator-verify endpoint** ships before the full cockpit; Proof Uploading isn't fully S3-gated.
- **A3 (Design choice):** "we must protect stored IDs (the heavy PII floor)." → CHALLENGED by A1: if you DELETE the IDs, the floor shrinks to **consent + extract-then-delete + operator-access** — the heavy parts (encrypt-and-retain-IDs) largely vanish.

The audit reshapes the design substantially — the **extract-then-delete / data-minimization** reframe is the headline; it reverses storage (#1), shrinks the floor (#5) to near-zero, softens the S3-gate, and is KYC-standard + GDPR-aligned + AI-forward-compatible.

---

## Test (5-test cycle) + Disposition

| # | Output | Novel | Survives | Fertile | Actionable | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | the 5-piece runtime (BLOB/UPLOAD/QUEUE/FORM/FLOOR) | (from decomposition) | yes | the plan | the runtime | grounded | **ACTIONABLE** |
| **E2** | **extract-then-delete / data-MINIMIZATION** — Proof Uploading is a TRANSIENT extraction pipe; the durable artifact is the attribute, not the ID | yes (reframe) | yes (KYC-standard + GDPR) | shrinks floor + simplifies storage + AI-forward | delete-after-verify (`blobstore.delete` exists) | Inversion + Domain + Constraint converge | **ACTIONABLE (the headline)** |
| **E3** | **storage reversal (#1)** — transient storage, NOT a durable blob layer (hold bytes only until extracted; maybe reuse the gateway's ephemeral file) | yes | yes | simplifies P1 dramatically | read-on-review + delete | follows E2 | **ACTIONABLE** |
| **E4** | **the PII floor shrinks to near-zero (#5)** — consent + extract-then-delete + operator-access; no ID-at-rest encryption/retention | yes | yes | de-risks the heaviest piece | the minimal floor | follows E2 | **ACTIONABLE** |
| **E5** | **S3 de-gate** — a thin operator-verify endpoint ships UPLOAD+verify before the full cockpit | yes | yes (as the unblock) | builds Proof Uploading now | the thin path | Constraint-REMOVE | **ACTIONABLE (caveat: don't duplicate the cockpit)** |
| **E6** | **field_name impossibility** — the EXTRACT-FORM's fields ARE `attributes.py`'s FIELD_* constants | yes | yes | kills the silent-mismatch | import the constants | Combination-focused | **ACTIONABLE** |
| **E7** | **consent/ToS gate at upload** (KYC legal must) | yes | yes | the legal floor | a consent step | Absence-patch | **ACTIONABLE** |
| **E8** | re-verification/expiry flow (location 365d, identity 730d) | redesign | yes | post-launch | — | Absence-redesign | **DEFERRED — post-MVP (schema anticipates it)** |
| **E9** | the deeper form-unification (one parameterized evidence→structured-output component) | yes | uncertain | maybe | risk over-engineering | Combination-contrarian | **DEFERRED — the two-forms read is safer** |

---

## Assembly Check

The survivors reshape the design's MEANING (the headline):

> **Proof Uploading is a TRANSIENT extraction pipe, NOT a proof store.** The user uploads ID+selfie → the bytes are held *transiently* → the operator extracts the attributes (the guided form, **fields = `attributes.py`'s FIELD_* constants** so mismatch is impossible) → writes `VerificationData` → **the raw proof is deleted** (+ a short dispute-window buffer). This (1) makes the **durable artifact the ATTRIBUTE, not the ID** (E2); (2) **reverses storage (#1)** to transient — maybe just the gateway's ephemeral file, no durable blob layer needed (E3); (3) **shrinks the PII floor (#5) to near-zero** — consent + delete + operator-access, no ID-at-rest encryption/retention (E4); (4) **de-gates from S3** — a thin operator-verify ships first (E5); (5) is **industry-standard KYC + GDPR-aligned + forward-compatible with AI extraction** (the AI later replaces the manual extractor in the same delete-after pipe). The 5-piece runtime stands but is reshaped: P1 → transient, P5 → minimal.

Emergent value: the frame audit converted the design from "store-and-protect proofs" into "**extract-and-discard**" — which simultaneously *de-risks the heaviest piece* (the PII floor), *simplifies storage*, *aligns with KYC/GDPR norms*, and *de-gates the S3 dependency*. Net additions beyond sensemaking/decomposition: E2 (data-minimization reframe), E3 (transient storage), E4 (the near-zero floor), E5 (S3 de-gate), E6 (field_name impossibility), E7 (consent gate).

---

## Telemetry

- Generators applied: **4/4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers applied: **3/3** (Lens, Inversion, Constraint)
- Convergence: **YES** — "extract-then-delete / store-zero-IDs" converges from Inversion (existence-axis) + Domain (KYC-minimization + GDPR) + Constraint-ADD (delete-within-N-hours) + Absence (the delete primitive already exists) — ≥3 independent grounds.
- Survivors tested: **9** (7 ACTIONABLE · 2 DEFERRED).
- Inherited Frame Audit: **fired + satisfied** — A1 (store-durably) REVERSED to transient, A2 (S3-gate) softened, A3 (heavy-floor) shrunk; no empty overrides.
- Failure modes observed: **none** (generated before testing; 7 mechanisms; the audit forced the contrarian extract-then-delete; all tested; the uncomfortable "don't store the ID / ship before S3" alternatives surfaced).
- Mechanism-independence note: E2 converges from genuinely different grounds (inversion vs domain-law vs constraint), not shared upstream input — robust.
- **Overall: PROCEED** — sufficient coverage + convergence + tested survivors. **Critique focus: stress-test E2/E3** (is transient storage actually safe + sufficient — does deleting the proof too fast lose audit/fraud/dispute evidence? what's the right dispute-window?) **+ E5** (is a thin operator-verify before S3 viable, or does it duplicate/fork the cockpit?).
