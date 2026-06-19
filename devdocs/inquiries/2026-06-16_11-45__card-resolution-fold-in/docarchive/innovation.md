# Innovation — Card Resolution Fold-In

## User Input

/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-16_11-45__card-resolution-fold-in/_branch.md
(operating on sensemaking SV6 [spine + skin] + decomposition P1–P7)

## Seed & Methodology Mode

**Seed (gap + dissatisfaction):** SV6 fixed the structure; the open frontier is the *nuances* the user explicitly asked to dig into — the ✓-mark form, editability, the kind dispatch edges, transform's choice-ack, consent-snapshot retention, revise interaction. What design content fills those, and is anything in the spine still hiding a sharp edge?

**Mode:** (a) inherited: **Standard default** (the branch asks to specify-and-fix a behavior; no weighting signal). (b) Alternative: **Contrarian-rethink (Framer-weighted)** — would re-litigate fold-vs-mark, which Sensemaking already adjudicated WITH a tested counter and Critique re-tests next; predictably duplicative. (c) **Decision: default 4G+3F**, with the Inherited Frame Audit forcing explicit challenges to the spine's load-bearing commitments.

**Production-task classification:** P1 (merge — evaluation-criterion/framing: "effective slots is the one store"), P3 (renderer — framing: fold-in), P4 (consent-timing — framing) are meta-decision pieces → piece-level Inversion mandatory. P2/P5/P6/P7 content-production.

## Phase 2 — Generate (7 × 3)

### Lens Shifting (Framer)
- *Generic — dispute-lawyer lens:* read the card as evidence in a future Launcher↔Jumper dispute. → **V-L1: the consent snapshot must record not just the final card but WHICH values were Launcher-chosen vs LLM-proposed** (provenance per slot) — so "the Launcher approved X" is provable. Folds into the persisted snapshot.
- *Focused — colorblind/no-emoji lens:* the ✓ can't be the only signal. → **V-L2: "resolved" is a structured flag on the card item (kind + value + source), not merely a ✓ glyph** — clients render it accessibly (the glyph is one rendering of the flag).
- *Contrarian — the-Launcher-was-right lens:* what if the LLM's proposal was wrong and the Launcher's typed answer should OVERRIDE a slot the LLM already filled (not just empty ones)? → **V-L3: resolutions can fold over NON-empty slots too** (a Launcher correcting a bad proposal), not only answer empty ones. Widens fold-in beyond "blocking questions."

### Combination (Generator)
- *Generic:* effective-slots + the existing `revise` cache → **V-C1: a resolution is a "micro-revise"** — same content-hash discipline, but scoped to one slot, no new run. Reuses the idempotency machinery for re-taps.
- *Focused:* the resolved-set + `_strip_placeholders` slot rendering → **V-C2: a folded slot reuses the exact `unchanged`/`addition` diff path**, just sourced from a resolution instead of `rr.slots` — near-zero new render code (confirms surfacing tr-23).
- *Contrarian:* resolutions + the detection LOG (calibration dataset) → **V-C3: a typed answer is a labeled training signal** — "the LLM proposed ⟨X⟩, the Launcher typed ⟨Y⟩" is a miss the case-file corpus should harvest (route-9 growth data). Resolutions feed eval, not just the card.

### Inversion (Framer)
- *Generic (P3 fold framing — piece-level):* "answered questions fold INTO the draft" → invert: "the draft is ALWAYS the questions; nothing folds — the restatement IS the editable form and every slot is a tap-to-edit field from the start." Depth-iterate: L1 "no question zone" → L2 system-level: **the card could be ONE editable form (every slot a field, filled or empty), not a draft-plus-question-list.** KILLED for MVP (a bigger redesign than the gap needs; the question-zone/restatement split is canon §5.2) — but preserved as a strong **frontier** (form-card) and it sharpens the fold direction: folding is the incremental step toward an all-fields card.
- *Focused (P1 merge — piece-level):* "effective slots = run.slots ⊕ resolutions" → invert: "resolutions ARE the slots; run.slots is just the default." What follows: store one slot map, seeded by the LLM, mutated by resolutions — **no two-store merge, just a mutable slot map with provenance.** SURVIVES as a cleaner model: **V-I1: the draft holds ONE slot map (llm-seeded), resolutions mutate it in place with per-slot source** — eliminates the "merge" entirely; the evil-twin can't exist because there's only one store. Strong.
- *Contrarian (P4 consent-timing — piece-level):* "the consent snapshot is the approve-time card" → invert: "there is NO single snapshot — the consent record is the append-only resolution LOG; the card is always a projection." → **V-I2: consent = the detection-record resolution trail (already persisted), not a card blob**; the card is reproducible from run+resolutions at any time. SURVIVES — and questions whether we even need to re-persist a card blob at approve.

