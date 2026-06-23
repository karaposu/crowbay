# Articulate-Simple — niche verification-type definition path

## User Input

```text
R10    the niche verification-type definition path    INVESTIGATE-FRONTIER    LOW    peripheral lets dive deep into this one
```

(Full CONTEXT — the R10 origin [the operator-verification inquiry], the grounded couplings [the verification vocabulary is half data-driven / half hardcoded to demographics: KNOWN_FIELDS + _FIELD_VERIFICATION + matching.parse_filters], the real-question reframe [the structural un-hardcoding, not just "who"], the credential-vs-demographic attribute KIND, the WHY motivations, the negative spec — was passed with the invocation and is treated as warm substrate.)

---

## Itemize

- **count:** 1
- **items:** `I1` — "investigate the niche verification-type definition path: how a new VerificationType/ProofType/attribute gets DEFINED + threaded through the system (the data layer + the hardcoded code couplings), WHO defines it, the attribute KIND it is, and WHETHER/WHEN it's needed."

The R10 surface ask ("who defines a niche verification") and the grounded structural problem (the demographic-hardcoding barrier) and the whether/when are **facets of one frontier-investigation**, not separate work-items — keep-together. (The who / the barrier / the attribute-KIND / the generalization-mechanism / the whether-when become surfacing items downstream, not Itemize items.)

---

## Item I1 — the niche verification-type definition path

### Stage 2 — Meta-questions + MQA

**MQ1 (verdict-axis) — what is the user asking for?**
identified-ambiguities-list:
- `the-deliverable` — an INVESTIGATION (a finding) of the niche-verification definition path: its shape (how a new verification threads the data + code couplings), the WHO (admin / launcher / data-driven), the WHETHER/WHEN (now-need vs scale-graduation), and the STRUCTURAL BARRIER (the hardcoded demographic layers). Determine-the-frontier, not build.
- `surface-vs-structural` — is the center the SURFACE "who defines it," OR the DEEPER "un-hardcode the demographic vocabulary" (the grounding says the latter is load-bearing)? Both preserved.
- `grain` — a buildable design (the data-driven refactor / schema) vs a frontier-sketch (the shape + the barrier + whether/when, leaning the grounding).

**MQ2 (context-need axis) — what context does the response need?**
identified-ambiguities-list:
- `verdict` (priors/code needed): the verification schema (the `*Type` tables — extensible data); the hardcoded code layers (`attributes.KNOWN_FIELDS` 4-tuple, `verification._FIELD_VERIFICATION`, `matching.parse_filters`/`sql_predicate`, the `advanced_filters` deferral `WARN_ADVANCED`); the seed-only add-path (`db/seed.py`); the operator-verification finding (R1-R8 built; R10 is its named frontier O-2); the `Task.filters` requirement model.
- `kinds`: the definition path (data + the code couplings) · the WHO (admin / launcher-at-task-creation / data-driven) · the attribute KIND (credential-boolean `has_X` vs demographic value `birth_date`) · the generalization mechanism (parameterize / data-drive / credential-KIND) · the whether/when (now / scale-graduation) · the task-side expression (advanced filters).
- `stance`: investigate-the-frontier (not build); REVEAL the hidden coupling (the demographic-hardcoding is the real barrier, not the "who"); CONSOLIDATE the existing data layer (the `*Type` tables ARE already extensible — the gap is the code); the credential-KIND may be a cleaner cut than generalizing the demographic matcher; honest about now-need vs deferred-graduation.

**MQ3 (intent-axis, WHAT) — what is the user trying to accomplish?**
identified-ambiguities-list:
- `determine-the-definition-path` (how a niche verification gets defined + wired) **vs** `expose-the-structural-barrier` (name the demographic-hardcoding wall) **vs** `decide-the-who` (admin / launcher) **vs** `decide-whether/when` (now / scale-graduation). The ask carries all; the structural barrier is likely load-bearing.
- `the-generalization-mechanism` — HOW to un-hardcode: parameterize the demographic matcher? data-drive the attribute↔verification map + the filter-eval from the `*Type` tables? introduce a credential-attribute KIND (boolean presence) distinct from demographic value-attributes? The WHAT-axis mechanism is open.
- `the-task-side-expression` — how a task EXPRESSES a niche requirement (implement `advanced_filters`? a new `basic_filter` kind? a verification-id requirement?). The deferred advanced-filter is the task-side barrier.

**MQ4 (boundary-axis) — what is the user explicitly excluding?**
identified-ambiguities-list (negative spec):
- NOT treating R10 as ONLY "who clicks the button" (the deeper structural barrier is the hardcoded matching/extraction).
- NOT building it now (this is INVESTIGATE-the-frontier — the shape + whether/when, not the build).
- NOT re-opening the extraction UX (R1-R8 settled, built this session).
- NOT ignoring the existing data layer (the `*Type` tables ARE extensible — consolidate that; the gap is the code couplings).
- NOT assuming demographics generalize cleanly (a credential `has_driver_licence` is a different attribute KIND than a value `birth_date`).

**MQA:**
- **reconcile** — MQ1's `surface-vs-structural` and MQ3's `determine-path / expose-barrier / decide-who / decide-when` span the **same joint axis: what the investigation centers on** (the surface who-defines / the structural un-hardcoding / the whether-when). Folded: the deliverable is the niche-verification frontier-investigation AS A WHOLE — the definition path (data + the code couplings) + the structural barrier (the demographic-hardcoding, the load-bearing reveal) + the WHO + the attribute-KIND + the whether/when. The weighting stays open (the user said "dive deep").
- **surface** — irreducible: the **generalization MECHANISM** (parameterize / data-drive / credential-KIND) and the **task-side expression** (the deferred advanced filters) are sub-decisions the investigation must surface but the statement doesn't fix. Named, not adjudicated.

