---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: operator verification workflow + UX

## Question

The staff dashboard's user-detail pane shows a user's verifications and attributes as **metadata only** — it deliberately withholds the encrypted KYC proof files (the ID photo, the selfie video), justified by data-minimization. The founder corrected that: **at the current stage, operators do the attribute extraction by hand** (an AI will take this over later, but humans do it for starters), so the operator *is* the extractor and *must* be able to see the uploaded proofs. The question: design **how an operator does this verification** — the founder sketched a card UI (a card per "Verification for X" with the bound task, mini-thumbnails of the uploaded proofs; click a thumbnail → a page where you watch the video/photo on the left and an editor on the right where you fill an attribute value, then save / flag / reject) — and the design matters extra because **task verification (ruling on a jumper's screen recording) will reuse a very similar view**.

The goal is **determine-the-design, not build** — turn the sketch into a buildable design, consolidating the existing verification system rather than re-opening it, honest about what's new versus what already exists, and honest about *when* it can be built.

## Finding Summary

- **The operator's real unit of work is the PROOF, not the verification.** A user uploads *proofs* (an ID, a selfie); the operator reads *attributes* off them (birth date, gender, country); those attributes *satisfy verifications* (age, gender) — which the system derives automatically. So the "Verification for X" card is the **goal/navigation** view, and the watch-and-fill detail is the **work** view, and they are deliberately different grains.

- **The detail editor shows the key(s) the selected proof can fill.** The founder's "is_married:" single-key sketch is the simple case (a marriage certificate yields one attribute). An ID photo yields several (birth-date + gender + country) — so the editor shows all the keys that one proof can fill, saved together in one action. The cards stay per-verification; the detail batches per-proof so the operator never re-watches the same ID under three cards.

- **The screen is a reusable component, not a one-off.** "Evidence on the left, action panel on the right, advance to next" is **one component with two configurations**: attribute-extraction (a KYC proof → a key/value form → save/flag/reject) and task-verdict (a jumper recording → a verified/rejected button). Building it once means task-verification retrofits onto it later — the strategic payoff the founder named.

- **The data-minimization correction is a scoping, not a reversal.** Two readers, two access levels: the casual *browse* (the existing user-detail pane) stays metadata-only; a separate, **gated and audited** *extraction* surface serves the actual proof bytes. The bytes stay encrypted at rest and are decrypted only when served to an authorized, logged operator. The principle holds; it gains a per-reader axis.

- **Most of the backend already exists.** Save (`verify_user`), reject, the video player, the write-target, the work queue, and decryption are all built. The genuinely-new work is: a proof-byte serving endpoint, a per-verification "card" projection, the new **flag** action, the derived task-bond, and the proof-view audit — plus the two-pane UI component. The actions are mostly wiring; the UI is the bulk.

- **The single most important caveat: this can't be built yet.** Proof upload is currently switched off (`PROOF_UPLOAD_ENABLED=False`) — there is no uploaded-proof data to extract. The extraction screen is the *last* link in a chain: **enable uploads → users upload proofs → then operators extract.** The design is ready; the build is gated on the upload path landing first.

## Implementation Status (built 2026-06-23, after this finding)

The design below was then **built** (routes R1–R7). The build surfaced one big correction to the finding's own cost estimate, and consolidated the design into concrete, tested code.

**The key discovery: most of the backend already existed.** The finding assumed the upload path and the operator actions were largely to-build. In fact `POST /verification/proofs` (`ingest_proof` → encrypted store), `record_consent`, the encrypted blob layer (`store_proof_bytes` / `read_proof_bytes`, decrypt-on-read), and the operator `POST /verification/{id}/verify` + `.../reject` endpoints were **already built**. So the real new work was two reads + one new action + a frontend — much less backend than the finding implied.

**What was built, by route:**

- **R1 — upload path (the activation gate):** confirmed already-built (endpoint + service + encrypted blob + consent). Its real gate is the self-hosted Telegram gateway + `PROOF_UPLOAD_ENABLED` (ops, not code). Added a dev seed `python -m db.seed_proof` that writes a real encrypted `UserProof` from a local file, so the workflow is testable now without the gateway.
- **R2 — the evidence-ruling component:** built as `evidenceRulingView(host, cfg)` in `fe-admin/app.js` — the reusable {evidence-pane + action-pane + next} shell, parameterized (byte-source / fields / submit-fn). Config A (extraction) is wired; config B (task-verdict, R9) is the deferred second instantiation.
- **R3 — byte-serving + audit:** `GET /admin/users/{id}/proofs/{proof_id}/bytes` → `read_proof_bytes` (decrypt-on-serve), operator-gated, audited (`verification.proof_viewed`). Bytes stay encrypted at rest. Tested.
- **R4 — the projection:** `GET /admin/users/{id}/extraction` → `extraction_view` — the proof↔verification↔attribute fold (`VerificationProofRequirement` + the attribute map) producing the per-verification cards + the union of editor keys. Tested.
- **R5 — actions:** save (`verify_user`) + reject were already wired; **flag** is the one new action — `flag_proofs` (uploaded → `flagged` + note) + `unflag_proofs` (the resurface half, so flag is non-terminal), `POST /verification/{id}/flag` + `.../unflag`, audited. `verify_user`/`reject_proofs` left untouched (a flagged proof is held, not silently consumed). No migration (status is a free-text string). Tested.
- **R6 — the derived task-bond:** `matching.constrained_fields(pf)` (the inverse of the matcher) + `extraction_view` scans open tasks' filters → which verifications each requires. No stored edge; advanced filters produce no bond (omit-where-unmappable). Tested.
- **R7 — the screens:** the per-verification **card list** (each card: verification + status + the clickable task-bond + its satisfying-proof thumbnails) → click a proof → the **2-pane detail** (the evidence-ruling component: watch left, fill right, Save / Flag / Reject / Return-to-queue). Lives in the gated user-detail extraction section.

**As-built grain note:** `verify_user` and `reject_proofs` are **per-user** (one save consumes all the user's uploaded proofs together). So the detail editor offers the *union* of attribute keys and one save records everything — slightly different from the finding's per-proof save sketch, but it's what the built action requires; the per-verification cards remain the navigation grain.

**What remains:** R9 (retrofit task-verdict onto the same component — config B, the cross-flow payoff) and the frontier routes (AI-flagging, the niche verification-type definition path, a finer `view_kyc_proof` capability). The whole watch-and-fill operator workflow is otherwise functional end-to-end, pending only real member uploads (the activation gate). Test count after the build: the full suite passes (343), with new tests for the byte-serving, the projection, flag/unflag (incl. the held-not-consumed property), and the derived bond.

---

## Finding

### Why this exists, and the one correction that drives it

The dashboard already shows, per user, which verifications they hold and what attributes are on file — as metadata. That was the right call for someone *browsing* users. But the founder pointed out a different reality: right now, *humans* (the founder, operators) perform the KYC extraction itself — they look at the uploaded ID and type in the birth date. The AI that will eventually do this doesn't exist yet. So the operator is not a browser; the operator is the **extractor**, and an extractor must see the actual documents.

That reframes "data-minimization" from a global rule into a **per-reader** rule: a browser sees metadata; an extractor sees the bytes (gated and audited). Everything below follows from that.

### The shape of the data (why the grain matters)

It's worth being precise about how the pieces relate, because the design hinges on it:

- A user uploads **proofs** — a government ID photo, a selfie video. Each proof has a type.
- An operator reads **attributes** off a proof — `birth_date`, `gender`, `country`.
- Attributes **satisfy verifications** — `birth_date` satisfies "age verified"; the system flips the verification automatically once the attribute is saved.

So the operator never directly "grants a verification." They fill in attribute values, and the verification is a *derived* consequence. This is why the founder's "Verification for X" card and the watch-and-fill detail are different grains: the **card is the goal** ("we want this user age-verified"), the **detail is the work** ("read the birth date off this ID"). One proof (an ID) can satisfy several verifications at once, so the work view batches.

### The three-grain operation

```
┌─────────────────────────────────────────────────────────────────────┐
│ EXTRACTION QUEUE (per user — the existing extraction worklist)        │
│   • alice@…   3 proofs pending   oldest 2d ago      →                 │
│   • bob@…     1 proof  pending   oldest 5h ago      →                 │
└─────────────────────────────────────────────────────────────────────┘
        │ click a user → their gated "Verifications / Extraction" section
        ▼
┌─────────────────────────────────────────────────────────────────────┐
│ CARDS (per verification — the new projection, inside user-detail)     │
│ ┌───────────────────────────┐  ┌───────────────────────────┐         │
│ │ Verification: AGE          │  │ Verification: DRIVER-LICENCE        │
│ │ status: pending            │  │ status: pending                     │
│ │ required by: task #42 ↗    │  │ required by: task #51 ↗ (clickable) │
│ │ proofs uploaded:           │  │ proofs uploaded:                    │
│ │  [▣ id_photo.jpg]          │  │  [▣ licence.jpg]                    │
│ │  [▶ selfie.mp4 ]           │  │                                     │
│ └───────────────────────────┘  └───────────────────────────┘         │
└─────────────────────────────────────────────────────────────────────┘
        │ click a proof thumbnail
        ▼
┌─────────────────────────────────────────────────────────────────────┐
│ DETAIL  (the evidence-ruling component, config A)                     │
│ ┌───────────────────────────┬───────────────────────────────────┐    │
│ │  EVIDENCE (watch / view)  │  EDITOR (fill the value, then act) │    │
│ │                           │   birth_date:  [ 1990-05-01    ]   │    │
│ │   [ the ID photo /        │   gender:      [ female        ]   │    │
│ │     the selfie video      │   country:     [ germany       ]   │    │
│ │     — decrypted, served   │   ☐ identity confirmed             │    │
│ │     to this operator ]    │                                    │    │
│ │                           │   [ SAVE ]  [ FLAG ]  [ REJECT ]   │    │
│ └───────────────────────────┴───────────────────────────────────┘    │
│                                          → on a decision, next proof   │
└─────────────────────────────────────────────────────────────────────┘
```

(The founder's single-key "is_married:" sketch is this same detail view when the chosen proof — a marriage certificate — yields just one attribute.)

### The actions

- **SAVE** writes the attribute value(s) the operator typed. This is the existing `verify_user` call, which takes a *dictionary* of attributes — so one save can record `{birth_date, gender, country}` from a single ID, flip every verification those satisfy, consume the proofs, and write an audit row. The optional "identity confirmed" checkbox is the operator attesting the person matches the document.
- **REJECT** marks the *proof* itself bad (fraudulent / illegible / wrong type) with a reason; no attributes are written; the verification stays pending until a valid proof arrives. This is the existing reject path.
- **FLAG** is the one genuinely-new action. It's not reject-lite — it's "I'm not the right judge of this; hold it." It parks the proof in a flagged sub-queue with a reason, deciding nothing. It's worth naming this as the durable **escalation channel**, because when the AI takes over extraction, the AI will flag *its* low-confidence cases to a human through the same channel (the human-in-the-loop hatch survives the AI transition).

### The access policy (the corrected data-minimization)

- **Browse** (the existing user-detail pane): metadata only. Unchanged.
- **Extract** (the new gated section): the actual proof bytes, served by a new endpoint that decrypts on the fly, **gated** on the extract capability and **audited** (every "who viewed whose proof, when" is logged). The bytes remain encrypted at rest; decryption happens only at serve time, only for an authorized operator.

The **audit is the part that earns its keep immediately** — even with a single founder-operator, every view of a KYC document should be logged. The capability gate is a no-op while one person holds every permission, but it's correct forward-design for when staff differentiate (a finer "view KYC proof" capability is a later refinement).

### The task-bond

The founder wants each card to show "this verification is required by task #N (clickable)." Important: there is **no stored link** between a task and a verification — a task's requirements live in its filters (attribute-based), which the matching engine already evaluates. So the bond is **derived**: run the matching logic in reverse — "which open tasks' filters require the attribute this verification grants" — and show those task ids, linking to the existing task-detail page. Don't store a task↔verification table; it would duplicate the filters and drift when a launcher edits them. The bond is **soft context** (motivation: "extract this, task #N is waiting"), shown only for the cleanly-mappable cases and omitted where the filter mapping is ambiguous.

### What's new versus what's reused

- **Reused (built):** save (`verify_user`), reject, the fetch-to-blob video player, the write-target schema, the per-user extraction queue, decryption, the task-detail link.
- **New (to build):** the proof-byte serving endpoint (the existing recording-stream pattern **plus** a decrypt step), the per-verification projection, the flag action (a new proof status + a sub-queue), the derived task-bond query, the proof-view audit, and the two-pane evidence-ruling component itself.

So "let operators do extraction" is, in backend terms, mostly wiring existing actions to a new surface and serving bytes safely. The UI component is the real build — and it's the asset, because task-verdict reuses it.

### The activation gate (the load-bearing caveat)

The design is ready. It cannot be *built usefully* yet, because **proof upload is currently off** (`PROOF_UPLOAD_ENABLED=False` — the upload path is stubbed). With no uploads there are no proofs, and the extraction screen would show an empty queue. The honest sequence is:

1. Land the upload path (enable `PROOF_UPLOAD_ENABLED` + build the upload component).
2. Users upload proofs.
3. *Then* operators extract — this design activates.

There's a quiet mismatch worth flagging: the founder's mental model is that proofs are coming in, but the code says uploads are off. Reconciling that — enabling uploads — is the real first step; the extraction UX is the last link in the chain, not the first.

## Inherited Commitments Re-test

This inquiry consolidates and corrects prior commitments (a Synthesis Trigger was declared). Each was re-tested against the live code.

- **Commitment:** the user-detail pane serves verifications/attributes "metadata only; the encrypted KYC proof bytes are never served."
  - **Source:** `devdocs/inquiries/2026-06-22_20-41__dashboard-pending-backends-shape/finding.md` (Build-Card 2 — user-detail).
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised. The metadata-only rule was correct for its actual scope (the casual *browse* reader). It is not refuted — the correction *adds* a second reader (the operator-extractor) on a separate, gated, audited byte-serving surface. The frame moves from "global withhold" to "per-reader access."
  - **Evidence:** the built `UserDetail` schema serves metadata; the new extraction surface is distinct, gated on the extract capability, and audited.

- **Commitment:** the save/reject extraction actions land on `verify_user` + the reject path + the verification schema.
  - **Source:** `src/services/verification.py` (`verify_user`, the reject path) + the schema.
  - **Re-test status:** RE-TESTED — confirmed for save/reject; flag flagged as the one genuinely-new action. `verify_user(attributes: dict)` writes `VerificationData`, flips the satisfied `UserVerification`s, consumes the `UserProof`s, audits. Reject sets `UserProof.status='rejected'` + a reason. Flag has no built referent — it adds a `flagged` status value + a reason + a sub-queue (a clean additive).
  - **Evidence:** the `verify_user` signature + `_consume_proofs`; the reject path; the `UserProof.status` enum (uploaded/verified/rejected — flag adds one).

- **Commitment:** the task-bond consolidates the existing task-requirements model.
  - **Source:** `Task.filters` + `src/services/matching.py`.
  - **Re-test status:** RE-TESTED — commitment confirmed. No `task_id` exists anywhere in the verification schema; task requirements are the filters (the single source of truth). The bond is a derived read over the filters; storing an edge would violate single-source-of-truth and drift.
  - **Evidence:** the verification models carry no task foreign key; `Task.filters` + `matching.user_matches`. Caveat: the filter→attribute→verification mapping is indirect, so the bond is best-effort for basic-filter cases.

- **Commitment:** operator byte-access is consistent with at-rest encryption.
  - **Source:** `src/services/crypto.py` + `blobstore`; the KYC-encryption decision.
  - **Re-test status:** RE-TESTED — commitment confirmed. Access (decrypt-on-serve to a gated, audited operator) and storage (Fernet ciphertext at rest) are distinct layers; the at-rest encryption is untouched. The bytes are never stored decrypted.
  - **Evidence:** `crypto.decrypt` + `blobstore`; the serve-time decrypt path (the recording-stream pattern plus decrypt).

All four re-tested with cited evidence; the metadata-only stance is frame-revised (per-reader), flag is the one new action, the bond and the encryption layering are confirmed. None inherited-without-re-test.

## Next Actions

### MUST

- **What:** Land the upload path first — reconcile `PROOF_UPLOAD_ENABLED=False` with the intent to do extraction (enable uploads + the verification upload component).
  - **Who:** backend (the verification upload component + the config flag).
  - **Gate:** before any extraction-UX build — it's the precondition.
  - **Why:** without uploaded proofs the extraction screen has an empty queue; this is the first link in the chain, the extraction UX is the last.

### COULD

- **What:** Build the evidence-ruling component (the reusable two-pane shell, config A for extraction).
  - **Who:** `fe-admin/`.
  - **Gate:** when the extraction build starts (after the upload path).
  - **Why:** the reusable asset; task-verdict (config B) retrofits onto it later.
  - **Depends-on:** MUST "land the upload path." GATED — the screen has nothing to show until proofs exist. (The component shell could be prototyped against a stub, but its value lands with real data.)

- **What:** Build the proof-byte serving endpoint (decrypt-on-serve, capability-gated, with the proof-view audit).
  - **Who:** backend.
  - **Gate:** with the extraction build.
  - **Why:** the one privacy-critical new backend; the audit is essential even at solo scale.
  - **Depends-on:** MUST "land the upload path." GATED — no proofs to serve until uploads land.

- **What:** Build the per-verification projection + the actions (wire save/reject; add the flag status + sub-queue) + the derived task-bond (basic-filter cases).
  - **Who:** backend.
  - **Gate:** with the extraction build.
  - **Why:** the card data + the writes; save/reject are mostly wiring, flag is the one new write.
  - **Depends-on:** MUST "land the upload path." GATED.

### DEFERRED

- **What:** Retrofit task-verdict onto the evidence-ruling component (config B over `rule_jump`).
  - **Gate:** after the extraction primitive ships and proves out.
  - **Why (if revived):** the cross-flow reuse payoff; one component, two flows.

- **What:** AI-flagging (the AI extractor escalates low-confidence cases to a human via the flag channel) + the niche verification-type definition path + a finer `view_kyc_proof` capability.
  - **Gate:** the AI-takeover phase / a task needing a new verification type / staff differentiating beyond a single all-caps operator, respectively.
  - **Why (if revived):** they extend the flag channel, the verification vocabulary, and the access grain — none needed at the current solo, pre-upload stage.

## Reasoning

The design survived adversarial critique with six claims confirmed and two refined; none killed.

**The proof-centric work model was confirmed as a refinement of the founder's sketch, not a contradiction.** The founder drew a single attribute key ("is_married:") per proof view. That is exactly right for a single-attribute proof (a marriage certificate). But an ID photo carries several attributes, and the save call already accepts a dictionary — so the editor should show all the keys a given proof can fill, saved together. The per-verification cards stay as the navigation; only the editor generalizes. This removes the waste of re-watching the same ID under three separate verification cards.

**The timing caveat is the sharpest real-world finding.** Proof upload is off, so there is no data to extract — building the extraction screen now would produce an empty queue, the same "no referent" problem that deferred disputes in the prior dashboard inquiry. The design is correct as *determine-the-shape* (which is what was asked — "let's discuss"), but its *build* is gated on enabling uploads first. The finding leads with this so the sequencing is honest.

**The reusable-component framing survived the "two bespoke screens" objection** on structural grounds: the shared shell (decrypted-bytes → a media pane, beside an action panel, with next-advance) is genuinely identical between extraction and task-verdict; only the action panel's fields and the submit function differ, and those are clean parameters. Two separate screens would duplicate the shell the founder explicitly asked to avoid.

**The access correction survived as a scoping**, not a reversal — the metadata browse stays, a gated+audited extraction surface is added. The audit is the load-bearing safety; the capability gate is correct-but-inert at solo scale.

**Rejected alternatives:** *store a task↔verification edge* (rejected — drifts from the filters, which are the truth); *flip the user-detail browse pane open to show bytes* (rejected — leaks KYC documents into casual browsing); *build extraction and task-verdict as two separate screens* (rejected — duplicates the shared component).

## Open Questions

### Blocked
- The whole extraction operation is blocked on the upload path landing (`PROOF_UPLOAD_ENABLED` + the upload component). Until then there is no proof data to design against beyond the schema.

### Refinement Triggers
- The **task-bond's** precision re-opens when advanced filters (currently deferred in the matching engine) are implemented — the derived mapping can then cover more cases.
- A finer **`view_kyc_proof` capability** re-opens when a second operator exists who should extract-but-not-view, or view-but-not-extract.
- The **niche verification-type definition path** (who creates "driver licence" as a new verification type) re-opens when a launcher first needs a requirement outside the canonical attribute set.

### Research Frontiers
- **AI-flagging** — when the AI takes over extraction, it reuses the flag channel to escalate low-confidence cases to a human. No build now; the flag action is designed to make this a reuse, not a rebuild.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
]Data minimization. An operator browsing users to do their job needs to know "is this person age-verified, what country" — they almost
  never need to look at someone's actual passport scan

hmm, but at current stage we admins and operators to this extraction, so we need to see all these.. it is part of the workflow which AI will take over but for starters we will be doing it . so in dashboard , users, we should be able to see all verikficaiton proof they uploaded.

and lets discuss how this verification can be done by operators, i think the list should be like cards, Verification for (like "age"or "is_married" or "has university diplome" etc, ), verificaion task bond (shows this verfication is niche one for example one task requires "has driver licence" and it shows that task id, which should be clickable by the way ),  there shold be mini thumbnail of uploaded proofs each in new line (still inside the card view) , each of them when clicked shows a page where operator can watch the uploaded video/ photo and on the right side there is editor view, it shows the key "is_married": and value part is empty. Operator can fill that and click save. or it can click flag. it can click reject.

refining this operation view and UX is important because we will have similar view/UX  in task verification as well
```

</details>
