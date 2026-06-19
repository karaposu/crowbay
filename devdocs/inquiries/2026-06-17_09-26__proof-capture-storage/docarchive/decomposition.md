# Decomposition — Proof Capture + Storage

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/_branch.md` (decomposing the SV6 model from `sensemaking.md`: an **evidence layer** — capture[download-from-Telegram] + a **Proof record in Postgres** + a **blob-location indirection** + a **snapshot reference**[reuse the Task consensus snapshot] + **retention/erasure**; the proof is the auditability substrate for verdicts; distinct from `user_proofs`).

---

## Step 1–3 — Coupling Map (with top-down + bottom-up validation)

**Atoms (bottom-up, irreducible):** the capture trigger (enable `PROOF_UPLOAD_ENABLED`; the bot submit-handler) · the Telegram video → `file_id` · the download (`file_id` → bytes; the `getFile` cap) · the Proof record (jump FK · expected-outcome-ref · locator + storage_backend · content_hash · captured_at) · the blob store (the locator indirection: bytea / file_id / object-store) · the expected-outcome reference (→ the Task consensus snapshot) · the retention/erasure policy · the Postgres backend (the `DATABASE_URL` swap).

**The seams that bound the concept (interfaces out):**
- **UP — the verification component + the dispute path:** they **consume** the proof (judge it / review it); producing the verdict is the verification component's, the dispute resolution is settlement's. This concept **provides** the evidence, it doesn't judge it.
- **The expected-outcome source — the clarifier/Task consensus snapshot:** **referenced**, not produced here (the clarifier produces it; this concept points at it).
- **The Jump:** the linkage target (exists).
- **External — the Telegram Bot API** (the file source, `getFile`) and **object storage** (the graduation blob backend).

```
   Telegram Bot API ──video/file_id──► [P1 capture + download] ──bytes──► [P3 blob-location indirection]
   (getFile, ~20MB cap, EXTERNAL)            │ writes the Proof          │ storage_backend + locator
                                             ▼                          ▼ (bytea / file_id / object-store)
                                       [P2 Proof record (Postgres)] ◄── locator
                                             │ jump_id FK · hash · captured_at
                                             ├──expected_outcome_ref──► [P4 snapshot reference] ──► Task consensus snapshot (clarifier, OUT)
                                             │                                                       (Jump → Task)
   [P6 Postgres backend (DATABASE_URL swap)] ── the substrate P2/P3/P4 sit on
   [P5 retention / erasure] ── operates on stored Proofs ──► (erase bytes via P3, keep metadata in P2)
                                             │
                                             ▼ (read by) verification component + dispute path (UP, OUT)
