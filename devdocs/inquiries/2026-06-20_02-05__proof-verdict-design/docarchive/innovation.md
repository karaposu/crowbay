# Innovation — Leverage Points on the Proof-Verdict Design

## User Input

```
_branch.md + sensemaking.md + decomposition.md + surfacing.md. Non-obvious moves on: the open AUTHORITY knob (AI leverage without auto-approve risk), the FLEXIBILITY mechanism (per-task criterion capture → consistent general judge), the dispute path, the citeable-criterion hidden-coupling risk, and whether a recording is always the right proof. Leverage: the clarifier is the verdict's mirror; the extraction_capabilities checklist pattern exists.
```

**Seed (Collision):** "the verdict checks a recording against a frozen criterion — but a *prose* criterion is hard to check consistently, the operator is a bottleneck, and AI-auto-approve is dangerous. What form of the criterion + authority dissolves all three at once?"

**Methodology mode:** inherited = **Generator-weighted exploration** (the ask says "surface leverage points a plain reading misses"). Alternative = Standard-default (balanced ship-ready) — would restate the SV6 spine tidily, low marginal value. **Decision:** Generator-weighted with strong Framer presence.

---

## Phase 2 — Generate (mechanism outputs)

### Lens Shifting → **C1: the verdict IS a proof-time clarifier — reuse the engine.**
Shift the lens from "the verdict is a new thing" to *"the clarifier and the verdict are the two ends of one loop"*: the clarifier runs an LLM + code-executors over a task to detect issues → structured result; the verdict runs the **same engine shape** over a (criterion, recording) pair to detect satisfaction → structured pass/fail. The verdict reuses the clarifier's **detection-engine architecture**, not just its output. One engine pattern, both ends.

### Combination → **C2: the criterion as an ACCEPTANCE CHECKLIST of observable items (not prose).**
Combine {criterion-as-data} + {the clarifier captures it} + {the citeable-criterion risk}. The fix for "a prose criterion is hard to check consistently": the clarifier emits the completion criterion as a **checklist of observable sub-conditions** — *"the recording shows: (a) navigated to <target>, (b) performed <action>, (c) <confirmation> visible."* The verdict becomes **check each box → pass/fail + per-item reason.** This single move resolves the hidden-coupling risk (the checklist IS citeable), delivers consistency (two judges check the same boxes), and stays per-task data.

### Inversion
- **C3: "the judge evaluates the proof" → "the Jumper asserts the checklist; the judge verifies the assertions."** At submission the Jumper checks each box ("I did (a),(b),(c)") with the recording as evidence; the verdict *verifies asserted-vs-shown* rather than judging open-endedly. (This fills the surfaced gap — the proof carries no structured claim today.) Lighter, and it makes a false claim auditable.
- **C4 (system-level): "manual now, AI later" → "AI DRAFTS the verdict from day one; a human always decides."** The AI never auto-approves — it **pre-fills the checklist verdict** (a draft pass/fail + reason per item) and the operator confirms/overrides. AI leverage immediately, zero auto-approve risk. Full automation later becomes a **confidence-threshold change** (auto-approve only above X confidence, for low-stakes), not a redesign — because the basis + checklist are fixed.

### Constraint Manipulation
- **ADD "the criterion must be a checklist of observable items"** → forces the clarifier to emit checkable criteria + makes the verdict mechanical → consistency + automatability. (This is C2 as a constraint.)
- **REMOVE "a recording is the only proof" → C5: the proof MODALITY is per-task, chosen by the clarifier.** Some tasks have a *better* proof than a recording: "leave a public review" → the **review URL** (the platform can fetch + check it directly); "sign up" → a confirmation the platform can verify; "test my app flow" → a recording. The clarifier picks the **required proof modality** as part of the acceptance spec. Widens flexibility beyond video and makes some verdicts *directly checkable* (no human at all).