### Constraint Manipulation (Framer — both directions)
- *ADD (generic):* "the card must be reproducible from persisted state alone (no in-memory)" → **V-CM1: every rendered card must be a pure function of (run + resolution records)** — forces server-rebuild, forbids client/optimistic divergence by construction. (Hardens the spine.)
- *ADD (focused):* "a slot may have at most one active resolution" → **V-CM2: re-tapping/changing OVERWRITES the prior resolution** (not append) — keeps mis-tap correction trivial and the slot single-valued. (Codifies the re-tap nuance.)
- *REMOVE (contrarian):* remove "the card_payload column is the consent record" → if consent = the resolution log (V-I2), the persisted card blob becomes optional. **V-CM3: drop persisting card_payload as consent; keep it only as a render cache (or not at all)** — the trail + run is the source of truth. Composes with V-I2.

### Absence Recognition (Generator — patch + redesign)
- *Patch (what the spine MISSES):*
  - **V-A1: a "clear/undo" path** — fold-in lets you CHANGE an answer (overwrite) but is there an UNDO (back to the LLM proposal / back to a question)? The edit affordance must offer "↺ revert to suggestion," not only "type a new value." (A real fold-in hole the nuance list named as "un-done.")
  - **V-A2: partial-progress affordance** — "2 of 3 answered" gives the conversion signal the bare shrinking list doesn't; cheap.
- *Redesign (what a from-scratch design would have):* **V-A3: the card item carries its full lifecycle state** — `proposed → answered(value, source) → edited → reverted` — one state machine per slot, instead of scattered booleans. The renderer becomes a pure function of per-slot state. (Generalizes V-I1's provenance.)
- *Already-present check:* `blocking_remaining` ALREADY does resolution-aware blocking — the spine's "one predicate" isn't new, it's *promoting the existing function to also drive the card* (we're removing a duplication, not adding a system). Names V-A's redesign as mostly *unification*, not new building.

### Domain Transfer (Generator — native source included)
- *Native (web forms / React controlled inputs):* a form field is `value + dirty + source(default|user)`. → **V-D1: model each slot as a controlled field** {value, source: llm|launcher, dirty} — the canonical UI pattern; fold-in = a field flipping from `default` to `user`. Validates V-I1/V-A3 from established practice.
- *Different field (Google Docs suggestion mode):* "suggested edits" you accept/reject, and accepted ones become normal text. → **V-D2: the LLM's proposal is a "suggestion"; tapping a chip ACCEPTS it (becomes normal text); editing REPLACES it; the ✓ = "accepted."** Maps the marked-up-draft to a familiar mental model and clarifies stet ("keep my original" = reject the suggestion).
- *Different field (form wizard progress / Typeform):* one-question-at-a-time with a progress bar. → **V-D3: the question zone is a mini-wizard; the restatement is the growing summary above it** — confirms fold-in's shape (summary grows, questions shrink) is the proven pattern.

### Extrapolation (Generator)
- *Generic (real-LLM era):* the real backend produces richer proposals (split drafts, repair previews) → folding those needs the value to be structured, not a string. → **V-E1: the resolved value is typed per slot** (string for target, list for actions, etc.) so folding a real-LLM proposal works (forward-compat with the structured `proposed_value`).
- *Focused (more clients):* a future mobile client → **V-E2: the resolved-mark + edit affordance must be in the platform-neutral CardPayload** (server-emitted), so any client renders fold-in without new logic — already the spine's server-rebuild, restated as a forward constraint.
- *Contrarian (voice/auto-fill future):* if answers could be auto-suggested from history → resolutions might be system-proposed, not just Launcher-typed; the `source` field (V-D1) already accommodates it. Frontier, no MVP change.

## Inherited Frame Audit

- **Seed central assumption:** "fold-in is the right presentation" — explicitly challenged by Inversion-generic (form-card: no folding, all-fields) → killed for MVP but sharpens fold as the incremental step; mark-in-place remains Sensemaking's documented fallback. Satisfied.
- **P1 merge commitment** (the two-store merge): challenged by Inversion-focused → **V-I1 (one mutable slot map) is arguably superior to the merge** — eliminates the evil-twin structurally (no second store to forget). This is the audit's biggest catch: the spine said "merge two stores"; the inversion says "have one store." Carried HOT to Critique.
- **P3 fold framing:** challenged (form-card inversion). Satisfied.
- **P4 consent-timing commitment** (re-persist card at approve): challenged by Inversion-contrarian → **V-I2/V-CM3 (consent = the resolution log, no card blob)** competes with re-persist-the-card. Carried to Critique.
- **Audit verdict:** two spine commitments (the merge model; the consent-snapshot form) now have live structural challengers (V-I1, V-I2). No override — these go to Critique as genuine forks.