```

- **Strong coupling kept inside a piece:** enable-upload + intercept + download (the capture flow can't be split — you intercept *in order to* download) → P1. The Proof table fields + the migration + immutability (the record's shape) → P2. The `storage_backend` + `locator` read/write (the swappable blob abstraction) → P3.
- **Boundaries cut at low coupling:** the **blob indirection (P3)** is cleanly separable from the **Proof record (P2)** via the `locator` — the record holds a pointer, the indirection resolves it; this is the seam that makes the blob location swappable. The **snapshot reference (P4)** is a thin reference + the editable-task decision, separable from the record. The **retention/erasure (P5)** operates *on* stored proofs, separable.
- **Bottom-up check:** the atoms group into these pieces; the `locator` indirection (P3) is correctly a seam (not folded into P2). Top-down ↔ bottom-up **agree → HIGH confidence**, except **P1's download** rests on the Telegram `getFile` ~20MB cap (an external constraint) — flagged MED.

---

## Step 4 — Question Tree (the buildable pieces)

**P1 — The capture flow.** *How does the dropped recording get captured before it's lost?*
- Verify: [ ] enable the stubbed upload (`PROOF_UPLOAD_ENABLED`) · [ ] intercept the Telegram video at submit (the bot handler; sets `Jump.status=SUBMITTED`, `submitted_at`) · [ ] **download the bytes** (`file_id` → bytes — do NOT keep the transient `file_id` as durable storage) · [ ] handle the **`getFile` ~20MB cap** (a local Bot API server / MTProto, or a recording-length cap) · [ ] write via P3 + create the Proof record (P2) · [ ] content-hash the bytes at capture.
- *Launch:* intercept + download + store. *Leaner alt:* the operator forwards the video to a channel by hand (the rejected simpler form). *Graduates:* larger recordings via the local Bot API server.

**P2 — The Proof record (the Postgres model).** *How is the proof represented, linked, and made durable + immutable in Postgres?*
- Verify: [ ] a new **`Proof` table** (distinct from the identity-KYC `user_proofs`): `jump_id` (FK) · `expected_outcome_ref` · `recording_locator` + `storage_backend` · `content_hash` · `captured_at` · `erased_at` (nullable) · [ ] **write-once / immutable** (no updates to the recording/hash after capture) · [ ] a migration · [ ] one-proof-per-jump (or one-to-many for resubmissions).
- *Launch:* the `Proof` table + migration. *Leaner alt:* add columns to `Jump` (rejected — the proof is a distinct entity). *Graduates:* a richer evidence schema.

**P3 — The blob-location indirection (the storage backend).** *Where do the recording bytes live, swappably?*
- Verify: [ ] a **`storage_backend` + `locator`** abstraction — write(bytes) → locator, read(locator) → bytes · [ ] launch backend (bytea-in-Postgres for short recordings, OR a local/object store — the load-bearing OPEN) · [ ] the **object-storage graduation is a backend swap** (the locator becomes an S3/R2 key; NO model change) · [ ] erase(locator) for P5.
- *Launch:* one backend behind the indirection. *Leaner alt:* hard-code the launch backend (lose the swappability — rejected). *Graduates:* managed object storage (volume/compliance) — a `storage_backend` flip.

**P4 — The expected-outcome reference (the snapshot reuse).** *How is the expected outcome captured — by reference, not duplicate?*
- Verify: [ ] `expected_outcome_ref` **references the Task's existing clarifier consensus snapshot** (via `Jump → Task`) — NOT a per-Jump duplicate · [ ] **point-in-time immutability** holds because the Task snapshot is frozen at launch · [ ] **the editable-task caveat**: IF tasks become editable post-launch, snapshot the slots at submit-time (a per-Jump copy) instead.
- *Launch:* reference the Task snapshot. *Leaner alt:* duplicate the slots on the Proof (rejected unless tasks editable). *Graduates:* n/a.

**P5 — The retention / erasure policy.** *How long is the proof kept, who can see it, and how is it erased?*
- Verify: [ ] **retain until the dispute window closes** (couples to settlement's two-phase-hold-window ≥ dispute-window) at minimum; longer for compliance · [ ] **access-control** (the recording is personal data — operator / dispute only) · [ ] **erase-bytes-keep-metadata** on window-expiry or legal request (erase via P3's `erase(locator)`; keep the Proof row's metadata + `content_hash` + set `erased_at`) · [ ] the **managed-object-storage compliance graduation**.
- *Launch:* a retention rule + erase. *Leaner alt:* keep-forever (rejected — GDPR). *Graduates:* automated retention sweeps + the compliance object-store.

**P6 — The Postgres backend swap.** *How does the project move from SQLite to Postgres (the user's stance)?*
- Verify: [ ] set `DATABASE_URL` to a `postgres://` URL — the engine **already branches** on `_is_sqlite`, so no engine rewrite · [ ] verify the migrations run on Postgres (the initial schema + the new `Proof` migration) · [ ] use **`jsonb`** for any snapshot/slot storage; FK-integrity for the `Jump` link · [ ] keep SQLite usable for local/CI tests (the branch stays).
- *Launch:* the `DATABASE_URL` swap + a Postgres instance + migration verification. *Leaner alt:* stay on SQLite (rejected — the user's stance). *Graduates:* Postgres scaling (read replicas, etc.).

---

## Step 5 — Interface Map

| Source → Target | What flows | Direction |
|---|---|---|
| Telegram Bot API → P1 | the uploaded video (`file_id` → downloaded bytes) | one-way (in, external) |
| P1 capture → P3 blob | write(bytes) → a locator | one-way (write) |
| P1 capture → P2 record | create the Proof row (jump FK, hash, captured_at, locator+backend) | one-way (write) |
| P2 record → P4 snapshot-ref | `expected_outcome_ref` | one-way (holds) |
| P4 snapshot-ref → Task snapshot (OUT) | references the Task consensus snapshot (via `Jump → Task`) | one-way (read, the seam) |
| P2 record → P3 blob | `recording_locator` + `storage_backend` (resolve to bytes) | one-way (pointer) |
| P5 retention → P3 + P2 | `erase(locator)` + set `erased_at` / keep metadata | one-way (call) |
| P6 Postgres → P2/P3/P4 | the substrate (the `DATABASE_URL` engine) all records/jsonb sit on | substrate |
| P2 / P3 → verification + dispute (UP, OUT) | the proof (recording + expected-outcome) to judge / review | one-way (read, the seam) |

**Hidden-coupling (assumptions) check:** (a) **the locator indirection (P3) is the seam that makes the blob location swappable** — P2 holds a `locator` + `storage_backend`, never the bytes directly (except when the backend IS bytea); this is what makes "Postgres from the beginning" + the object-store graduation coexist. (b) **download-at-capture (P1) closes the loss window** — the proof must not depend on the transient `file_id` (P3 stores downloaded bytes, not the file_id, except if the launch backend is explicitly file_id-with-its-risk-accepted). (c) **the snapshot is referenced not duplicated (P4)** — depends on the Task snapshot being frozen (true today); the editable-task caveat is the named exception. (d) **retention couples to settlement** — P5's window ≥ settlement's dispute window. (e) **the Proof is distinct from `user_proofs`** — P2 is a new table, not an extension of the identity-KYC one.

---

## Step 6 — Dependency Order

- **Tier 0 (substrate):** **P6** (the Postgres backend — the `DATABASE_URL` swap everything sits on) + **P2** (the Proof record/model + migration) + **P3** (the blob-location indirection — the storage abstraction the record's `locator` uses).
- **Tier 1 (the core):** **P1** (capture + download) ← writes via P3 + creates P2 · **P4** (the snapshot reference) ← P2 (the record holds the ref).
- **Tier 2:** **P5** (retention / erasure) ← P2 + P3 (operates on stored proofs).

No circular dependencies. Critical path: **P6 → P2 + P3 → P1 (+ P4) → P5** — backend → record + blob-abstraction → capture → retention. The verification/dispute consumers, the clarifier/Task snapshot, the Telegram Bot API, and object storage are interfaces out.

---

## Step 7 — Self-Evaluation

**Minimum (3):**
- **Independence — PASS.** Each piece works via its interfaces; the `locator` indirection (P3) is the explicit seam separating the record (P2) from the bytes; the snapshot reference (P4) is a thin pointer to an out-of-scope source.
- **Completeness — PASS.** Covers capture + the record + the blob indirection + the snapshot reference + retention/erasure + the Postgres swap. The **verification logic**, the **clarifier**, and the **dispute resolution** are correctly interfaces out, per the `_branch` NOT-list — not gaps.
- **Reassembly — PASS.** The Jumper uploads a recording → P1 intercepts + downloads + hashes → P3 stores the bytes (returns a locator) → P2 creates the Proof row (jump FK, locator, hash, the expected-outcome-ref via P4 → the Task snapshot) → later the verification/dispute path reads the proof; P5 retains then erases. The evidence layer reconstructs; "Postgres from the beginning" + the object-store graduation both hold via P3+P6.

**Determination-mechanism check:** the runtime determinations — "which storage backend? (bytea/file_id/object-store)" → P3 (the `storage_backend`/`locator`); "reference-vs-copy the snapshot?" → P4 (the editable-task caveat); "is the proof past retention → erase?" → P5 — each has an explicit piece. Not missing.

**Full (4 more):**
- **Tractability — PASS (notes):** P4/P6 are small; P2/P3/P5 are single-focus; **P1 (capture + download — Telegram file handling + the `getFile` cap) is the heaviest** — a coherent piece; may recursively decompose at build time (the large-recording handling).
- **Interface clarity — PASS.** All cross-piece flows + the four seams (verification/dispute-out, the Task-snapshot-source, the Telegram-API-in, object-storage) + the five hidden-coupling spots are explicit.
- **Balance — PASS (lean):** P1 carries more than the rest — honest, since capturing the currently-dropped recording (Telegram file handling + the size cap) is the genuine new work; P2/P3/P6 reuse existing patterns (models, migrations, the engine branch).
- **Confidence — PASS.** Top-down SV6 sub-systems ↔ bottom-up atoms agree; the MED is P1's `getFile` ~20MB external cap (the local-Bot-API / length-cap fallback is named).

**Verdict: PROCEED to Innovation.** Proof capture + storage decomposes into 6 pieces around one idea — *capture the dropped recording + reference the expected outcome, as immutable evidence, with the Postgres record split from a swappable blob backend.* Innovation should focus on (a) the heaviest piece P1 (capture + the `getFile` cap) + P3 (the indirection — the key simplification), and (b) emergent simplifications (e.g. the `storage_backend`+`locator` indirection makes the whole blob-location debate a deferred backend-swap; the snapshot-reuse makes the snapshot nearly free; the proof unblocks settlement's FP-d auditability; "Postgres from the beginning" is a near-free swap because the engine already branches).
