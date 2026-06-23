# Branch: niche-verification-type-definition-path

## Source Input

[The user's raw request, preserved verbatim. Also lives in `articulate_simple.md`'s `## User Input` section; both copies are authoritative for transcription audit.]

```text
R10    the niche verification-type definition path    INVESTIGATE-FRONTIER    LOW    peripheral lets dive deep into this one
```

(Full CONTEXT — the R10 origin [the just-concluded operator-verification inquiry, where R10 was flagged O-2 / outside-core / INVESTIGATE-FRONTIER], the grounded couplings [the verification vocabulary is half data-driven / half hardcoded to demographics: `KNOWN_FIELDS` + `_FIELD_VERIFICATION` + `matching.parse_filters`], the real-question reframe [the structural un-hardcoding, not just "who"], the credential-vs-demographic attribute KIND, the WHY motivations, the negative spec — was passed with the invocation and is treated as warm substrate.)

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-23_10-00__niche-verification-type-definition-path/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` — the niche verification-type definition path
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none (clean self-check, zero LAYER 1 fires; friction low-to-moderate)

## Question

**Item I1 — the niche verification-type definition path**

*Literal statement (preserves the user's wording):* "the niche verification-type definition path — let's dive deep into this one" — R10: who defines a new `VerificationType` / `ProofType` / attribute when a task requires it (e.g. `has_driver_licence` / `is_married` / `has_university_diploma`), and how it threads the system.

*What KINDS of ask the statement carries (MQ1 verdict-axis ambiguities — preserved, not collapsed):*

- `the-deliverable` — an INVESTIGATION (a finding) of the niche-verification definition path: its shape (how a new verification threads the data + code couplings), the WHO (admin / launcher / data-driven), the WHETHER/WHEN (now-need vs scale-graduation), and the STRUCTURAL BARRIER (the hardcoded demographic layers). Determine-the-frontier, not build.
- `surface-vs-structural` — is the center the SURFACE "who defines it," OR the DEEPER "un-hardcode the demographic vocabulary" (the grounding says the latter is load-bearing)? Both preserved.
- `grain` — a buildable design (the data-driven refactor / schema) vs a frontier-sketch (the shape + the barrier + whether/when, leaning the grounding).

*What action-endpoints are plausible (MQ3 intent-axis WHAT ambiguities — preserved):*

- `determine-the-definition-path` (how a niche verification gets defined + wired) **vs** `expose-the-structural-barrier` (name the demographic-hardcoding wall) **vs** `decide-the-who` (admin / launcher) **vs** `decide-whether/when` (now / scale-graduation). The ask carries all; the structural barrier is likely load-bearing.
- `the-generalization-mechanism` — HOW to un-hardcode: parameterize the demographic matcher? data-drive the attribute↔verification map + the filter-eval from the `*Type` tables? introduce a credential-attribute KIND (boolean presence) distinct from demographic value-attributes? The WHAT-axis mechanism is open.
- `the-task-side-expression` — how a task EXPRESSES a niche requirement (implement `advanced_filters`? a new `basic_filter` kind? a verification-id requirement?). The deferred advanced-filter is the task-side barrier.

## Goal

**Deliverable shape (Deconstruct tuple):**

- **deliverable:** an INVESTIGATION (a finding) of the niche verification-type definition path — the shape, the structural barrier, the WHO, the attribute-KIND, the generalization mechanism, and the whether/when.
- **kinds:** the definition path (data + the 3 hardcoded code couplings + the task-side) · the structural barrier (the demographic-hardcoding) · the WHO (admin / launcher / data-driven) · the attribute KIND (credential-boolean vs demographic-value) · the generalization mechanism · the whether/when (now / scale-graduation).
- **bounds:** the niche-verification definition path's investigation. Excludes: building now; re-opening the extraction UX; "who clicks" only; ignoring the extensible data layer; assuming demographics generalize cleanly.

**What motivations a good answer might serve (MultiDepth WHY-axis ambiguities — preserved, not chosen):**

- `unblock-niche-requirements` — a launcher wants a task requiring "drivers with a licence" / "married users" / "diploma-holders"; the system must support requirements beyond the 4 demographics.
- `reveal-the-latent-coupling` — surface that the verification vocabulary is hardcoded to demographics (a constraint the team may not have named); the investigation's value is the *diagnosis* as much as the path.
- `right-size-the-frontier` — determine whether niche verifications are a now-need or a real-money/scale graduation (they may be rare at launch; the demographic set covers most filtering); inform sequencing.
- `find-the-clean-generalization` — the credential-KIND (boolean `has_X` presence) may be a cleaner cut than parameterizing the demographic value-matcher; the motivation is an elegant un-hardcoding, not a patch.

**What context downstream consumers need that isn't in the raw input (MQ2 context-need ambiguities):**

- `verdict` (priors/code needed): the verification schema (the `*Type` tables — extensible data); the hardcoded code layers (`attributes.KNOWN_FIELDS` 4-tuple, `verification._FIELD_VERIFICATION`, `matching.parse_filters`/`sql_predicate`, the `advanced_filters` deferral `WARN_ADVANCED`); the seed-only add-path (`db/seed.py`); the operator-verification finding (R1-R8 built; R10 is its named frontier O-2); the `Task.filters` requirement model.
- `kinds`: the definition path (data + the code couplings) · the WHO (admin / launcher-at-task-creation / data-driven) · the attribute KIND (credential-boolean `has_X` vs demographic value `birth_date`) · the generalization mechanism (parameterize / data-drive / credential-KIND) · the whether/when (now / scale-graduation) · the task-side expression (advanced filters).
- `stance`: investigate-the-frontier (not build); REVEAL the hidden coupling (the demographic-hardcoding is the real barrier, not the "who"); CONSOLIDATE the existing data layer (the `*Type` tables ARE already extensible — the gap is the code); the credential-KIND may be a cleaner cut than generalizing the demographic matcher; honest about now-need vs deferred-graduation.

**Negative spec — what would explicitly FAIL (MQ4 boundary-axis exclusions):**

- NOT treating R10 as ONLY "who clicks the button" (the deeper structural barrier is the hardcoded matching/extraction).
- NOT building it now (this is INVESTIGATE-the-frontier — the shape + whether/when, not the build).
- NOT re-opening the extraction UX (R1-R8 settled, built this session).
- NOT ignoring the existing data layer (the `*Type` tables ARE extensible — consolidate that; the gap is the code couplings).
- NOT assuming demographics generalize cleanly (a credential `has_driver_licence` is a different attribute KIND than a value `birth_date`).

## Considered Articulations

**Item I1 — the niche verification-type definition path** (the variant-set from Rephrase; the downstream pipeline operates over this set, not over one chosen reading):

1. **The superset:** the full frontier-investigation — the definition path (the extensible data layer + the 3 hardcoded code couplings [`KNOWN_FIELDS` / `_FIELD_VERIFICATION` / `parse_filters`] + the deferred advanced-filter task-side) + the structural barrier (the demographic-hardcoding) + the WHO + the credential-vs-demographic attribute-KIND + the whether/when. *(the default reading)*
2. **Center the structural barrier:** the investigation centers on the demographic-hardcoding (`KNOWN_FIELDS` + `_FIELD_VERIFICATION` + `parse_filters`/`sql_predicate`) as the load-bearing WALL a niche verification hits; the who / when / mechanism follow from how to un-hardcode it.
3. **Center the WHO + the definition flow:** admin-defines (a types admin UI / a seed) vs launcher-at-task-creation (naming a requirement auto-creates the type) vs data-driven (the `*Type` tables drive matching + extraction) — the operational definition flow + its owner.
4. **Center the attribute-KIND:** distinguish credential/boolean verifications (`has_driver_licence` — presence) from demographic value-attributes (`birth_date` — a value); design the niche path around the credential-KIND (simpler: presence-match, no value parsing), leaving the demographic matcher as-is.
5. **Center the whether/when (right-sizing):** determine if niche verifications are a now-need or a deferred graduation (rare at launch; the demographic 4-set covers most filtering); output a named trigger + a minimal-now vs full-later split.

## Scope Check

**IN-scope** (from Deconstruct bounds): the niche-verification definition path's investigation — its shape (data layer + the 3 hardcoded code couplings + the task-side), the structural barrier (the demographic-hardcoding), the WHO, the attribute-KIND (credential vs demographic), the generalization mechanism, and the whether/when.

**OUT-of-scope** (from MQ4 exclusions): building the path now; re-opening the extraction UX (R1-R8 settled); reducing R10 to "who clicks the button"; ignoring the extensible `*Type` data layer; assuming demographics generalize cleanly.

**Question covers goal:** YES. The Question (the definition path + the structural barrier + the who + the generalization mechanism + the task-side) spans the Goal's deliverable-kinds (path / barrier / who / KIND / mechanism / whether-when). The investigation-not-build framing is held consistently across both.

**Specific-vs-pattern check:** the ask names specific examples (`has_driver_licence` / `is_married` / `has_university_diploma`). These are ILLUSTRATIONS of the broader pattern — "a verification whose attribute is outside the hardcoded demographic 4-set." The inquiry addresses the **broader pattern** (how ANY niche verification threads the system + what wall it hits), using the three examples as the concrete probes (notably: `has_driver_licence`/`has_university_diploma` are credential/boolean-KIND; `is_married` is a boolean civil-status — all three happen to be presence-KIND, which itself is a signal the credential-KIND cut may be load-bearing). Not scoped to just those three.

## Synthesis Trigger

This inquiry CONSUMES prior outputs as inputs and inherits their commitments — the MQ2 `verdict` sub-axis names them as required context. CONCLUDE will require the finding to carry an `## Inherited Commitments Re-test` section that names each commitment and either re-tests it with cited evidence (from the live code) or flags it inherited-without-re-test with a reason. The Sensemaking and Critique disciplines are planned to do the actual re-testing.

