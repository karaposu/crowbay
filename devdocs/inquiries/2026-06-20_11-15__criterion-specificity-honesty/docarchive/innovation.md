# Innovation — Leverage Points on Calibrated Criterion-Generation

## User Input

```
_branch.md + sensemaking.md + decomposition.md + surfacing.md. Non-obvious moves on: the HONESTY mechanism (enforce grounding structurally, given the grounding check itself has the calibration risk — P2↔P3), the META-criterion REPRESENTATION (prose vs per-slot structured), the LLM-can't-self-assess-confidence problem, and whether the missing concreteness can come from elsewhere (Launcher, recording). Leverage: the clarifier's ⟨inferred-placeholder⟩ syntax; RAG cite-or-abstain; contract/TDD specify-outcome-not-method.
```

**Seed (Dissatisfaction):** "the honesty mechanism is circular — we ask an LLM that's confidently-wrong to know when it's confidently-wrong. What structure breaks the circularity, and where does the concreteness the LLM lacks actually come from?"

**Methodology mode:** inherited = **Generator-weighted exploration** (surface leverage points). Alternative = Standard-default — would restate the SV6 ladder; low marginal value. **Decision:** Generator-weighted with strong Framer presence.

---

## Phase 2 — Generate (mechanism outputs)

### Lens Shifting → **C1: the missing concreteness arrives at VERDICT-time, in the recording — the criterion doesn't need it.**
Shift the lens from "the criterion must be concrete now" to *"the recording is where the actual screen appears."* The LLM doesn't know the obscure site's signup screen — but **the Jumper's recording will show it.** So a meta criterion ("show a signup completed on <target>") is *filled with concrete evidence by the recording* at verdict-time. The concreteness the generator lacks isn't missing — it's just **supplied later, by the proof itself.** Meta-criterion + recording = a concrete verdict.

### Combination → **C2: concreteness is ASSEMBLED across three participants, not produced by one.**
Combine {LLM knows the pattern} + {Launcher knows the target} + {recording shows the UI}. No single party has all the concreteness, and none needs to: the **LLM grounds the pattern** (what a signup is), the **Launcher grounds the target** (pastes the obscure URL), the **recording grounds the actual UI** (at verdict-time). Criterion-generation is a *division of epistemic labor* — each party supplies the concreteness it actually has.

### Inversion
- **C3 (the user's instinct, sharpened): "as concrete as possible" → "as ABSTRACT as possible while still judgeable."** The goal is the **minimal observable invariant** — the *least*-specific criterion that still pins the outcome. Over-specifying is the active risk (a pixel-exact criterion is *wrong* for a variable UI). So don't "concretize where you can" — **abstract to the invariant, and concretize only the load-bearing.**
- **C4 (system-level): "the LLM abstains when unsure" → "the SCHEMA forbids ungrounded concreteness."** Honesty shouldn't depend on the LLM *choosing* to abstain (circular — it can't self-assess). Instead, make a concrete value **structurally require a provenance source**; a concrete slot with no source is **rejected by validation**, forcing it to meta. The system makes hallucination *un-representable*, rather than asking the LLM not to do it.

