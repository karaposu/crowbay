# Branch: The Proof Verdict — design deep-dive

## Source Input

```text
2. "Verification" is two different things — and you built the other one. Attribute verification (who you are — built) vs the proof verdict (did you do the task → moves money — not built). The recent burst was the first; the loop needs the second. (approve_jump is neither — that's the Launcher picking a Jumper.)

lets dive deep into this and discuss how it should be and how it shouldnt be and how it should be flexibale to handnle user's dynamic tasks

CONTEXT: Crowdjump. The "proof verdict" = the money-loop step where, after a Jumper submits a screen-recording proving they did a task, someone (operator and/or Launcher and/or AI) rules pass/fail, and that ruling triggers settlement. NOT built (only the settlement spine exists). DISTINCT from attribute-verification (Proof Uploading R1/R2/R3, built) and approve_jump (Launcher selecting a Jumper). Hard part: tasks are DYNAMIC/arbitrary, so the verdict must judge "was THIS task done?" across an open-ended task space. The "clarifier" (task-consumer LLM, built but off) already structures posted tasks. Ask: how the proof verdict SHOULD work, how it SHOULDN'T, how it stays FLEXIBLE for dynamic tasks.
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-20_02-05__proof-verdict-design/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** [I1]
- **Verdict:** HIGH-PROCEED
- **Flagged conditions:** none. Carried note — the **load-bearing axis is "where the per-task definition-of-done comes from"** (the clarifier's structured parse? the Launcher's free-text? the operator's judgment? the Jumper's claimed evidence?); the dynamic-task flexibility lives there. "How it shouldn't be" (anti-patterns) is a first-class deliverable.

## Question

**Literal:** "lets dive deep into [the proof verdict] and discuss how it should be and how it shouldn't be and how it should be flexible to handle user's dynamic tasks."

One work item — a **proof-verdict design deep-dive** — whose ask-type is open (MQ1): a **normative design** (with explicit do's + don'ts), an exploratory **discussion**, or a buildable **spec**. The scope is open too: the verdict **authority + mechanism** (who rules, what triggers the money), the verdict **criteria** (how "done" is defined for an arbitrary task), or **both**.

The action-endpoint (MQ3) spans: design a **fair/correct** verdict (never pay for undone work, never withhold honest work — anti-fraud + anti-dispute) / a **scalable** verdict (no operator bottleneck) / a **general** verdict (works for any task with no per-task code) — with the **dynamic-generality** emphasized.

## Goal

**Deliverable (Deconstruct):** a normative design / position — `(prose design + a recommended architecture + an anti-pattern list + the definition-of-done approach)`, bounded to the proof-VERDICT step of the money loop, across the open task space.

**Why this is wanted (WHY-axis, preserved open):** `[get-the-money-correctness-right BEFORE building (the verdict moves money) vs avoid-a-per-task-engineering-treadmill (flexibility = no hand-coding each task kind) vs preserve-trust/fairness (a bad verdict kills the marketplace) vs future-proof-for-scale (manual now, AI-automatable later without a redesign)]`.

**Context the answer needs (MQ2):**
- `verdict`: how the verdict couples to the **clarifier** (does the per-task "expected outcome" come from its structured parse?) and to **settlement** (the verdict fires payout/refund).
- `kinds`: the **dynamic-task taxonomy** + the **proof modality** (screen-recording; the on-screen evidence each task implies).
- `stance`: the verdict **authority at launch** — manual operator / Launcher-self / AI-assisted / hybrid / staged.

**Joint axis (MQA surface):** the design stands or falls on **where the per-task "definition of done" comes from** — it threads the scope, the clarifier-coupling, and the general-verdict. The flexibility-for-dynamic-tasks IS this axis; center the inquiry on it.

**Negative spec (MQ4):** "how it SHOULDN'T be" is an explicit deliverable (anti-patterns). It is NOT attribute-verification and NOT approve_jump. Implied exclusion: NOT a rigid / hardcoded-per-task-type verdict. Open: design-it vs build-it-now.

## Considered Articulations

**Item I1 — the proof-verdict design:**
1. **Authority-first** — design who rules (operator / Launcher / AI / hybrid) + how the ruling triggers settlement, with each model's do's/don'ts; flexibility from a general judge over any task.
2. **Criteria-first (definition-of-done)** — design how "was this task done?" is defined per dynamic task, sourced from the clarifier's structured parse; flexibility = the acceptance spec is **data, not code**.
3. **Proof-shape** — design what counts as proof per task kind (expected on-screen evidence) and how the verdict matches proof to expectation; flexible because the proof-template is *derived from the task*.
4. **Anti-pattern-led** — lead with how it shouldn't be (hardcoded per-task logic; operators guessing with no criteria; Launcher judges unilaterally; AI auto-approves with no audit) and derive the should-be.
5. **Full normative design (all facets)** — authority model + clarifier-sourced definition-of-done + proof-matching + settlement trigger + dispute path, with do's/don'ts throughout and **dynamic-task flexibility as the spine**.

## Scope Check

Question covers goal. IN-scope (Deconstruct bounds) = the proof-verdict step across the dynamic task space (authority + definition-of-done + proof-matching + settlement-trigger + the anti-patterns). OUT-of-scope (MQ4) = attribute-verification, approve_jump, and (likely) actually building it now — this is a *design* deep-dive.

**Specific-vs-pattern:** the ask is the proof-verdict *pattern* across all dynamic tasks (not one example task), so the broader pattern IS the scope — center on the general definition-of-done mechanism.

## Relationships
- RELATED: `devdocs/inquiries/2026-06-20_01-32__project-progress-gaps-priorities/` (this dives into gap #2 — the proof verdict — of that progress review).
- RELATED: `devdocs/inquiries/2026-06-12_11-59__task-consumer-llm-detections/` + `devdocs/inquiries/2026-06-12_10-43__crowdjump-task-meta-definition/` (the clarifier / task-meta work that structures tasks — the likely source of the per-task definition-of-done).
