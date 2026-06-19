---
status: active
model: claude-opus-4-8[1m]
effort: high
impacted_by: devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md
---
# Finding: Proof Capture + Storage

## Question

Crowdjump is a Telegram-based marketplace where task posters (**Launchers**) pay verified humans (**Jumpers**) in crypto to do small digital tasks, with completion verified by a **screen recording**. The verdict on a recording (verified / rejected) is what releases the money — but right now the recording itself is **thrown away**: the proof-upload path is stubbed (`PROOF_UPLOAD_ENABLED = False`, "stubbed until the verification component lands"). So a verdict is rendered against evidence that no one keeps.

The question: **how should proof capture + storage work** — persist the uploaded recording (today dropped) *plus* a snapshot of the task's expected outcome (the cleaned-up task slots the **clarifier** produced), linked to the **Jump** (a Jumper's participation in a task)? The user added an explicit constraint: **use PostgreSQL from the beginning** for storage (the project currently runs on SQLite). The sketch's simpler form — forward the recording to a private Telegram channel with no real storage — is the path the user is *not* taking; managed object storage is the named future graduation.

The goal was a capture + persistence design spec serving five things: **evidence-integrity** (the proof is the trustworthy record behind the verdict), **dispute-resolution** (a Launcher contesting a payout, or a Jumper contesting a rejection, needs the recording + what-was-expected), **compliance** (retaining proof of what was done and asked is a liability need), **point-in-time immutability** (freeze what-was-expected so a later task edit can't retroactively change what the Jumper was judged against), and **ship-readiness** (capturing the dropped recording is a prerequisite for the verification loop to mean anything).

## Update (2026-06-18) — Reconciled with the Telegram-bot-architecture inquiry

A later inquiry, `devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md`, confirmed (in code) the architecture this finding assumed and **resolved this finding's one open capture constraint**. Two points carry back here:

- **The architecture:** the Telegram bot is a **thin frontend (a pure API client)**; all logic lives in our **backend**. The platform self-hosts a **Telegram gateway** (the Local Bot API Server) that handles **Telegram I/O only** — incoming messages + files, outgoing bot messages — and **removes the ~20MB file-download cap**. (The gateway does not touch the TON rail's on-chain crypto sends.)
- **What it resolves here:** the Telegram `getFile` ~20MB cap that the capture sections below treat as an open hole is now **closed** by the gateway — this is the resolution of this inquiry's route-map item **R8 (the getFile-cap capture fallback)**. So a **recording-length cap is no longer required** for any Telegram limit (a size bound stays *optional*, only to keep the bytea blob small). And "capture downloads the bytes" is realized concretely: the gateway lands the file on a **shared volume**, the bot forwards only a file **reference**, and the **backend reads the bytes directly** from that volume → content-hash → bytea-in-Postgres. The body below is preserved as written; where it presents the cap as unresolved, read it through this note.

## Finding Summary

- **The core reframe:** proof capture + storage is the **standard "attachment" pattern** applied to task-completion evidence — a database **record** (the truth) + a pluggable **blob service** (the bytes) + **content-addressing** (a hash), exactly the shape Rails ActiveStorage / Django-storages use. This dissolves the "scary video-blob-in-a-database" worry.

- **The record is the truth; the blob is a replaceable attachment.** A **Proof record in PostgreSQL** holds the linkage (a foreign key to the `Jump`), a reference to the expected outcome, a content-hash, and a timestamp. The recording **bytes** sit behind a `storage_backend` + `locator` **indirection** — so the record is the durable truth, and *where the bytes physically live* becomes a swappable, deferrable decision.

- **This is how "PostgreSQL from the beginning" and the object-storage graduation coexist.** The *record* is in Postgres from day one (a clean win — and a near-free swap, because the engine already branches on `DATABASE_URL`). The *bytes'* launch location is the one open sub-decision; the indirection means the object-storage graduation is a **backend swap with zero model change**.

- **The launch blob location — DECIDED: bytea-in-Postgres.** Where the recording *bytes* live at launch was the one decision the user's stance left open; the user confirmed **bytea-in-Postgres** (`storage_backend = "postgres_bytea"`) — the literal reading of "use Postgres for storage," the bytes inside the database. This is durable and single-system; the trade-off accepted is potential Postgres backup-bloat if recordings grow large, mitigated because the `storage_backend` + `locator` indirection keeps the object-storage swap free (a config flip, zero model change). A recording-length (or size) cap is **optional** at launch — useful to keep the per-row bytea blob small, but **no longer required for any Telegram download limit** (the self-hosted Telegram gateway removes that cap — see the Update note above).

- **The expected-outcome snapshot is free.** The `Task` already stores the clarifier's **consensus snapshot** (the approved slots, frozen at launch). The proof **references** it (via `Jump → Task`) rather than duplicating it — so the snapshot half costs nothing.

- **Capture downloads the bytes; it does not keep the Telegram pointer.** The recording arrives as a Telegram video → a `file_id`, but a `file_id` is a transient pointer to *Telegram's* store (it can expire/change). Evidence that may need to settle a dispute weeks later must own its bytes, so capture **downloads** them and **content-hashes** them. (The Telegram `getFile` ~20MB download cap that capture would otherwise hit is **resolved** by the self-hosted Telegram gateway adopted in the telegram-bot-architecture inquiry — so capture is no longer constrained by it, and the recording-length cap becomes optional.)

- **The proof is the auditability substrate that settlement was missing.** A prior inquiry (settlement) left open whether a verdict is trustworthy enough to auto-release money on (its "FP-d"). Retained proofs make every verdict **auditable and disputable** — replay the recording against the expected outcome. The proof doesn't make a verdict *reliable*, but it is the **necessary substrate** for both dispute adjudication and the eventual false-verified-rate measurement that would gate safe auto-release.

- **Evidence is write-once and short-lived: kept only through the dispute window, then deleted outright.** The recording is held just long enough to settle any dispute (coupled to settlement's two-phase-hold window), then the **proof is deleted** (record + bytes) — a live dispute or legal hold freezes that proof's deletion. No long-term audit tombstone is kept (out of scope). Prompt deletion keeps stored volume low and roughly constant — which is exactly what keeps **bytea-in-Postgres viable long-term** (the database never accumulates a video archive).

- **A few honest scopings:** an (optional) content-hash would prove *storage-integrity* (the stored file equals the captured file), **not** that the recording is *genuine* (that is the verification component's job) — and it is not load-bearing for this scope. The task-completion Proof is **distinct** from the existing `user_proofs` table (which is identity-KYC). And "Postgres from the beginning" is near-free in *code* but carries real *operational* cost (running and backing up Postgres) the user has opted into.

## Finding

### Why this layer matters, and where it sits

Settlement releases money on a verdict; the verdict is rendered on a recording; and today that recording is dropped. So the evidence the entire money loop ultimately rests on is, right now, discarded the moment it arrives. This inquiry builds the layer that keeps it. It sits *upstream* of the verdict (it provides the evidence the verification component judges) and *upstream* of disputes (it provides what a contested payout is adjudicated against).

### The reframe: the standard "attachment" pattern

"Store a video file plus a snapshot on Postgres" sounds like it forces an awkward choice — put a multi-megabyte video blob inside a relational database, or don't. The reframe dissolves the dilemma: this is the **standard attachment pattern** that every web framework has a name for (Rails ActiveStorage, Django-storages). It has three parts:

1. A **record** in the database — the durable truth. Here: a `Proof` row with a foreign key to the `Jump`, a reference to the expected outcome, and a `captured_at`; the recording attaches via the blob backend. Write-once, and **deleted outright once its dispute window closes** (no tombstone — out of scope).
2. A **pluggable blob service** — where the bytes physically live, behind an interface (`write(bytes) → locator`, `read(locator) → bytes`, `delete(locator)`). The record holds a `storage_backend` + `locator`, never the bytes directly (except when the chosen backend *is* the database).
3. **Content-addressing** *(optional for this scope)* — a hash of the recording would give storage-tamper-evidence and de-duplication while the proof is held; it is not load-bearing here (the earlier idea of keeping the hash as a post-deletion audit tombstone is out of scope).

The load-bearing consequence is the inversion: **the record is the truth; the blob is a replaceable attachment.** The record stays the truth no matter where the bytes sit or whether they are later moved (and, at end-of-life, the whole proof is deleted). That is what makes the storage-location decision *deferrable*.

### What "PostgreSQL from the beginning" precisely means

The user's stance is firm: don't start on the throwaway Telegram-channel forward; use PostgreSQL from day one. The reframe lets that hold cleanly **for the record**: the `Proof` row, and the queryable `jsonb` it can carry, live in Postgres from the start. And the swap itself is near-free in code, because the project's database engine *already branches* on the `DATABASE_URL` setting (`_is_sqlite`) — moving to Postgres is a URL change plus running the (portable, Alembic) migrations, not an engine rewrite. (The operational cost of running and backing up Postgres is real, and is the user's deliberate choice; one build note: verify no SQLite-specific SQL leaked into queries.)

The one genuinely open sub-decision is **where the recording bytes live at launch.** Read most literally, "use Postgres for storage" means the bytes go *inside* Postgres as `bytea`. That is perfectly fine for short, start-small recordings — but a relational database is a poor home for large video blobs (backup bloat, memory pressure), which is presumably *why* the user also named managed object storage as the graduation. The indirection makes this a low-stakes, reversible decision: **default to bytea-in-Postgres at launch** (honoring the literal stance) if recordings are small, with the object-storage swap kept free by the `storage_backend` indirection. But because choosing object storage at launch would mean the bytes are *not* in Postgres — a subtle reinterpretation of the stance — **this should be surfaced to the user, not silently decided.** The recording-size distribution (currently unknown) is what should settle it.

### The snapshot is already there

The "snapshot of the task's expected outcome" sounds like new capture work, but it isn't: the `Task` model already stores the clarifier's **consensus snapshot** — the cleaned-up, approved slots, frozen at launch. A Jump is *against that task*, so the expected outcome the Jumper was judged against is reachable via `Jump → Task`. The proof therefore **references** that snapshot rather than duplicating it; the snapshot half of "proof capture + storage" costs essentially nothing. (Two caveats: if tasks ever become editable after launch, the proof must snapshot the slots at submit-time to preserve point-in-time immutability; and the build should verify the consensus snapshot captures the *full* expected outcome the verdict judges against — the slots plus any proof requirements — not a subset.)

### Capture: download the bytes, don't keep the pointer

The recording arrives as a Telegram video, which gives a `file_id`. It is tempting to store the `file_id` and treat Telegram as a free blob store — but a `file_id` is a transient pointer into *someone else's* storage; it can change or expire, and the file can be deleted. Evidence that may need to adjudicate a dispute weeks later cannot depend on that. So capture **downloads the bytes** at submit and content-hashes them; the `file_id` is only the transport.

Telegram's bot `getFile` API would otherwise cap downloads at roughly 20MB — for longer screen recordings, a hole in *capture* that re-creates the exact failure this concept exists to prevent (a lost recording). The telegram-bot-architecture inquiry **closed this**: the platform self-hosts a **Telegram gateway** (the Local Bot API Server), which removes the cap. With it, the mechanism is also cleaner than a re-download — the gateway lands the incoming file on a **shared volume**, the bot forwards only a file **reference** to the backend, and the **backend reads the bytes directly** from that volume (then content-hashes and stores them as bytea-in-Postgres). The recording-length cap is therefore optional — useful only to bound the bytea blob size, not to satisfy a Telegram limit.

### The cross-concept payoff: settlement's missing evidence

A prior inquiry (settlement) had to leave one thing open: a verdict is trusted but not independently verifiable, so it could not say *when* it is safe to auto-release money on a verdict without a human in the loop (its "FP-d"). Proof storage is the substrate that question was missing. Retained proofs make every verdict **auditable and disputable** — anyone can replay the recording against the referenced expected outcome. That does two things: it gives the dispute path (settlement's compensating-entry) something concrete to adjudicate, and it makes the **false-verified rate measurable** (audit a sample of proofs by re-judging them) — which is exactly the signal settlement needs to graduate to auto-release. To be precise: the proof is *necessary* for both, but it is not *sufficient* on its own — re-judging is a separate downstream activity; storing the proof just makes it possible at all.

### Lifecycle: write-once, retained, erasable

The proof is **write-once** (evidence must not change after capture). It is **retained only through its dispute window** — which is the settlement two-phase-hold window (the period where a payout can still be contested and clawed back) — and then the **proof is deleted outright** (the record *and* the bytes). A **live dispute or a legal hold freezes** that specific proof's deletion until it resolves; everything else deletes on the normal schedule. No metadata/hash tombstone is kept after deletion (out of scope). The trap to avoid: do *not* delete on "task verified/paid" — a dispute can fire *after* payment, so the dispute window, not the verdict, is the deletion trigger.

This short, bounded retention is what makes **bytea-in-Postgres viable long-term**: because proofs are deleted promptly after their window, the database holds only in-flight + recently-settled recordings — a small, roughly-constant volume, not a growing archive — so the "blobs bloat Postgres" concern never materializes, and the object-storage graduation may never be needed. At launch this lifecycle is light (retain through the window, basic access-control, delete); a full legal-grade chain-of-custody (sealing, access logs, longer compliance retention) is the graduation.

### The buildable pieces

The layer decomposes into six pieces: the **capture flow** (enable the upload, intercept, download, hash), the **Proof record** (the Postgres model + migration, distinct from `user_proofs`), the **blob-location indirection** (the `storage_backend` + `locator` service), the **expected-outcome reference** (reuse the Task snapshot), the **retention/erasure policy**, and the **Postgres backend swap**. The companion route-map (`routelister.md`, kept in this inquiry's folder) enumerates these plus the sharpening routes as 11 typed onward routes.

## Inherited Commitments Re-test

This inquiry designs the evidence layer beneath the verification verdict; its `_branch.md` declared a Synthesis Trigger because it inherits commitments from prior outputs its design depends on. Each was re-tested.

- **Commitment:** The clarifier persists a consensus/consent snapshot (the approved slots / `effective_slots`) at approval.
  - **Source:** `devdocs/inquiries/2026-06-16_11-45__card-resolution-fold-in/finding.md`.
  - **Re-test status:** RE-TESTED — commitment confirmed; reused by reference.
  - **Evidence:** The `Task` model stores this consensus snapshot in code. The proof's expected-outcome **references** it (via `Jump → Task`) rather than duplicating it, because the task's slots are frozen at launch and the Jump is against that task. The commitment is not just preserved; it is what makes the snapshot half of this concept free. (Caveat: a per-Jump copy is required only if tasks become editable post-launch.)

- **Commitment:** A verdict's trustworthiness (settlement's FP-d) is the open question gating safe auto-release.
  - **Source:** `devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/finding.md`.
  - **Re-test status:** RE-TESTED — partially resolved.
  - **Evidence:** Proof storage does not make a verdict *reliable*, but it makes every verdict **auditable and disputable** — the necessary substrate for both the dispute path and the false-verified-rate measurement FP-d needs. The re-test sharpened the claim: the proof is *necessary, not sufficient* — re-judging a proof sample is a separate downstream activity. This inquiry therefore *advances* settlement's open question rather than closing it.

- **Commitment:** The settled launch frame and its maturity-staging (launch on the lean form, graduate later).
  - **Source:** `devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md`.
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised.
  - **Evidence:** The user's "PostgreSQL from the beginning" **overrides** the sketch's simpler-Telegram-channel form (the lean form is rejected here). The object-storage graduation is preserved — but re-framed as a **backend swap** (via the `storage_backend` indirection) rather than a re-architecture. The maturity-staging holds; the specific lean-launch step is replaced by a Postgres-backed one at the user's instruction.

## Next Actions

### MUST

- **What:** Build the Tier-0 substrate — the `Proof` record (a new Postgres table, distinct from `user_proofs`: `jump_id` FK, `expected_outcome_ref`, `recording_locator` + `storage_backend`, `captured_at`; `content_hash` optional; write-once) + the blob-location indirection (the `storage_backend` + `locator` service) + the Postgres backend swap (`DATABASE_URL`).
  - **Who:** the backend (a model + a migration + a storage interface).
  - **Gate:** condition-bound — the record + the blob abstraction + the backend everything else writes to.
  - **Why:** it is the durable substrate; the indirection is what lets "Postgres from the beginning" and the object-storage graduation coexist.

- **What:** Implement the launch blob backend = **bytea-in-Postgres** (`storage_backend = "postgres_bytea"`; the recording bytes stored in the database) behind the indirection — DECIDED by the user. Keep the object-storage backend a config flip away.
  - **Who:** the backend.
  - **Gate:** condition-bound — part of the blob-location indirection; bytea is the launch backend.
  - **Why:** honors the user's literal "Postgres from the beginning"; the indirection keeps the object-storage graduation free; pair with an optional recording-size bound to keep per-row blobs small.

- **What:** Build the capture flow — enable `PROOF_UPLOAD_ENABLED`, intercept the Telegram video at submit, get its **bytes** (not the `file_id`), content-hash, write the Proof. Ingest via the **self-hosted Telegram gateway** (decided in the telegram-bot-architecture inquiry): the gateway lands the file on the shared volume and the backend reads the bytes directly (the bot forwards only a file reference). The `getFile` ~20MB cap is resolved by the gateway — no recording-length cap is required for it.
  - **Who:** the backend (the bot submit-handler forwards the reference; the backend ingest endpoint reads + stores).
  - **Gate:** condition-bound — after the Proof record + indirection exist, and after the Telegram gateway + shared volume are stood up (see the telegram-bot-architecture finding's MUSTs).
  - **Why:** it closes the "dropped today" gap; the `getFile` cap is resolved by the Telegram gateway, so long recordings no longer create a capture hole.

- **What:** Wire the expected-outcome reference to the Task consensus snapshot, and verify that snapshot captures the *full* expected outcome the verdict judges against.
  - **Who:** the backend.
  - **Gate:** condition-bound — part of the Proof record.
  - **Why:** the snapshot is free (reuse, not duplicate), but it must be complete; if the verdict judges against more than the slots, reference (or snapshot) that fuller artifact.

- **What:** Build the retention/deletion policy — retain each proof through its dispute window (= the settlement two-phase-hold window), then **delete the proof outright** (record + bytes); a live dispute or legal hold freezes that proof's deletion; access-control (operator/dispute only). Delete on the dispute window closing, NOT on "task verified/paid."
  - **Who:** the backend (a scheduled deletion sweep + a per-proof hold flag).
  - **Gate:** condition-bound — before real recordings (personal data) are stored.
  - **Why:** the recording is personal data — short retention + outright deletion minimizes the privacy footprint AND keeps stored volume low, which is what keeps bytea-in-Postgres viable long-term (no growing video archive).

### COULD

- **What:** Consolidate, with the settlement concept, how retained proofs feed dispute adjudication and the false-verified-rate audit.
  - **Who:** a short design note across this finding and the settlement finding.
  - **Gate:** condition-bound — once the verification/dispute path is being designed.
  - **Why:** the proof is the necessary auditability substrate for settlement's FP-d; making the hand-off explicit avoids re-deriving it.
  - **Depends-on:** MUST item "the retention/erasure policy" (a proof must be retained to be audited). This COULD is GATED — do not act until retention is settled.

### DEFERRED

- **What:** Managed object storage for the recording bytes (a `storage_backend` flip).
  - **Gate:** observable — if recording volume or compliance ever makes bytea-in-Postgres untenable, OR object storage's durability/cost wins. (Note: prompt post-dispute-window deletion keeps stored volume low and roughly constant, so this graduation may never be needed — it is no longer a near-term pressure.)
  - **Why (if revived):** the named graduation; a pure backend swap thanks to the indirection.

- **What:** Retain-by-risk / verify-and-discard for low-risk tasks.
  - **Gate:** condition-bound — when retention liability (holding personal-data recordings) outweighs the dispute value for low-risk tasks.
  - **Why (if revived):** a privacy/compliance minimization; it trades disputability for reduced data-holding, so it stays deferred while disputes are the dominant concern.

## Reasoning

The headline architecture — the standard attachment pattern (a record + a pluggable content-addressed blob service + a referenced snapshot) — survived critique as the grounded core, and four independent generative lines converging on it (Rails ActiveStorage / Django-storages, git-LFS content-addressing, the "evidence triple" combination, and the record-is-truth inversion) is the main reason confidence is high. The critique's defense was decisive: strip away the two contingent costs (the Telegram `getFile` cap and the Postgres operational cost) and the core still stands — a Postgres Proof record + a pluggable blob service + a free referenced snapshot, grounded in the existing `Jump`, the Task consensus snapshot, and the engine's `DATABASE_URL` branch.

**What was rejected, and why:**

- **The simpler Telegram-channel-only-no-storage path** was killed by the user's own stance (use Postgres from the beginning) — and structurally, a Telegram channel is not durable evidence storage (a transient external store).

- **Duplicating the snapshot per-Jump** was killed: the Task consensus snapshot already exists and is frozen at launch, so the proof references it; duplicating would store the same bytes twice and risk divergence (the one exception: editable tasks).

- **Keeping the Telegram `file_id` as durable storage** was killed: a `file_id` is a transient pointer to Telegram's store; evidence must own its bytes, so capture downloads them.

- **Blob-in-Postgres baked into the model** was killed: a video blob is a poor relational fit at scale, and the indirection makes the location a swappable backend rather than a model commitment — which is what lets "Postgres from the beginning" and the object-storage graduation coexist.

- **Conflating with `user_proofs`** was killed: that table is identity-KYC; the task-completion proof is a different subject (a Jump's work), a new table.

**The corrections the critique forced** (carried into Next Actions) are the most important reasoning to preserve:

- The record-is-truth/blob-is-attachment split is elegant, but it must not silently reinterpret the user's stance — the launch-blob-location is surfaced to the user, defaulting to the literal bytea-in-Postgres reading.

- The "near-free Postgres swap" is true in code but not in operations; "download the bytes" is right but blocked by the `getFile` cap unless a fallback is specified; the content-hash is storage-integrity, not content-authenticity; and the FP-d payoff is the necessary substrate, not an automated reliability measurement.

## Open Questions

### Monitoring
- **The recording-size distribution** — how large task-completion recordings actually are. Observable once recordings flow. It settles the launch-blob-location (bytea-in-Postgres is tenable only for small recordings) and whether a recording-size bound is worth keeping to hold the bytea blob small. (The `getFile` cap itself no longer bites — the Telegram gateway removed it.)

### Blocked
- **The retention-window value** — the minimum retention couples to settlement's dispute window (the two-phase-hold window must be at least the dispute window). The exact value waits on the settlement/dispute design.

### Refinement Triggers
- **The launch blob location is DECIDED** (bytea-in-Postgres). It re-opens only if the recording-size distribution makes bytea untenable — which is the object-storage graduation below.
- **The object-storage graduation opens** when recording volume or compliance makes bytea-in-Postgres untenable (backup bloat) — a `storage_backend` flip, no model change.
- **The `getFile`-cap fallback is resolved** — the telegram-bot-architecture inquiry adopted the self-hosted Telegram gateway (the Local Bot API Server), which removes the ~20MB cap; capture ingests through it (the backend reads the file from the shared volume). A recording-size bound remains optional, useful only to keep the bytea per-row blob small.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
Proof capture + storage — persist the uploaded recording (today it is dropped) plus a snapshot of the task's expected outcome (the clarifier's cleaned-up task slots). Launch: store the file plus the snapshot, linked to the jump. Simpler: forward the recording to a private Telegram channel (no storage system). Graduates: managed object storage when volume/compliance needs it.


lets dive deep into this, i think we should use postgresql even from beginning for storage btw
```

</details>
