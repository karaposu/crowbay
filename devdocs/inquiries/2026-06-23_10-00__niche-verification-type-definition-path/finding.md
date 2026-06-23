---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: the niche verification-type definition path

## Question

This inquiry comes from a marketplace where a person who posts a task (a "Launcher") can restrict who is eligible to do it. Today the eligibility filters are four demographic facts — country, city, birth date (age), and gender. The question (route R10 from the prior operator-verification inquiry, `devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/finding.md`) is:

> When a Launcher wants a *niche* requirement beyond those four — "the worker must have a driver's licence," "must be married," "must hold a university diploma" — **who defines that new verification type, and how does it thread through the system?**

The goal was an **investigation** (map the shape and the barrier, decide whether/when it's needed), explicitly **not** a build. The framing flagged early that the surface question ("who clicks the button?") might hide a deeper structural one (the filtering vocabulary is hardcoded to demographics), and asked to keep both open.

## Finding Summary

- **The niche path is a diagnosed seam, not a missing screen.** The verification system is half data-driven and half hardcoded: a new verification *type* is already pure data (a seed row), but the code that *matches* users and *extracts* attributes is hardcoded to the four demographics. The investigation's value is naming exactly where the wall is and how thin it actually is.

- **The wall is on the matching side, not the extraction side (the asymmetry).** The operator's attribute-recording code (`verify_user`) already accepts arbitrary data, and the system already ships one keyless "you have it or you don't" verification (`basic_identity`). So letting an operator *grant* a niche credential needs almost no new code. What's blocked is the *Launcher's* side — expressing "require this credential" in a task filter and having the matcher honor it.

- **The clean niche is a "credential" (a yes/no possession), and its precedent already exists.** All three examples (driver's licence / married / diploma) are presence facts, not values — the same shape as `basic_identity`. A task can require such a credential by naming the verification directly, which the matcher answers with a simple "does this user hold it?" database check — **bypassing** the demographic value-matching machinery entirely.

- **For a credential, the whole build is ~4 small changes, none in the database schema or the operator screens.** A task-filter parser addition, a presence check in the matcher, teaching the existing "which tasks need this" dashboard panel about the new verification, and one small generalization of the operator's grant code. (The harder *value*-shaped niche — e.g. "licence class C" — is a separate, deferred case.)

- **The data and code halves already disagree (the orphans) — but it's a latent issue, not a fire.** The data layer already declares attributes (`nationality`, `document_number`) that the code can't use, and the code knows about `location` which no proof declares. This proves the two halves aren't kept in sync. The clean fix (derive the code's list from the data) is real but is a deferred, scale-time project — not worth doing for a four-item list at the current stage.

- **The right-sized answer is: build nothing now.** Uploads are turned off (`PROOF_UPLOAD_ENABLED=False`), there are no real workers' proofs and no real Launchers yet, and it's a solo founder. The only "now" action is a **written log of niche requests the founder fields** — a notebook, not a built feature. That log is the demand sensor that says when to start, and later it's the training data for the planned AI extractor.

- **The trigger that flips "defer" to "build" is the first real non-demographic Launcher request** (or a deliberately chosen launch vertical that needs one). Until then the founder hand-seeds the rare case.

## Finding

### Why this question exists

The marketplace matches Launchers to verified workers. A worker proves facts about themselves by uploading identity proofs (an ID photo, a selfie video); an operator reviews them and records the verified attributes. A Launcher then posts a task with eligibility filters, and the system shows the task only to matching workers. Today the whole filtering vocabulary is four demographics. R10 asks what happens the first time a Launcher wants something outside that vocabulary — and who is responsible for adding it.

The honest short answer surprised the investigation: **most of the machinery to support niche requirements already exists; the part that's missing is small and sits in a specific place; and at the current pre-launch stage the right move is to build none of it yet.** The rest of this finding explains how each of those three claims was reached.

### 1. The system is half data, half hardcoded

There are two layers to the verification vocabulary.

The **data layer** is already extensible. A "proof type" (e.g. `government_id_photo`), a "verification type" (e.g. `age_verification`), and the link between them are all ordinary database rows. Adding a brand-new verification type — including one in the already-supported-but-unused `credential` category — is just adding seed rows. No code change is needed to *define* a niche verification as data.

The **code layer** is hardcoded to exactly four demographic attributes. Three places enforce this:
- `KNOWN_FIELDS` in `services/attributes.py` — a frozen four-item list (`location_country`, `location_city`, `birth_date`, `gender`) described in the code as "the contract between verification and matching."
- `_FIELD_VERIFICATION` in `services/verification.py` — a hardcoded map from those four attributes to the verifications they satisfy.
- `parse_filters` in `services/matching.py` — the task-filter reader, which only understands gender / age-range / location. Anything else lands in an `advanced_filters` bucket that is explicitly **not evaluated** (it's appended as a "deferred" warning).

So a niche verification can be *defined* as data today, but it would be invisible to matching and to the operator's attribute editor. That's the wall. The prior inquiry called it "three hardcoded couplings"; this investigation found that count is slightly low (see the re-test of inherited commitments below), but the shape is right.

### 2. The wall is on the matching side, not the extraction side (the asymmetry)

The most useful reframe: the wall is **not** where you'd first look.

You might assume the hard part is teaching the *operator* to record a new niche attribute. It isn't. The operator's recording function, `verify_user`, already takes an arbitrary bag of attributes plus a yes/no attestation flag — it doesn't care what the attributes mean. And the system already ships exactly one "keyless" verification, `basic_identity`, which the operator grants by attesting "yes, this is a real person matching their ID" — no value typed in, just a flip from unverified to verified.

That `basic_identity` verification **is, structurally, already a credential** — a presence fact granted by an attestation, with no value stored. (One small caveat, found by the critique: `basic_identity` is granted through a hardcoded branch in `verify_user`. Granting an *arbitrary* credential the same way needs one small generalization of that branch — "attest verification V" instead of only the identity one. This is the single genuinely-new piece of work on the extraction side, and it's small.)

So the operator side is essentially done. The blocked side is the **Launcher's**: a task can't yet say "require a driver's licence," and the matcher can't yet honor it. That's where the work is.

### 3. The clean niche is a credential, and it bypasses the demographic machinery

All three motivating examples — driver's licence, married, diploma — are **presence** facts ("you have it or you don't"), not values to compare against a range. This matters because it means a niche credential never needs the demographic value-matching machinery at all.

A demographic filter like "age over 21" requires parsing a stored birth date and comparing it to a threshold — that's what `KNOWN_FIELDS` and `parse_filters` are for. A credential filter like "has a driver's licence" requires only: *does this user hold the `driver_licence_verification`?* — a presence check (a database join against the verifications a user already holds). It **bypasses** `KNOWN_FIELDS`, the attribute map, and the value-parser in one move.

This produces a clean conceptual reframe the investigation surfaced and the critique upheld: **presence-matching is the general, simpler case; demographic value-matching is the elaborate special case.** The codebase was built value-first (demographics) and bolted `basic_identity` on as a keyless exception. The niche frontier reveals the inversion — and it's why the credential path is cheap.

Concretely, the whole credential path is about four small changes, **none in the database schema and none in the operator screens**:
1. A new key the task-filter parser understands ("require this verification id").
2. A presence check in the matcher (the join described above).
3. Teaching the dashboard's "which open tasks need this verification?" panel (built in the prior inquiry as `constrained_fields`) about the new verification — otherwise niche requirements would be invisible there. *(The critique's caveat: this is why "bypass" doesn't mean "zero-touch" — it bypasses the value-machinery, but this one dashboard bond still has to learn the verification.)*
4. The small generic-attestation generalization from section 2.

### 4. The two halves already disagree (the orphans), but it's latent

While mapping the data layer, the investigation found the data and code halves are **already out of sync, in both directions**:
- The data declares attributes the code can't use: a `government_id_photo` advertises that it can yield `full_name`, `nationality`, and `document_number`, but only birth date and gender are wired into the matching code.
- The code knows attributes the data doesn't declare: `location_country`/`location_city` are in the hardcoded list but appear in no proof's declared capabilities.

This is structurally meaningful: it proves the two lists are maintained independently and have drifted. A niche verification is just the next instance of this same drift. The clean end-state fix is to make the code's list a **derived view** of the data (so adding a proof type auto-extends what the system knows, and the drift becomes impossible). But the critique down-rated this from "a structural fire" to "a latent inconsistency": for a four-item list at solo-founder scale, deriving it is over-engineering. The near-term answer is to leave the orphans (or a one-line seed fix) and reserve the derivation for the value-niche graduation.

### 5. The right-sized answer: build nothing now, keep a log

The sharpest real-world test the critique applied: uploads are turned off (`PROOF_UPLOAD_ENABLED=False`), so there are no real proofs, no real Launchers, and it's pre-launch with a solo founder. Building the niche path now would be building ahead of any demand — the same prematurity the prior inquiry flagged for a different deferred feature.

The investigation's own innovation step proposed "build the demand sensor now" — a Launcher-facing "request a verification we don't have" channel whose log would reveal demand. The critique **partly killed this**: building a request-channel *feature* (a UI, an endpoint) for zero Launchers is the same prematurity creeping back in — a solo founder *is* the request channel today (a Launcher just messages them). What survives is the zero-build core: **the founder should keep an informal written log** of the niche requests they field (what was asked, which vertical, presence or value, when). That log:
- is the demand sensor that fires the trigger to start building, and
- becomes the training data for the planned future AI extractor.

A notebook, not a feature. That is the only "now" action.

### 6. The thin/thick ladder (what to build, when triggered)

When the trigger fires — **the first real non-demographic Launcher request, or a deliberately chosen launch vertical that needs one** — the build is a two-rung ladder:

- **Thin rung (a credential):** the ~4 small changes from section 3. Reuses `basic_identity`'s shape; no schema or operator-UI work. This covers driver's-licence / married / diploma-style requirements.
- **Thick rung (a value):** if a niche needs an actual *value* comparison (a new demographic-like attribute, or a credential's own sub-values like licence class), that pulls in the harder work — deriving the code's attribute list from the data (the orphan fix) and finally implementing the deferred `advanced_filters` value-evaluation. This is the scale-time graduation, reserved for real value-shaped demand.

Beneath both rungs sits the do-nothing baseline (the founder hand-seeds the rare case and logs it).

## Inherited Commitments Re-test

This inquiry drilled route R10 from the prior operator-verification inquiry and re-used confirmed facts about the verification/matching code. `_branch.md` declared a Synthesis Trigger; each inherited commitment was re-tested against the live code.

- **Commitment:** R10 is "outside the extraction core," typed `INVESTIGATE-FRONTIER`, priority `LOW`, "peripheral."
  - **Source:** `devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/finding.md` (its onward route-field, route R10 / frontier O-2).
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised.
  - **Evidence:** "Outside the extraction core" is **confirmed** — the asymmetry shows R10's barrier is on the matching side (`parse_filters`/`KNOWN_FIELDS`), structurally separate from the operator-extraction workflow built in the prior inquiry; R10 does not reopen that work. `INVESTIGATE-FRONTIER` and `LOW` urgency are **confirmed** (no demand referent exists; the investigation maps and defers, it does not build). But **"peripheral" was found to under-rate the impact**: the matching wall gates *all* non-demographic filtering — it is the product's eligibility-vocabulary ceiling, not a corner. Revised label: **low-urgency, non-peripheral impact.**

- **Commitment:** "the gap is exactly the three hardcoded code couplings."
  - **Source:** the grep-confirmed code couplings carried as a settled-input prior (and echoed in this inquiry's own surfacing).
  - **Re-test status:** RE-TESTED — commitment found INVALID (under-counted; refined).
  - **Evidence:** the gap is the three couplings (`KNOWN_FIELDS` + `_FIELD_VERIFICATION` + `parse_filters`) **plus** the deferred `advanced_filters` evaluation, **plus** the `constrained_fields` dashboard bond (built in the prior inquiry), **plus** the hardcoded attestation branch in `verify_user`, **plus** the latent data/code source-of-truth drift (the orphans). The count is higher than three — but every added item is small and mostly on the matching/plumbing side, so the *severity* stays low even though the *count* rose. This finding's content reflects the corrected, larger gap, not the inherited "exactly three."

- **Commitment:** the data-minimization stance (KYC proof bytes encrypted at rest; minimize retained personal data).
  - **Source:** the project's proof-uploading design stance (memory note `proof-uploading-design`).
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** a niche credential's proof bytes still encrypt at rest (unchanged). And a presence-credential retains *less* than a demographic: `verify_user` writes a stored attribute value only for the attributes in its dict, whereas `basic_identity` is granted with no stored value at all — just the flipped verification. So a keyless credential stores only "holds it / doesn't," not a personal value. The credential KIND is therefore consistent with, and slightly stronger than, the data-minimization stance.

## Next Actions

### MUST

- **What:** Keep an informal written log of niche-verification requests the founder fields (what verification, which vertical, presence-or-value, date).
  - **Who:** the founder (a plain text/markdown file — no UI, no endpoint, no schema).
  - **Gate:** ongoing, starting now.
  - **Why:** it is the demand sensor that fires the build trigger, and the training seed for the future AI extractor — at zero build cost. (This replaces the innovation step's "build a request-channel feature," which the critique killed as premature.)

- **What:** Treat "the first real non-demographic Launcher requirement, or a deliberately chosen launch vertical that needs one" as the named trigger that converts the niche path from deferred to active.
  - **Who:** the founder (a decision rule, recorded).
  - **Gate:** observable — the first such request appears in the log above.
  - **Why:** without a named trigger, "defer" has no exit; this gives a concrete signal for when to build the thin credential rung.

### DEFERRED

- **What:** Build the thin credential chain (~4 small changes: the require-by-verification-id task-filter key, the presence-check in the matcher, teaching the `constrained_fields` dashboard bond the new verification, and the generic-attestation generalization in `verify_user`).
  - **Gate:** condition-bound — the named trigger above fires for a *presence*-shaped requirement.
  - **Why (if revived):** unblocks niche-credential filtering at minimal cost, reusing `basic_identity`'s keyless shape; no schema or operator-UI work.

- **What:** Build the thick value chain (derive the code's attribute list from the proof data — the orphan fix — and implement `advanced_filters` value-evaluation).
  - **Gate:** condition-bound — a real *value*-shaped niche requirement appears (a new demographic-like attribute, or a credential's own values like licence class).
  - **Why (if revived):** the principled end-state that also dissolves the data/code drift and serves the future AI extractor; reserved for scale because it is a multi-surface refactor.

- **What:** Settle the gated definition-authority (admin mints types via seed, then a types-UI at scale; Launchers request but never auto-create).
  - **Gate:** condition-bound — a runtime mint path is being built (i.e. after the thin chain, at scale).
  - **Why (if revived):** whoever mints verification types defines the shared matching vocabulary; gating it prevents junk/abusive types from polluting the market.

## Reasoning

The finding is the assembly of the surviving claims after an adversarial critique. The notable verdicts:

- **SURVIVED — the asymmetry (wall is matching-side).** Prosecution: `verify_user` hardcodes the `basic_identity` grant, so the extraction side isn't *entirely* free. Defense: the gap is one small generalization, and the value-recording path is already generic. Held, as refined: "the wall is matching-side, with one small named attestation-grant exception."

- **SURVIVED (with a caveat) — the require-by-verification-id bypass.** Prosecution probed for hidden coupling: even if matching bypasses the demographic machinery, the dashboard's "which tasks need this" bond is still demographic-bound. Defense: that bond-touch is real but already counted as one of the ~4 changes, not hidden. Held, with the explicit caveat that "bypass" means bypassing the value-machinery, not zero-touch.

- **SURVIVED — the credential precedent.** Prosecution: `basic_identity` is an *identity* attestation; a credential is a *possession* — is the analogy strained? Defense: at the code level the shape is identical (keyless, attestation-granted, no stored value), and the recording function doesn't care *why* the operator attests. The semantic difference doesn't break the reuse. The value-niche residual was kept explicitly as the harder deferred case, not hand-waved.

- **SURVIVED, severity-downgraded — the source-of-truth inconsistency.** Prosecution (the clean-resolution trap): are the orphans a structural fault or just incomplete seeding, and is deriving the list over-engineering for a four-item list? Defense: the bidirectional orphans prove genuine drift — but at solo-founder scale it's latent, not active. Held as a latent coupling; the derivation fix was pushed to the deferred value-niche rung.

- **KILLED — "build the demand sensor as a feature now."** The innovation step proposed building a Launcher-facing request channel immediately. The critique killed the *feature* (a UI/endpoint for zero Launchers is the prematurity the investigation just diagnosed, creeping back in) while keeping the *core* (an informal written log). This is the finding's sharpest right-sizing: the now-action is a notebook, not a feature.

- **KILLED — "build the data-driven registry now."** Rejected as premature: a multi-surface refactor for zero current users. Deferred to the value-niche graduation.

- **KILLED — "let Launchers auto-mint verification types."** Rejected: it would pollute the shared matching vocabulary with junk or abusive types. The surviving route is a gated, admin-minted definition with Launchers requesting (not creating).

- **KILLED — "hand-parameterize the demographic matcher (grow the four-item list by hand)."** Rejected as the wrong cut: it keeps the data/code drift *and* solves only the rare value case while ignoring the common credential case — which needs no value-matching at all.

## Open Questions

### Blocked
- The actual demand shape — how many niche requirements are credentials (presence) versus values, and which verticals they come from — cannot be known until there are real Launchers. The request log (the MUST action) is what will eventually answer this.

### Research Frontiers
- **The presence/value matcher restructure.** The reframe "presence is the general case, value is the special case" suggests the matcher could be rebuilt so presence-matching is the base and value-matching is an opt-in layer. This is a root-level redesign with no known incremental path; it's a frontier, not a near-term task.
- **The AI-extraction phase.** The logged requests plus the operator's manual grants are the natural training set / "what to extract" registry for the planned automated extractor. How exactly that bootstraps is a separate, far-future investigation.

### Refinement Triggers
- **The credential-with-values case re-opens the thin/thick split.** If a requirement that looks like a credential turns out to need its own values (e.g. "licence class C," not just "has a licence"), it escalates from the thin rung to the thick rung. Re-open the ladder design when the first such request appears in the log.
- **"Build nothing now" re-opens at the named trigger.** The entire defer decision is conditioned on no real demand; the first real non-demographic Launcher request flips it.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
R10    the niche verification-type definition path    INVESTIGATE-FRONTIER    LOW    peripheral lets dive deep into this one
```

(Plus the carried context: R10 is the named frontier from the prior operator-verification inquiry; the grounded couplings — the verification vocabulary is half data-driven, half hardcoded to demographics; the real-question reframe — the structural un-hardcoding, not just "who"; the credential-vs-demographic attribute KIND; and the negative spec — investigate, don't build; don't reduce to "who clicks"; don't reopen the extraction UX; don't ignore the extensible data layer; don't assume demographics generalize cleanly.)
```

</details>