Priors being synthesized / inherited:

- `devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/finding.md` — the just-concluded operator-verification finding. **Commits to:** R10 ("the niche verification-type DEFINITION PATH — who creates new VerificationType/ProofType/attribute") being **O-2 / outside-core / INVESTIGATE-FRONTIER / LOW**. Re-test: is R10 genuinely outside the extraction core, or does its structural barrier (the demographic-hardcoding) actually sit UNDER the extraction path too (i.e. is it more load-bearing than "peripheral" implied)?
- `devdocs/inquiries/2026-06-23_05-32__operator-verification-workflow-ux/routelister.md` + `_route.md` — the route-field that emitted R10 as a typed frontier route. **Commits to:** R10's engagement-type (INVESTIGATE-FRONTIER) + its priority (LOW) + its relation to the niche-type couplings. Re-test: does the typing survive contact with the grep-confirmed barrier (3 hardcoded code layers + the deferred advanced-filter)?
- The verification-system **code couplings** (grep-confirmed this session, treated as a settled-input prior): the DATA layer is extensible (the `*Type` tables, seedable via `db/seed.py`); the CODE layer is hardcoded to 4 demographics (`attributes.KNOWN_FIELDS`, `verification._FIELD_VERIFICATION`, `matching.parse_filters` with `advanced_filters` deferred). **Commits to:** "the data layer is already extensible; the gap is exactly the 3 code couplings + the task-side." Re-test: confirm the count and the exact wall (are there really only 3 hardcoded layers, or more — e.g. the extraction-capability mapping, the consent text, the attribute display)?
- `devdocs/inquiries/.../pending-backends-shape` finding (the user-detail / tasks read-views) — the surface where a niche verification would eventually be DEFINED/seen. **Commits to:** the metadata-only / data-driven posture of the admin read-views. Re-test only if the niche-path's WHO lands on an admin-defines-via-UI shape (then it inherits that surface's conventions).