## Phase 3 — Test (5-test cycle)

| # | Candidate | Novel | Scrutiny (strongest objection → outcome) | Fertile | Actionable | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| V-I1 | one mutable slot map (llm-seeded, resolution-mutated, per-slot source) | ✓ | "rewrites the run's slot storage" → survives: it's a `effective_slots`-shaped view OR an actual single store; either way ONE read-path. Kills the evil-twin by construction (no raw store to mis-read) | ✓✓ | ✓ | inversion + domain (V-D1 controlled field) — 2 grounds | **ACTIONABLE — supersedes P1's "merge" framing; the slot becomes {value, source}** |
| V-D1 | slot as controlled field {value, source, dirty} | ✓ | established UI pattern; "over-modeling for MVP?" → survives: source is needed for V-L1 provenance + revert (V-A1) | ✓ | ✓ | domain transfer (native) + V-I1 | **ACTIONABLE → P1/P3 (the slot model)** |
| V-A1 | revert-to-suggestion (undo), not only overwrite | ✓ | "extra affordance" → survives: the nuance list explicitly named "un-done"; cheap given source field (revert = drop the resolution) | ✓ | ✓ | absence (patch) | **ACTIONABLE → P3/P5 edit affordance = {change, revert}** |
| V-CM2 | re-tap OVERWRITES (single active resolution per slot) | ✓ | survives (matches add_resolution today) | ✓ | ✓ | constraint-ADD | **ACTIONABLE → P1 (codify)** |
| V-D2 | suggestion-mode mental model (accept/reject/replace; ✓=accepted; stet=reject) | ✓ | "just framing" → survives: it cleanly resolves the kind-dispatch (A5) — accept=chip, replace=typed, reject=stet — into ONE model | ✓ | ✓ | domain transfer + A5 | **ACTIONABLE → P3/P6 (the canon framing + kind dispatch)** |
| V-C2 | folded slot reuses unchanged/addition diff path | ✓ | survives (near-zero new render) | ✓ | ✓ | combination | **ACTIONABLE → P3 (low-cost impl)** |
| V-CM1 | card = pure fn of (run + resolutions) | ✓ | survives (hardens server-rebuild) | ✓ | ✓ | constraint + V-I2 | **ACTIONABLE → P4 (rebuild-live invariant)** |
| V-L1 | per-slot provenance in the consent snapshot | ✓ | "audit-gold-plating for MVP" → REFINED: the `source` field (V-D1) gives provenance for free; the snapshot records it, no extra structure | ✓ | ✓ | lens + V-D1 | **ACTIONABLE (folded into V-D1's source) → P4** |
| V-L2 | resolved = structured flag, not a glyph | ✓ | survives (accessibility) | ✓ | ✓ | lens | **ACTIONABLE → P3 schema (resolved carries kind+value+source)** |
| V-A2 | partial-progress affordance ("2 of 3") | ✓ | "scope" → survives small; one line from `unresolved_blocking` count | – | ✓ | absence | **ACTIONABLE (small) → P3** |
| V-C3 | resolutions as eval training signal (proposed vs typed = a miss) | ✓ | survives but exceeds this inquiry | ✓✓ (route 9/16) | partial | combination | **DEFERRED — revival: case-file/eval harness work; the source+value already persist, so the data is there** |
| V-E1 | typed-per-slot resolved value | ✓ | survives (forward-compat structured proposals) | ✓ | ✓ | extrapolation | **ACTIONABLE → P1 (value typed per slot)** |
| V-I2 | consent = resolution log, drop the card blob | ✓ | strong: "the trail IS the record; a card blob is derivable" → **REFINED not adopted-wholesale**: keep persisting the approve-time card as a convenience snapshot, BUT the authoritative consent = run + resolution log (the card is reproducible). Best of both: a snapshot for humans, the log for truth | ✓ | ✓ | inversion + constraint-REMOVE | **REFINE → P4: consent = log (authoritative) + approve-card (snapshot); card is a pure projection** |
| V-L3 | fold over NON-empty slots (correct a bad proposal) | ✓ | "widens scope past blocking questions" → survives PARTIALLY: editing an already-filled slot is the SAME overwrite path; but it's not a *blocking question*, so it's "edit the draft" not "answer a question" — fold-in handles it via the edit affordance on EVERY slot line, not just answered ones | ✓ | ✓ | lens inversion | **ACTIONABLE (bounded) → P3: edit affordance on all slot lines; non-empty edits are overwrites, don't gate** |
| K1 | form-card (no question zone; all slots are fields) | killed MVP (bigger than the gap; §5.2 split is canon) | | ✓✓ frontier | | | **KILLED → frontier (form-card as the post-fold evolution)** |
| V-A3 | full per-slot lifecycle state machine | ✓ | "over-engineering MVP" → REFINED to the minimal {value, source} (V-D1); the full machine is the frontier with form-card | partial | – | absence-redesign | **DEFERRED → folds to V-D1 at MVP; full FSM at form-card** |

**RE-TEST TRIGGER scan:** V-I1 (one slot map) recasts the committed P1 "merge" framing — re-test the spine: SV6's "effective_slots merge" and decomposition's "P1 hub" still HOLD, but their *internal model* improves from "merge two stores" to "one {value,source} slot map, llm-seeded, resolution-mutated." The spine's GUARANTEE (one read-path; approve+card+predicate read the same slots) is unchanged and in fact *strengthened* (structurally impossible to read a raw store). V-I2 recasts P4's consent-timing — refined to "log authoritative + card snapshot," not a flip. No spine point is invalidated; two are sharpened.

**Artifact-grounding:** claims checked against code — `add_resolution` overwrites (`rec.resolution = kind`) ✓ (V-CM2 matches); `proposed_value` is already typed (str/list/dict) ✓ (V-E1 grounded); resolution records already persist `resolution_value` ✓ (V-C3/V-I2 data exists); `blocking_remaining` already resolution-aware ✓ (V-A "unification not new"); `_strip_placeholders`/slot path renders filled slots ✓ (V-C2).

## Assembly Check

- **The controlled-slot spine (emergent):** V-I1 + V-D1 + V-CM2 + V-E1 + V-L1 compose into ONE model — **each normal-form slot is a controlled field `{value, source: llm|launcher, kind}`**, llm-seeded, resolution-mutated in place, single-valued (overwrite), typed, provenance-carrying. This *replaces* P1's "merge two stores" with "one slot map" — the evil-twin becomes structurally impossible (there is no second store to forget to read), and provenance/forward-compat come for free. The biggest emergent: the spine gets *simpler and safer*.
- **The suggestion-mode framing (emergent):** V-D2 + V-A1 + V-L3 compose the user model — the LLM's fills are *suggestions*; a chip **accepts**, typing **replaces**, stet **rejects**, and a folded slot offers **change** + **revert**. This is the §5 canon framing AND it resolves the kind-dispatch (A5) into one coherent vocabulary. Every slot line is editable; answered ones are ✓-accepted; only unresolved *blocking* ones gate.
- **The consent model (emergent):** V-I2-refined + V-CM1 + V-L1 — consent = the run + the resolution log (authoritative, already persisted, reproducible), with the approve-time card persisted as a human-readable snapshot carrying per-slot provenance. Drops nothing; clarifies what's truth (log) vs convenience (card blob).
- **Axis coverage:** slot-model (V-I1/D1) · interaction (D2/A1/L3) · consent (I2/CM1/L1) · accessibility (L2) · progress (A2) · forward-compat (E1/E2) · eval (C3 deferred) — no axis without a variant.
- **Per-piece trace:** P1 → V-I1/D1/CM2/E1 (slot model supersedes merge) · P2 → unchanged (unification, V-A) · P3 → V-C2/D2/L2/L3/A2 + fold · P4 → V-I2-refined/CM1/L1 · P5 → V-A1 (change+revert) · P6 → V-D2 framing + §5 addendum · P7 → tests incl. the evil-twin-impossible assertion. All pieces traced.

## Telemetry

- Generators: 4/4 · Framers: 3/3
- Convergence: YES — V-I1+V-D1 (slot-as-controlled-field) reached from inversion AND domain-transfer independently; the consent model from inversion+constraint
- Survivors tested: 16 (12 ACTIONABLE incl. the slot-model spine, 2 REFINED [V-I2 consent, V-L1 provenance folded in], 2 DEFERRED [V-C3 eval, V-A3 full-FSM], 1 KILLED→frontier [form-card])
- Piece classification: P1/P3/P4 meta-decision (Inversion compliance: **satisfied** — each got a piece-level inversion that produced a live challenger); P2/P5/P6/P7 content-production
- Failure modes: none observed — the uncomfortable inversions (one-slot-map, log-as-consent, form-card) were built at full strength; two improved the committed spine rather than being dismissed (anti-survival-bias: the spine's own "merge" framing was superseded by V-I1, not protected)
- **Overall: PROCEED**
