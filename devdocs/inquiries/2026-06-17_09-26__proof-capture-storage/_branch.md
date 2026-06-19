# Branch: Proof Capture + Storage

## Source Input

The user's raw request, preserved verbatim (also in `articulate_simple.md`'s `## User Input`):

```text
Proof capture + storage — persist the uploaded recording (today it is dropped) plus a snapshot of the task's expected outcome (the clarifier's cleaned-up task slots). Launch: store the file plus the snapshot, linked to the jump. Simpler: forward the recording to a private Telegram channel (no storage system). Graduates: managed object storage when volume/compliance needs it.


lets dive deep into this, i think we should use postgresql even from beginning for storage btw
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** Item A — "Deep-dive proof capture + storage (capture the dropped recording + the clarifier-slots snapshot, linked to the jump; PostgreSQL from the beginning)"
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Item A (literal-statement):** "Proof capture + storage — persist the uploaded recording (today it is dropped) plus a snapshot of the task's expected outcome (the clarifier's cleaned-up task slots). Launch: store the file plus the snapshot, linked to the jump. Simpler: forward the recording to a private Telegram channel (no storage system). Graduates: managed object storage when volume/compliance needs it. Now dive deep into this; use PostgreSQL from the beginning for storage."

**What KIND of ask this is (MQ1, verdict-axis — preserved as ambiguities):**
- `deliverable kind`: fully **specify** the concept **vs** **decide** the open sub-questions (what "use Postgres" means for a video blob — blob-in-Postgres vs metadata-in-Postgres-blob-elsewhere; the capture mechanism for the currently-dropped recording; the snapshot's content/format; the retention/compliance policy) **vs** **decompose** to buildable pieces **vs** **stress-test** the integrity/loss/compliance failure modes.
- `"proof capture + storage" scope`: the **capture** (intercept the dropped recording) **vs** the **storage** (persist the file + the snapshot) **vs** the **snapshot** (the clarifier-slots expected-outcome record) **vs** the **linkage** (to the jump) **vs** the **backend** (PostgreSQL) **vs** all.

**What action-endpoint is plausible (MQ3, intent-axis WHAT — preserved as ambiguities):**
- a **design spec covering the nuances** **vs** a **storage-architecture decision** (precisely what "use Postgres from the beginning" means for a potentially-large video file) **vs** a **build decomposition** **vs** an **integrity/compliance-risk map**;
- `which part`: the **capture** **vs** the **storage** **vs** the **snapshot** **vs** the **linkage** **vs** the **backend**;
- `the "use PostgreSQL from the beginning" reading` (**load-bearing sub-ambiguity**): store the **blob IN Postgres** (bytea / large-object) **vs** **Postgres-for-metadata + the blob elsewhere** (a Telegram `file_id` reference / filesystem / object storage) **vs** **Postgres-replaces-SQLite project-wide** — materially different builds.

## Goal

**Deliverable shape (Deconstruct):** a **deep design spec of proof capture + storage** — a **capture flow** (intercept the uploaded recording), a **storage model** (the recording blob + the expected-outcome snapshot, linked to the jump), the **snapshot format** (a point-in-time copy of the clarifier's cleaned-up slots), a **retention/compliance policy**, and the **PostgreSQL backend decision** (incl. the blob-in-Postgres-vs-pointer sub-decision). Bounds: the capture + persistence layer; **serves** the verification component (provides the proof it judges) + the dispute/audit need; **consumes** the clarifier's slots (the snapshot) + the uploaded recording; **excludes** the verification logic + the clarifier + re-deciding the stance.

**What motivations a good answer might serve (MultiDepth WHY-axis — preserved as ambiguities):**
- `evidence-integrity / trust` — the proof (the recording + the expected-outcome snapshot) is the EVIDENCE behind the verified/rejected verdict; today it is *dropped*, so the verdict rests on nothing retainable. The settlement finding's FP-d (verdict-trustworthiness) depends on this evidence existing.
- `dispute-resolution / accountability` — a Launcher disputing a payout, or a Jumper disputing a rejection, needs the recording + what-was-expected to adjudicate; proof storage is the dispute substrate.
- `compliance / liability` — persisting proof of what was done (and what was asked) is a liability/compliance need (the user named "compliance" in the graduation trigger).
- `point-in-time immutability` — snapshotting the clarifier's cleaned-up slots *at the time of the task* freezes "what was expected," so a later slot-change doesn't retroactively alter what the Jumper was judged against.
- `ship-readiness` — capturing the currently-dropped recording is a prerequisite for the verification loop to mean anything.

**Context a good answer needs (MQ2, context-need — preserved as ambiguities):**
- `verdict`: the settled frame + project state — **the clarifier** produces the cleaned-up slots (the snapshot SOURCE — the clarifier's `effective_slots`); **the `Jump` model exists** (`JumpStatus.VERIFIED/REJECTED`) — the proof links to it; **the recording is uploaded today but DROPPED** (likely a Telegram video message to the bot → a `file_id`); **the verification component** consumes the proof to produce the verdict; **the settlement finding's FP-d** flagged verdict-trustworthiness — the proof is the evidence behind it; **the project currently uses SQLite** — "PostgreSQL from the beginning" is a backend shift.
- `kinds`: whether the deliverable is a written spec, a resolved decision-set, or a storage schema + the capture flow + the snapshot format + the retention policy.
- `stance`: the storage backend — **PostgreSQL** (the user's explicit stance), and within it, **blob-in-Postgres vs Postgres-metadata + blob-elsewhere**; the simpler-Telegram-forward (rejected) vs the managed-object-storage graduation.

**Negative spec — what would explicitly fail (MQ4, boundary-axis):**
- the **simpler Telegram-channel-only-no-storage path** — explicitly the *simpler* form the user is NOT choosing (they want real storage + Postgres);
- the **verification LOGIC** (HOW verified/rejected is produced from the proof — the verification component, separate/downstream); proof storage *provides* the evidence, it doesn't *judge* it;
- the **clarifier** (which produces the slots — the snapshot SOURCE, upstream); proof storage *snapshots* the slots, it doesn't *produce* them;
- **re-deciding** the launch stance or the maturity-staging frame.

## Considered Articulations

The downstream pipeline operates over this set, not over one chosen reading.

- **Item A — "Deep-dive proof capture + storage":**
  1. **Design-spec-with-nuances (literal):** specify proof capture + storage fully — the capture flow, the storage model (recording + snapshot, linked to the jump), the snapshot format, the retention policy — on PostgreSQL.
  2. **Storage-architecture-decision-first:** decide what "use PostgreSQL from the beginning" means for a video blob — blob-in-Postgres (bytea / large-object) vs Postgres-metadata + the blob elsewhere (a Telegram `file_id` / filesystem / object storage) — because that decision shapes the whole build.
  3. **Evidence-integrity-first:** design proof storage as the immutable evidence behind the verdict — the recording + a point-in-time snapshot of the expected outcome, tamper-evident, retained for dispute/audit; the rest follows.
  4. **Capture-mechanism-first:** solve the "recording is dropped today" problem — how the uploaded recording is intercepted and persisted before it's lost (likely a Telegram video message → a `file_id`) — then the storage.
  5. **Build-decomposition:** decompose into the capture/intercept, the blob storage, the snapshot record, the jump-linkage, and the retention/compliance policy — with interfaces and dependency order.
  6. **Minimal-throwaway:** specify the leanest real-storage form (a Postgres row: the blob-or-a-pointer + the snapshot JSON + the jump FK) and name precisely when it graduates to managed object storage.

## Scope Check

**Question covers goal.** The question (deep-dive proof capture + storage — capture the dropped recording + the clarifier-slots snapshot, link to the jump, persist on Postgres) maps onto the deliverable bounds (a capture + persistence design spec serving the verification + dispute/audit need, within the settled frame).

**Specific-vs-pattern check:** the input names a specific concept (proof capture + storage) with a specific sketch (recording + snapshot · linked-to-jump · Postgres · the Telegram-forward simpler form · the object-storage graduation) + an explicit backend stance (PostgreSQL from the beginning). Read as the **concept itself, fully** — capture + storage model + snapshot + linkage + retention + the Postgres architecture — treating the sketch + the stance as the starting point, not the scope ceiling.

**Two open axes preserved (not resolved here):**
- **deliverable-shape** — spec-with-nuances vs storage-architecture-decision vs evidence-integrity-first vs capture-mechanism-first vs decomposition vs minimal-throwaway;
- **the storage-architecture sub-decision** — given the Postgres stance: the recording blob IN Postgres (bytea / large-object) vs Postgres-metadata + the blob elsewhere (Telegram `file_id` / filesystem / object storage) — coupled to the capture mechanism (the dropped recording likely arrives as a Telegram `file_id`).

## Synthesis Trigger

This inquiry designs the **evidence/proof layer** beneath the verification verdict; it inherits load-bearing commitments from prior outputs its design depends on (MQ2's verdict sub-axis named them as needed context).

- `devdocs/inquiries/2026-06-16_11-45__card-resolution-fold-in/finding.md` — the clarifier persists a **consent snapshot** (the approved card / `effective_slots`) at approval. The proof's "snapshot of the task's expected outcome (the clarifier's cleaned-up slots)" overlaps this — **is the proof snapshot the same as the clarifier's consent snapshot, or a separate point-in-time capture?** (re-test reuse-vs-duplicate.)
- `devdocs/inquiries/2026-06-17_06-41__settlement-payout-refund/finding.md` — the settlement finding's open **FP-d (verdict-trustworthiness)**: auto-release safety is gated on the verdict being trustworthy. The proof is the **evidence that makes a verdict auditable/disputable** — **does proof-storage resolve part of settlement's verdict-reliability open question?**
- (transitive) `devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md` — the settled frame + the maturity-staging (the user's Postgres-from-the-beginning stance overrides the simpler-Telegram path).

CONCLUDE will require an `## Inherited Commitments Re-test` section. Sensemaking and Critique must actually re-test these — in particular: (a) is the **proof's expected-outcome snapshot** the same artifact as the **clarifier's consent snapshot** (reuse) or a distinct point-in-time proof-record (duplicate-with-a-reason)? (b) does **proof-storage resolve part of settlement's FP-d** (the proof = the auditable evidence the verdict-reliability signal needs)? (c) does the user's **PostgreSQL-from-the-beginning** stance hold for a *video blob* (the blob-in-Postgres vs metadata+pointer sub-decision), and how does it sit against the project's current SQLite?