### Stage 3 — Deconstruct + MultiDepth

**Deconstruct tuple:**
- **deliverable:** an INVESTIGATION (a finding) of the niche verification-type definition path — the shape, the structural barrier, the WHO, the attribute-KIND, the generalization mechanism, and the whether/when.
- **kinds:** the definition path (data + the 3 hardcoded code couplings + the task-side) · the structural barrier (the demographic-hardcoding) · the WHO (admin / launcher / data-driven) · the attribute KIND (credential-boolean vs demographic-value) · the generalization mechanism · the whether/when (now / scale-graduation).
- **bounds:** the niche-verification definition path's investigation. Excludes: building now; re-opening the extraction UX; "who clicks" only; ignoring the extensible data layer; assuming demographics generalize cleanly.

*Late-split check:* one frontier-investigation; the who / barrier / KIND / when / mechanism are facets, not separate items. No late split.

**MultiDepth literal-statement:**
"the niche verification-type definition path — let's dive deep into this one" (R10: who defines a new VerificationType / ProofType / attribute when a task requires it, e.g. 'has driver licence' / 'is_married' / 'has university diploma', and how it threads the system).

**MultiDepth identified-purpose-motivation-ambiguities (WHY-axis):**
identified-ambiguities-list:
- `unblock-niche-requirements` — a launcher wants a task requiring "drivers with a licence" / "married users" / "diploma-holders"; the system must support requirements beyond the 4 demographics.
- `reveal-the-latent-coupling` — surface that the verification vocabulary is hardcoded to demographics (a constraint the team may not have named); the investigation's value is the *diagnosis* as much as the path.
- `right-size-the-frontier` — determine whether niche verifications are a now-need or a real-money/scale graduation (they may be rare at launch; the demographic set covers most filtering); inform sequencing.
- `find-the-clean-generalization` — the credential-KIND (boolean `has_X` presence) may be a cleaner cut than parameterizing the demographic value-matcher; the motivation is an elegant un-hardcoding, not a patch.

### Stage 4 — Rephrase (considered articulations)

Bounded by the investigation deliverable-shape, the aggregated ambiguities (the center; the generalization mechanism; the task-side; the WHY motivations), MQ4's NOT-list, and the warm substrate:

1. **The superset:** the full frontier-investigation — the definition path (the extensible data layer + the 3 hardcoded code couplings [KNOWN_FIELDS / _FIELD_VERIFICATION / parse_filters] + the deferred advanced-filter task-side) + the structural barrier (the demographic-hardcoding) + the WHO + the credential-vs-demographic attribute-KIND + the whether/when. (the default reading)
2. **Center the structural barrier:** the investigation centers on the demographic-hardcoding (KNOWN_FIELDS + _FIELD_VERIFICATION + parse_filters/sql_predicate) as the load-bearing WALL a niche verification hits; the who / when / mechanism follow from how to un-hardcode it.
3. **Center the WHO + the definition flow:** admin-defines (a types admin UI / a seed) vs launcher-at-task-creation (naming a requirement auto-creates the type) vs data-driven (the `*Type` tables drive matching + extraction) — the operational definition flow + its owner.
4. **Center the attribute-KIND:** distinguish credential/boolean verifications (`has_driver_licence` — presence) from demographic value-attributes (`birth_date` — a value); design the niche path around the credential-KIND (simpler: presence-match, no value parsing), leaving the demographic matcher as-is.
5. **Center the whether/when (right-sizing):** determine if niche verifications are a now-need or a deferred graduation (rare at launch; the demographic 4-set covers most filtering); output a named trigger + a minimal-now vs full-later split.

---

## Self-check (LAYER 1, single light pass)

- **Mode 1 (premature split):** not fired — count = 1; the facets are one investigation.
- **Mode 2 (late multi-item):** not fired — who / barrier / KIND / when / mechanism are facets, not independent items.
- **Mode 3 (MQ over-extension):** not fired — four canonical axes only.
- **Mode 4 (operation missed):** not fired — all operations emitted.
- **Mode 5/6 (MQ2 axes):** not fired — verdict + kinds + stance all present.
- **Mode 7 (2-shape violation):** not fired — every MQ is an identified-ambiguities-list or the MQ4 exclusions; no commitment. (The structural-barrier is carried as the grounded *territory/premise*, not adjudicated as THE answer; the "center the barrier" reading is preserved as variant 2, not chosen.)
- **Mode 8 (axis conflation):** not fired — MQ3 holds WHAT-axis (determine-path / expose-barrier / decide-who / decide-when / generalization-mechanism / task-side); MultiDepth holds WHY-axis (unblock / reveal-coupling / right-size / clean-generalization).
- **Mode 9 (variant drift):** not fired — all five variants preserve the investigation shape, span identified dimensions, honor the NOT-list (no building, no "who"-only, no UX-reopen, no data-layer-ignore, no demographic-generalization-assumption), stay within substrate.

**Friction:** low-to-moderate. The ask ("dive deep into the niche-verification definition path") is clear and richly grounded. The genuine openness: (a) the center (surface-who / structural-barrier / whether-when), (b) the generalization mechanism (parameterize / data-drive / credential-KIND), (c) the whether/when (now vs graduation). All preserved.

## Self-assessment verdict

**HIGH-PROCEED** — clean self-check (zero fires), low-moderate friction. The framing is well-grounded in the R10 origin + the confirmed hardcoded couplings; the load-bearing openness (the surface-vs-structural center, the generalization mechanism, the credential-vs-demographic KIND, the whether/when) is preserved. Proceed to construct `_branch.md`.