### Absence Recognition
- **Patch-level → C6a: there is no first-class `acceptance_spec` field.** The criterion is implied inside `normalized_slots`; the verdict needs an explicit, frozen `acceptance_spec` (checklist + required proof modality) as a task field distinct from the free-text `desc`.
- **Redesign-level → C6b:** if designed from scratch, a task would carry an **acceptance contract** (the checklist + proof modality + the dispute terms) and the verdict would be a pure function over it. The absence: that contract isn't first-class yet.
- **Already-present-in-different-form → C6c:** the attribute-extraction **`extraction_capabilities` checklist** (the operator's guided form for reading attributes off an ID) is *already* "a general operator filling a per-item checklist." The proof-verdict checklist is **the same pattern** applied to task-completion — not a new invention.

### Domain Transfer
- **C7: acceptance-test / "definition of done" (software QA).** These are literal QA terms. A task's criterion = an **acceptance test**; the recording = the test evidence; the verdict = test pass/fail. The Gherkin *Given/When/Then* shape maps onto the task normal form *"[do action] on [target] until [end-state]"* — so the checklist has a proven authoring shape.
- **C8: content-moderation's tiered authority.** Platforms judge arbitrary user content via **auto-filter → human review → appeal.** The verdict's authority progression is the same tiering: **AI-pre-screen → operator → dispute(=appeal).** Domain-proven, and it makes the dispute path (P4b) just "the appeal tier."

### Extrapolation → **C9: the checklist is the form that survives task-complexity growth.**
If tasks get more dynamic/multi-step, a *single* observable end-state under-captures them; a **multi-item checklist** scales (one box per step). Extrapolating, criterion-as-checklist is the representation that doesn't break as the task space grows — and the per-item verdict gives **partial-credit / partial-failure** signal a binary criterion can't.

---

## Phase 3 — Test (5-test survival)

| Cand | Novelty | Scrutiny survival | Fertility | Actionable | Mech-independence | Verdict |
|---|---|---|---|---|---|---|
| **C2** criterion-as-checklist | HIGH | Strong — resolves citeability + consistency + data-not-code at once | spine for everything below | YES — clarifier emits a checklist | Combination+Constraint+Absence converge | **ACTIONABLE** |
| **C4** AI-drafts / human-decides | HIGH | Strong — AI leverage with zero auto-approve risk; automation = a threshold later | reshapes the authority progression | YES — AI pre-fills, operator confirms | Inversion+Domain(moderation) converge | **ACTIONABLE** |
| **C5** per-task proof modality | HIGH | Strong — some proofs are directly checkable (URL); not all tasks suit video | widens flexibility + removes humans for some | YES — clarifier picks modality | Constraint+Domain | **ACTIONABLE** |
| **C1** verdict = proof-time clarifier | MED | Strong — same engine shape, proven at post-time | reuse, not rebuild | YES — mirror the clarifier engine | Lens+Absence(C6c) | **ACTIONABLE** |
| **C8** tiered authority (moderation) | MED | Strong — auto→human→appeal is industry-standard | structures P3 + P4b together | YES — stage the authority | Domain+Inversion(C4) | **ACTIONABLE** |
| **C6a/b** first-class `acceptance_spec` | MED | Strong — the checklist needs a home distinct from desc | enables C2 storage | YES — add the field | Absence | **ACTIONABLE** |
| **C3** Jumper asserts the checklist | MED | Partial — self-serving claims; survives only as *evidence-to-verify*, not trust | lightens the verdict + audits false claims | YES, as an input | Inversion-only | **DEFERRED** (revival: when the checklist exists for the Jumper to assert against) |
| **C9** checklist scales to multi-step | MED | Strong — partial-credit signal | future-proofs the form | YES (design the checklist as a list) | Extrapolation+Combination | **ACTIONABLE (as a why)** |
| **C7** acceptance-test framing | MED | Strong — QA-proven authoring shape | gives the checklist a template | YES (Given/When/Then) | Domain | **ACTIONABLE (as a shape)** |

---

## Assembly Check — the emergent architecture

The ACTIONABLE survivors converge on **one spine a plain reading misses:**

> ### The ACCEPTANCE CHECKLIST is the load-bearing artifact of the whole verdict.
>
> The per-task criterion is captured (by the clarifier, at post-time, frozen) as a **structured acceptance checklist** — *a list of observable items + the required proof modality* — stored in a first-class `acceptance_spec` field (C2 + C5 + C6a). This one artifact simultaneously delivers all four properties the design needs:
> 1. **Fairness** — the Jumper sees each item before working (knows the exact bar).
> 2. **Consistency** — every judge checks the *same boxes* (the citeable-criterion risk dissolves — each box is the citation).
> 3. **Flexibility** — the checklist is per-task **data** the *general* clarifier fills; the *general* judge checks any checklist against any proof. No per-task code; it scales to multi-step tasks as more boxes (C9).
> 4. **Swappable authority** — the judge is *whoever runs the checklist*: **operator now → AI-DRAFTS-the-checks + operator-confirms (C4) → AI-auto above a confidence threshold for low-stakes**, with the **dispute path = the appeal tier** (C8). Each step is a threshold change, not a redesign, because the checklist (basis) is fixed.
>
> And the **proof modality is per-item** (C5): a checklist item can be satisfied by a recording, a fetchable URL, a confirmation, or an API signal — so some items are **directly machine-checkable with no human at all**, while the rest ride the human/AI judge.

**The reuse story (nothing greenfield):** the verdict is the **clarifier's mirror** (same detection-engine, proof-time end — C1), and the checklist is the **`extraction_capabilities` pattern** (a general operator filling a per-item guided form — C6c) applied to task-completion instead of attribute-extraction. The project already has both halves of the pattern.

**On the anti-patterns (the shouldn't-be), sharpened by the checklist lens:** a *prose-only* criterion (no checklist) is itself an anti-pattern — it's what forces operators to guess and re-derive "done." So "criterion-as-prose" joins the shouldn't-be list, and "criterion-as-frozen-observable-checklist" is the should-be.

---

## Telemetry

- Coverage: all 7 mechanisms fired (4 Generators + 3 Framers).
- Convergence: C2 (checklist) reached by Combination + Constraint + Absence + (as a scaling form) Extrapolation → high confidence it's the spine.
- Inherited-frame audit: the seed's assumption "the criterion is prose / the judge is a person / the proof is a recording" was each explicitly challenged (C2 prose→checklist; C4 person→AI-draft; C5 recording→per-task modality). Audit does not fire.
- Survivors: 8 ACTIONABLE + 1 DEFERRED (C3).
- Failure modes checked: premature-evaluation (held to Phase 3); innovation-without-grounding (every candidate cites a real piece: the clarifier engine, normalized_slots, extraction_capabilities, the prior settlement engine); survival-bias (C3 kept DEFERRED — self-serving-claim weakness named).
