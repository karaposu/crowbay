# Critique — Proof Capture + Storage

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/_branch.md` (problem context = `sensemaking.md` SV6 + `decomposition.md` 6 pieces; candidates = `innovation.md` E1–E9 + the assembly "the standard attachment pattern + content-addressing"). Schema facts (`Jump`, the Task consensus snapshot, the `DATABASE_URL` engine branch, `user_proofs`, `PROOF_UPLOAD_ENABLED=False`) verified in code during sensemaking.

---

## Phase 0 — Dimension Construction

**Extracted from sensemaking** (C1–C7, FP1–3, KI1–6, MN1–4) + the five `_branch` motivations: evidence-integrity / dispute-resolution / compliance / point-in-time-immutability / ship-readiness.

**Project-specific risk dimension check:** the candidate set touches project artifacts (the `Jump`, the Task consensus snapshot, the engine `DATABASE_URL` branch, `user_proofs`) + a storage-backend decision + **personal data** (the screen recording). → A mechanism-oriented risk axis is required: **D5 Data-Governance** (retention/erasure/access) + the reuse-not-duplicate sub-criterion (the snapshot reuse).

**Frame-premise test — the candidate-space rests on the user's storage stance + inherited commitments. Four premises named + independently prosecuted:**

| Premise (claimed / inherited) | What-if-wrong | Independent evidence | Status |
|---|---|---|---|
| **FP-a** — the `storage_backend`+`locator` indirection honors "Postgres from the beginning" | if the user meant the BYTES in Postgres (bytea) literally, the indirection quietly *reinterprets* the stance (the blob could end up in S3, i.e. NOT Postgres) | the user said "use postgresql for storage" AND named "managed object storage" as the *graduation* | **HOLDS for the RECORD; the launch BLOB location must be surfaced to the user** |
| **FP-b** — the proof resolves part of settlement's FP-d | measuring the false-verified rate needs RE-JUDGING proofs (itself the verification problem) — the proof is necessary, not sufficient | the proof clearly enables MANUAL dispute review; the automated rate-measurement is downstream | **HOLDS as the necessary substrate; not an automated measurement** |
| **FP-c** — reuse the Task consensus snapshot (don't duplicate) | if the snapshot doesn't capture the FULL "expected outcome" the verdict judges against, the reference is incomplete; editable tasks drift | the card-resolution-fold-in finding froze the snapshot; the editable-task caveat is named | **HOLDS with the snapshot-completeness + editable-task caveats** |
| **FP-d** — download the bytes at capture | the Telegram `getFile` ~20MB cap blocks long recordings → capture fails → the recording is lost anyway | the bot `getFile` cap is a hard Telegram constraint | **HOLDS only with a getFile-cap fallback (local Bot API / length cap)** |

FP-a (surface the launch-blob-location to the user) and FP-d (the getFile-cap fallback) are the two material refinements; FP-b/c hold with caveats.

### Dimensions (weighted by purpose-fitness)

| # | Dimension | Weight | Critical? | Success criterion (substance/external-anchor where load-bearing) | Anchor |
|---|---|---|---|---|---|
| **D1** | **Evidence-Integrity** | 0.22 | ✅ CRITICAL | the proof is immutable, content-hashed, tamper-evident; the stored evidence is trustworthy. *Substance probe:* what exactly does the hash prove (storage-integrity vs content-authenticity)? | FP2/KI6/E3 |
| **D2** | **Capture-Completeness / No-Loss** | 0.20 | ✅ CRITICAL | the dropped recording is actually captured before loss; the download closes the window; the `getFile` cap leaves no hole. | C1/FP-d/KI4 |
| **D3** | **Storage-Architecture-Soundness** | 0.16 | ✅ CRITICAL | the Postgres-record + blob-indirection honors the user's stance AND is engineering-sound (no Postgres video-bloat); the graduation is a swap. *Honor-the-user check.* | the load-bearing axis/FP-a |
| **D4** | **Inherited-Frame Coherence** | 0.12 | ✅ CRITICAL | fits the `Jump`, the Task consensus snapshot (reuse), the `DATABASE_URL` branch, distinct-from-`user_proofs`; serves settlement's FP-d. *External anchor:* the schema. | C2/C4/C6/E5 |
| **D5** | **Data-Governance** | 0.12 | HIGH | retention/erasure/access for personal data (the recording); GDPR vs evidence-immutability. | Ethical perspective/KI6 |
| **D6** | **Ship-Readiness / Tractability** | 0.10 | HIGH | buildable over existing structures; the Postgres swap is near-free (code); the standard attachment pattern. | E1/E6 |
| **D7** | **Elegance / Parsimony** | 0.05 | LOW | the attachment pattern; the free snapshot-reuse; no new subsystem. | E1/E4 |
| **D8** | **Point-in-Time Immutability** | 0.03 | LOW | the expected-outcome is frozen at task-time; a later change doesn't alter it. | the _branch WHY-axis |

**Dimension validation (failure-mode #1/#4/#8 guard):** D1–D2 cover integrity + capture-no-loss (the two CRITICAL evidence axes); D3 the storage-architecture (the load-bearing axis + the honor-the-user check); D4 the inherited frame (external-anchor); D5 the data-governance mechanism-risk the default six omit (personal data); D6 ship; D7 parsimony; D8 immutability. The failure space (lost recording; altered evidence; a Postgres-bloating blob OR a silently-overridden user stance; a snapshot that misses the expected-outcome; a GDPR violation) is spanned. No axis absent at the failure's actual plane.

---

## Phase 1 — Fitness Landscape

- **Viable region:** **a Postgres Proof record (immutable, content-hashed, `Jump`-linked) + a pluggable content-addressed blob service + a referenced (free) Task snapshot** — the standard attachment pattern, grounded in the existing schema, serving evidence-integrity + dispute + the FP-d substrate.
- **Boundary region (viability depends on a contingency):** **the launch blob location** (bytea-in-Postgres vs object-store — depends on confirming the user's literal stance + the recording size) and **the getFile-cap capture** (depends on the fallback for long recordings). Strong cores, contingent → REFINE territory.
- **Dead region:** the simpler Telegram-channel-only-no-storage (user rejected); duplicating the snapshot per-Jump (reuse by reference); the file_id-as-durable-storage (transient); conflating with `user_proofs` (identity-KYC); mutable proofs (evidence must be write-once).
- **Unexplored region:** the **actual recording size distribution** (short clips vs long screen-recordings) — it determines whether bytea-in-Postgres is tenable at launch and whether the getFile cap bites. No candidate measures it; adjacent to D2/D3 → flagged, not fatal (the indirection + a length-cap de-risk it).

---

## Phase 2 + 3 — Adversarial Evaluation + Verdicts

### E1 — Proof-storage is the standard "attachment" pattern · **SURVIVE** (hand-rolled caveat)
- **Prosecution:** "the standard pattern" is reassuring, but ActiveStorage/Django-storages are *framework features*; this is a hand-rolled FastAPI/SQLAlchemy app — calling it "standard" doesn't give you the implementation.
- **Defense:** the pattern is the DESIGN (a record + a pluggable service + content-addressing); it names exactly the shape to build, a well-trodden low-risk one; the hand-rolling is small (a model + a storage interface + a hash).
- **Collision:** **SURVIVE.** *Caveat:* it is a hand-rolled implementation of the pattern, not a framework feature — the build is real (small but real: a `Proof` model + a `StorageBackend` interface + a hashing step). **D6✓ D7✓** — mechanism-independence **validated** (the canonical pattern + the existing schema).

### E2 — The record is the truth, the blob is a replaceable attachment · **SURVIVE** (surface-to-user caveat — the load-bearing one)
- **Prosecution (FP-a, honor-the-user):** the inversion is elegant, but does it honor "use Postgres for storage"? If the blob lives in object storage (the attachment), the user's *storage* is NOT Postgres — the bytes are in S3. The reframe could quietly OVERRIDE the user's explicit stance.
- **Defense:** the user wants Postgres NOW (vs the simpler Telegram-forward) AND named object-storage as the graduation. The RECORD is in Postgres from the start (honoring "from the beginning"); the blob's launch location is a separate deferrable decision the indirection enables — and at launch the blob CAN be bytea-in-Postgres (the literal stance); the indirection just doesn't BAKE it.
- **Collision:** **SURVIVE with a caveat** — the record-is-truth split is sound, BUT be honest with the user: "Postgres from the beginning" is satisfied for the RECORD; the BLOB's launch location is the open sub-decision. **Default the launch blob to the user's literal reading (bytea-in-Postgres, given start-small + short recordings), with the indirection allowing the object-store swap — and surface this to the user** rather than silently choosing object storage. **D3 ✓ with the surface-to-user caveat (the load-bearing refinement).**

### E4 — The expected-outcome snapshot is FREE · **SURVIVE** (completeness caveat)
- **Prosecution (failure-case):** the Task consensus snapshot is the cleaned-up *slots* — but is that EXACTLY what the Jumper was judged against? If the verification component judges against MORE (the task description, the proof requirements), referencing only the slots-snapshot misses part of "the expected outcome." And the editable-task caveat means the reference could drift.
- **Defense:** the clarifier's consensus snapshot IS the cleaned-up expected outcome (its purpose — BOM §2 consensus snapshot → TaskCreate); the Jump is against that task; the editable-task caveat is named.
- **Collision:** **SURVIVE with a caveat** — reuse-by-reference is right, BUT **verify the Task consensus snapshot captures the FULL "expected outcome" the verification component judges against** (the slots + any proof-requirements); if the verdict is judged against more, reference (or snapshot) that fuller artifact. The editable-task caveat holds. **D4 ✓ D8 ✓ with the snapshot-completeness caveat.**

### E5 — The proof store is settlement's FP-d substrate · **SURVIVE** (necessary-not-sufficient)
- **Prosecution (FP-b):** the proof enables MANUAL dispute review — but "enables the false-verified-rate measurement that gates auto-release" is speculative: measuring that rate requires RE-JUDGING a sample (by a human/oracle), which is itself the verification problem. The proof is necessary, not sufficient.
- **Defense:** the proof is the NECESSARY substrate — you can't measure the false-verified rate *at all* without retained proofs to re-judge; with them, a human audit of a sample yields the rate.
- **Collision:** **SURVIVE with the caveat** — the proof is the NECESSARY substrate for dispute adjudication (solid) and for the false-verified-rate measurement (it enables a human/oracle audit; it does NOT automate the measurement). "Resolves part of FP-d" is honest: it provides the auditable evidence; the reliability *measurement* is a separate downstream activity. **D4 ✓ (the cross-concept payoff is real but bounded).**

### E3 — The content-hash is the integrity anchor · **SURVIVE** (scoped)
- **Prosecution (substance):** a content-hash proves the STORED file matches the CAPTURED file — but not that the recording is GENUINE (the Jumper could stage a fake screen). The hash is storage-tamper-evidence, not content-authenticity.
- **Defense:** correct, and not the hash's job — content-authenticity is the verification component's problem (judging the recording); the hash's job is storage-integrity (the stored = the captured) + dedup + survives-erasure.
- **Collision:** **SURVIVE (scoped)** — the content-hash is **storage-integrity, NOT content-authenticity** (the verification component's job). Don't oversell it as "the recording is genuine." **D1 ✓ scoped.**

### E6 — "Postgres from the beginning" is near-free · **SURVIVE** (ops-cost caveat)
- **Prosecution:** "the engine already branches on `DATABASE_URL`" makes the swap LOOK free, but SQLite→Postgres in production has real operational cost (a Postgres instance, pooling, backups, possible SQLite-specific SQL). "Near-free" undersells the ops.
- **Defense:** the CODE swap is near-free (the engine branch + a URL; Alembic migrations are portable with batch mode); the ops cost is the user's explicit choice ("Postgres from the beginning").
- **Collision:** **SURVIVE with a caveat** — the CODE swap is near-free, but there is **real operational cost** (running + backing up Postgres) the user has opted into; also **verify no SQLite-specific SQL/pragmas leaked** into queries. **D6 ✓ with ops-honesty.**

### E7 — Chain-of-custody lifecycle · **SURVIVE** (light-at-launch)
- **Prosecution:** full chain-of-custody (seal, access-log, etc.) is over-engineering for a launch — legal-evidence-grade for a task marketplace.
- **Defense:** the LIGHT version (capture → hash → retain → erase-bytes-keep-metadata + access-control) is proportionate; the full seal/audit-log is the compliance graduation.
- **Collision:** **SURVIVE (light)** — the framing validates immutability + retention + access-control + erasure, but the **launch version is light** (hash + retain + erase + basic access-control); the full seal/audit-log is the compliance graduation. **D5 ✓ light.**

### E9 — Resubmission = a new proof supersedes · **SURVIVE** (folds into P2)
- **Prosecution:** the `Jump` has `UniqueConstraint(task_id, jumper_id)` — one jump per jumper per task; a resubmission is a new proof on the SAME jump → which proof is "current"?
- **Defense:** one-to-many proofs per jump with a **superseding/current marker** (the latest is current); the verdict judges the current proof; older proofs are retained as history.
- **Collision:** **SURVIVE (fold into P2)** — proofs are one-to-many per jump with a current/superseding marker. **D6 ✓.**

### E8 — Retain-by-risk / eventual verify-and-discard · **DEFERRED**
- **Prosecution:** "verify-and-discard for low-risk tasks" conflicts with the dispute-substrate value — a discarded proof can't adjudicate a dispute.
- **Defense:** it is deferred precisely because it is a future privacy/compliance tradeoff; at launch, retain-until-dispute-closes for all.
- **Collision:** **DEFERRED** — a future privacy graduation (revive when retention liability bites); at launch, **retain-until-dispute-closes uniformly**. The verify-and-discard tension is why it is deferred (it trades disputability for privacy). **D5 ✓ deferred.**

---

## Phase 3.5 — Assembly Check

The ACTIONABLE survivors compose into the **emergent architecture**. Evaluated as its own candidate:

- **Prosecution:** the "near-free / standard pattern" framing could lull the build into underestimating two real costs — the **Telegram `getFile` cap** (capture has a hole for long recordings) and the **operational Postgres cost** — and the "Postgres from the beginning" honor rests on the indirection, which (if the blob goes to object storage) means the bytes are NOT in Postgres, a subtle reinterpretation of the user's stance.
- **Defense:** **strip those and the CORE stands** — a Postgres Proof record (immutable, content-hashed, `Jump`-linked) + a pluggable content-addressed blob service + a referenced (free) snapshot, grounded in the existing `Jump`/Task-snapshot/`DATABASE_URL`-branch. The standard attachment pattern, buildable, serving evidence-integrity + dispute + the FP-d substrate.
- **Collision:** **SURVIVE — the convergent finding.** The critique's net is six sharpenings, not a kill: **(1)** surface the **launch-blob-location** to the user (the indirection enables either, but "Postgres from the beginning" most literally = **bytea-in-Postgres at launch** — confirm vs object-store; the load-bearing refinement); **(2)** specify the **`getFile`-cap capture fallback** (local Bot API / a recording-length cap) so capture has no hole; **(3)** the content-hash is **storage-integrity, not content-authenticity**; **(4)** verify the Task snapshot captures the **FULL expected-outcome** the verdict judges against; **(5)** the FP-d payoff is the **necessary substrate** (enables audit), not automated reliability measurement; **(6)** "near-free" is the **code**, not the ops.

**Ranked survivors:**
1. **The grounded core** (a Postgres Proof record + a pluggable content-addressed blob service + a referenced snapshot) — SURVIVE, **VALIDATED**, schema-grounded.
2. **E1 / E2 / E3 / E4** — SURVIVE (the attachment pattern + the record-is-truth split + the content-hash + the free snapshot).
3. **E5 / E6 / E7 / E9** — SURVIVE (the FP-d substrate · the near-free swap · the light chain-of-custody · resubmission).
4. **E8** — DEFERRED (retain-by-risk, a future privacy graduation).
5. **The two material refinements** — surface-the-launch-blob-location-to-the-user (E2) + the getFile-cap-fallback (E2/D2).

---

## Phase 4 — Coverage + Convergence

**Coverage map:** D1 (integrity) — E3 (storage-vs-content), substance-probed · D2 (capture-no-loss) — the getFile-cap hole · D3 (storage-arch) — E2, the honor-the-user check · D4 (frame) — E4/E5, **external-anchor validated** (the schema) · D5 (governance) — E7/E8 · D6 (ship) — E1/E6 · D7 (parsimony) — E1/E4 · D8 (immutability) — E4. All eight dimensions discriminated (1 DEFERRED + 8 SURVIVE-with-caveats; no rubber-stamp — the surface-to-user + getFile-cap hits are real; no nitpick — the dead region was pre-eliminated upstream).

**Convergence:** a **clean SURVIVE with no critical-dimension caveat exists** — the grounded attachment-pattern core (D1/D4 external-anchor validated, D6 the near-free swap). The landscape is stable (re-ranked, no new region; the recording-size distribution is flagged unexplored, not fatal). The material movements are the **two refinements (surface-the-blob-location, the getFile-cap-fallback)** + the four SURVIVE caveats. → **TERMINATE with ranked survivors.**

**Signal: TERMINATE.** The architecture survives; the critique's value-add is the corrections CONCLUDE must carry: **(1)** surface the launch-blob-location decision to the user (bytea-in-Postgres — the literal "Postgres from the beginning" — vs object-store, given the recording size); **(2)** the getFile-cap capture fallback; **(3)** content-hash = storage-integrity, not content-authenticity; **(4)** verify the snapshot's completeness vs what the verdict judges; **(5)** the FP-d payoff = the necessary auditable substrate, not automated measurement; **(6)** the Postgres ops cost. Open flags: the **recording-size distribution** (sets the blob-location + the length cap); the **retention-window value** (couples to settlement's dispute window).

---

## Convergence Telemetry

- **Dimension coverage:** 8 dimensions, all discriminating. Project-specific risk axis present (D5 data-governance). Frame-premise dimension present (D3 carries FP-a; D1/D2 carry FP-d/FP-c). Substance + external-anchor criteria stated (D1/D4) and probed (E3 storage-vs-content-authenticity; E4/E5 against the verified schema + the FP-d link).
- **Adversarial strength: STRONG.** Prosecution landed real hits — the **E2 does-the-indirection-silently-override-the-user's-stance** catch (the surface-to-user refinement), the **E5 FP-d-is-necessary-not-sufficient** catch, and the **getFile-cap capture-hole** catch are advocate-would-pause objections, not nitpicks. Defense saved the grounded core honestly.
- **Landscape stability: STABLE** (re-ranked, no new region).
- **Clean SURVIVE exists: YES** — the grounded attachment-pattern core (schema-validated).
- **Mechanism-independence:** the **core is VALIDATED** (cites the verified `Jump`/Task-consensus-snapshot/`DATABASE_URL`-branch/`user_proofs` artifacts + the canonical attachment pattern); **no external-API quarantine** — the Telegram `getFile` cap is a known bounded constraint (with a named fallback), not an unvalidated dependency.
- **Failure modes observed:** none uncaught. Actively guarded: #1 Wrong-Dimensions (validated D-set against the 9 sensemaking perspectives) · #2 Rubber-Stamping (1 DEFER + the E2/E5/getFile hits) · #3 Nitpicking (no purpose-fulfilling candidate killed; severity-weighted) · #4/#8 Dimension/Axis-Absence (D5 governance + the FP-a/d frame-premises added the data-governance + honor-the-user axes the default six omit) · #5 False-Convergence (a clean validated SURVIVE backs the terminate) · #9 External-Grounding-Absence (the schema external-anchor fired; the getFile cap is named, not silently passed).

**Output: PROCEED** — TERMINATE with the grounded-core attachment-pattern architecture as the ranked survivor; CONCLUDE carries the six corrections (surface-the-blob-location; getFile-cap-fallback; hash=storage-integrity; snapshot-completeness; FP-d=necessary-substrate; the Postgres ops cost) + the open flags. Next: Routelister (the exhaust step).