### Constraint Manipulation
- **ADD "every concrete slot carries a provenance tag {launcher-text | known-referent | inferred}"** → honesty becomes **auditable data**: the Launcher (and the verdict) can see exactly which specifics are *inferred* (suspect) vs *sourced*. The ⟨inferred-placeholder⟩ syntax the clarifier already uses **is** this tag in embryo — the angle brackets mean "inferred, confirm me."
- **REMOVE "the criterion must be fully resolved at post-time" → C5: progressive concretization.** A criterion can stay partly-meta at post and *sharpen* once the **first Jumper's recording** (or the Launcher's review of it) reveals the real UI. (Powerful for repeat tasks — but it moves the bar, so it's bounded: it can sharpen *incidental* detail, never loosen the *outcome*.)

### Absence Recognition
- **Patch-level → C6a:** there's no **provenance / specificity-level field** on the criterion today — the proposals don't carry "where this came from / how sure."
- **Redesign-level → C6b: the criterion is a PER-SLOT structured object, not one prose string.** Each slot = `{value, level (concrete|meta), provenance}`. The `[target]` can be concrete-from-Launcher *while* the `[action-path]` is meta — **calibration is per-slot, not per-criterion.** This is the key representational move: "the criterion is X% concrete" is wrong; *each slot* has its own honesty level.
- **Already-present → C6c:** the clarifier's `⟨inferred URL⟩?` placeholder is already a per-slot "this is inferred, confirm it" marker — the structured-per-slot form is **half-built**.

### Domain Transfer
- **C7: RAG's "cite-or-abstain."** Grounded generation's core rule: assert a fact only with a retrieved source, else say "I don't know." Apply directly — a concrete specific requires a citation (the Launcher's text span, or a known-referent); ungrounded → abstain to meta. The **established anti-hallucination pattern** is exactly the honesty mechanism.
- **C8: contract law / TDD — "specify the outcome, not the method."** A contract pins the *deliverable* + an *acceptance test* and deliberately leaves the *method* to the performer; a unit test asserts *observable behavior*, not implementation. So **abstracting the UI path is not a weakness — it's correct design.** The criterion *should* under-specify the method. This reframes "meta" from "a sad fallback" to "the right level for the incidental."

### Extrapolation → **C9: per-target knowledge accretion (cold-meta → warm-concrete over time).**
If many tasks target the same site (many "sign up to X"), the platform **accumulates** concrete knowledge of X — from prior Launchers' pastes + prior approved recordings. So **meta is the cold-start; concreteness accretes per-target.** A target seen 50 times becomes concretely known even if no single LLM knew it. The verification-capability envelope grows *per-target*.

---

## Phase 3 — Test (5-test survival)

| Cand | Novelty | Scrutiny survival | Fertility | Actionable | Mech-independence | Verdict |
|---|---|---|---|---|---|---|
| **C6b** per-slot structured criterion | HIGH | Strong — calibration is genuinely per-slot (concrete target + meta path) | the representational spine | YES — `{value, level, provenance}` per slot | Absence+Combination+Constraint converge | **ACTIONABLE** |
| **C7** cite-or-abstain grounding | HIGH | Strong — the proven anti-hallucination pattern, applied 1:1 | the honesty rule | YES — require a source per concrete value | Domain+Inversion(C4) converge | **ACTIONABLE** |
| **C4** schema forbids ungrounded concreteness | HIGH | Strong — breaks the circularity (not LLM-choice; validation) | makes hallucination un-representable | YES — reject sourceless concrete slots | Inversion+Constraint+Domain | **ACTIONABLE** |
| **C1** recording supplies the concreteness | HIGH | Strong — the screen the LLM lacks IS in the proof | dissolves the core worry | YES (meta + recording = concrete verdict) | Lens+Combination | **ACTIONABLE** |
| **C2** concreteness assembled across 3 parties | MED | Strong — division of epistemic labor | reframes the whole problem | YES (route each slot to its source) | Combination+Lens | **ACTIONABLE** |
| **C3** minimal-invariant (abstract as possible) | MED | Strong — over-specifying is the active risk | corrects "concrete where possible" | YES (target the least-specific judgeable) | Inversion | **ACTIONABLE** |
| **C8** specify-outcome-not-method | MED | Strong — contract/TDD-proven | reframes meta as correct, not fallback | YES (a framing) | Domain | **ACTIONABLE (as a framing)** |
| **C3-tag** provenance tag as data | MED | Strong — auditable honesty; ⟨...⟩ exists | makes C6b concrete | YES | Constraint+Absence | **ACTIONABLE** |
| **C9** per-target accretion | MED | Strong but later — needs volume | future-proofs | YES, deferred | Extrapolation | **DEFERRED** (revival: when a target recurs ≥N times) |
| **C5** progressive concretization | MED | Partial — moves the bar (fairness risk) | useful for repeat tasks | conditional | Constraint-only | **DEFERRED** (revival: repeat-task volume; bounded to incidental-only) |

---

## Assembly Check — the emergent architecture

The ACTIONABLE survivors converge on **one architecture a plain reading misses:**

> ### The criterion is a PER-SLOT calibrated object, grounded by cite-or-abstain, with concreteness assembled across the three participants.
>
> 1. **Per-slot structure (C6b):** the criterion is `{ [target]: {value, level, provenance}, [action]: {...}, [outcome]: {...} }` — **not one prose string with one confidence.** Each slot is independently concrete-or-meta. (The clarifier's `⟨inferred⟩` placeholder is this half-built — C6c.)
> 2. **Cite-or-abstain grounding (C7 + C4):** a slot may be **concrete only with a provenance source** (the Launcher's text, or a genuinely-known referent). The **schema rejects a sourceless concrete slot**, forcing it to meta — so hallucination is *un-representable*, not *discouraged*. This **breaks the P2↔P3 circularity**: honesty isn't the LLM self-assessing; it's *structural* (no source → no concrete value), with the Launcher's confirm as the second check on what *is* sourced.
> 3. **Three-party concreteness assembly (C2 + C1):** each slot is filled by whoever actually knows it — **LLM** grounds the pattern/outcome-invariant, **Launcher** grounds the target (pastes the URL), and the **recording** grounds the actual UI at verdict-time. The concreteness the LLM lacks isn't missing — it's **sourced from the Launcher (post) or the recording (verdict)**.
> 4. **Minimal-invariant target (C3 + C8):** aim for the *least*-specific criterion that still pins the observable outcome — abstracting the method is *correct design* (contract/TDD), not a fallback. Concretize a slot only when it's load-bearing *and* grounded.

**This dissolves the user's worry precisely:** "the LLM can't know the obscure signup screen" → it **doesn't need to** — the *screen* is an incidental slot the **recording** grounds; the only load-bearing slot is the **target**, which the **Launcher** grounds. The LLM grounds only the **outcome-invariant** ("an account was created"), which it genuinely knows. Each party supplies the concreteness it has; the schema forbids anyone (especially the LLM) from faking the concreteness it doesn't.

**The honesty answer, sharpened:** don't ask the LLM to be honest — **make dishonesty un-representable** (sourceless concrete = schema-rejected), **distribute** the concreteness to whoever holds it, and **default to the minimal observable invariant**. Self-assessed confidence is never the mechanism.

---

## Telemetry

- Coverage: all 7 mechanisms fired (4 Generators + 3 Framers).
- Convergence: C6b (per-slot) + C7 (cite-or-abstain) + C4 (schema-forbids) reached by Absence + Domain + Inversion + Constraint → high confidence on the honesty architecture.
- Inherited-frame audit: the seed's assumption "honesty = the LLM choosing to abstain" was explicitly challenged (C4 schema-forbids; C2 distribute-the-concreteness — it's not the LLM's burden alone). Audit does not fire.
- Survivors: 8 ACTIONABLE + 2 DEFERRED (C9, C5).
- Failure modes checked: premature-evaluation (held to Phase 3); innovation-without-grounding (every candidate cites a real anchor: the ⟨inferred⟩ syntax, RAG, the normal-form slots, the recording); survival-bias (C5 progressive-concretization kept DEFERRED — the bar-moving fairness risk named).
