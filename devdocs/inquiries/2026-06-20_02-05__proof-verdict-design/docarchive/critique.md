# Critique — The Proof-Verdict Design

## User Input

```
_branch.md + all prior outputs. Evaluate the proof-verdict design: the SV6 spine (frozen criterion + chain + basis⟂authority + operator-launch + dispute), and the innovation survivors — C2 acceptance-checklist, C4 AI-drafts/human-confirms, C5 per-task proof modality, C8 dispute-as-appeal. Stress-test: does the checklist really handle arbitrary dynamic tasks? does AI-drafts really de-risk auto-approve? is the dispute path real recourse at launch? Ground in the clarifier/code reality.
```

---

## (a) Dimensions + Weights

| Dim | What it asks | Weight |
|---|---|---|
| **D1 — Grounding** (external-anchor) | Does the design match the clarifier/code reality (is the criterion really capturable)? | CRITICAL |
| **D2 — Fairness/Correctness** | Does it produce fair, correct verdicts (no pay-for-undone, no withhold-honest)? | CRITICAL |
| **D3 — Dynamic-task flexibility** | Does it genuinely handle ANY task (the user's emphasis)? | CRITICAL |
| **D4 — Robustness** | Survives adversarial conditions (automation bias, faked proofs, non-neutral appeal, hard-to-checklist tasks)? | CRITICAL |
| **D5 — Frame-premise: clarifier-can-checklist** | Does "the clarifier produces good observable checklists from arbitrary tasks" hold? | CRITICAL |
| **D6 — Right-sized (not over-engineered)** | Is the checklist appropriate for a manual launch? | HIGH |

**Frame-premise test (D5).** Load-bearing premises: **FP-a** the clarifier can reliably reduce an arbitrary task to observable checks; **FP-b** a frozen criterion is always fair; **FP-c** the verdict can be authority-agnostic. FP-a is the spine's true dependency — prosecuted below.

---

## (b) Fitness Landscape

- **Viable:** a design that relocates the hard "judge arbitrary work" problem to **post-time criterion-generation** (cheaper to fail/clarify before work), keeps the verdict a check-against-frozen-criterion, and right-sizes the criterion form to the launch authority.
- **Dead:** any design that judges arbitrary work **at verdict-time from prose alone** (operator guessing → inconsistency → disputes); any that lets a self-interested party be sole judge; any that treats "the clarifier produces perfect checklists" as free.
- **Boundary:** the full structured checklist (great at scale; maybe heavy at a manual launch); AI-drafts (leverage vs automation bias); per-task proof modality (powerful vs its own verification failure modes).

---

## (c) Candidate Verdicts

### CANDIDATE 1 — The SV6 spine (frozen criterion + chain + basis⟂authority + operator-launch + dispute)
**Prosecution:** the whole thing rests on FP-a — that an observable criterion *can* be produced for an arbitrary task. Some genuinely-dynamic tasks ("make my brand feel premium," "give useful feedback") resist reduction to observable checks; for those, either the criterion is vague (→ verdict degrades to guessing, the anti-pattern) or the task is rejected (limiting the marketplace).
**Defense:** that's *exactly* what the verifiable-in-principle GATE (CJ-K4) is for — a task that can't be made observable is **rejected at post, before anyone works**, which is the correct failure (cheap, no money/effort wasted). The chain + the basis⟂authority orthogonality are structurally sound and code-grounded (jump states, settlement, the R3 operator pattern).
**Collision:** **SURVIVE (HIGH).** The key reframe survives and is sharpened: the design **doesn't eliminate the hard problem of judging arbitrary work — it RELOCATES it from verdict-time to post-time (criterion-generation).** That is the right move (fail/clarify before work, not after), and the gate makes the relocation safe. *Caveat:* a frozen criterion can't be fixed mid-flight (a mis-specified task must be cancelled/reposted) — an accepted rigidity cost (fairness > mid-flight flexibility).

### CANDIDATE 2 — C2 the acceptance-checklist (criterion as observable items, not prose)
**Prosecution (D5 + D1):** This claims to "ride the clarifier," but the clarifier today is a **detection engine** that captures `normalized_slots` + flags a *missing* completion criterion (CJ-I4) — it does **not** demonstrably emit a structured, multi-item observable **checklist**. So C2 is **new clarifier capability**, not free consumption — and its quality is the cap on the entire verdict. (D6) A full rigid multi-field checklist may also be heavier than a one-operator launch needs.
**Defense:** the checklist genuinely resolves three things at once — the citeability risk (each box is the citation), consistency (judges check the same boxes), and data-not-code flexibility — and it reuses the **`extraction_capabilities` checklist pattern** that already exists for attribute-extraction. The direction is right.
**Collision:** **SURVIVE + REFINE.** The checklist is the right *target*, but (i) it is **the clarifier's load-bearing new work**, not a free consume — name it as the dependency that caps verdict quality (D5); and (ii) **right-size it:** the launch MVP form is *an explicit, observable, frozen criterion statement shown to the Jumper*; the full **structured multi-item checklist is the graduation** that buys consistency + machine-checkability. Don't ship vague prose (the anti-pattern); don't over-engineer a rigid schema at a manual launch.

### CANDIDATE 3 — C4 AI-drafts-the-verdict / human-confirms
**Prosecution (failure-case):** "human decides" degrades to **automation bias** — a busy operator rubber-stamps the AI's drafted pass/fail without re-checking the recording. Then it's auto-approve with a human fig-leaf, and the auto-approve risk is back, disguised.
**Defense:** AI leverage from day one with a human in the loop is strictly better than either pure-manual (bottleneck) or pure-auto (blind). The risk is real but mitigable.
**Collision:** **SURVIVE (sharp caveat).** Keep it, but the human step must be **genuine, not a rubber-stamp**: the AI flags its **low-confidence items** for mandatory human re-check, and a **spot-audit** samples the high-confidence ones. Without that, C4 is automation-bias in disguise. The full-auto-above-threshold step (later) must be gated on measured agreement between AI and human over real volume — not assumed.

### CANDIDATE 4 — C5 per-task proof modality (recording / URL / API, not always video)
**Prosecution (failure-case):** "directly machine-checkable" (e.g., fetch the review URL) is rosier than reality — the content can be **deleted after payout** (the claw-back problem), the URL can be **faked/spoofed**, and fetching third-party user content raises **ToS/scraping** issues. Checking a URL is itself a verification problem with its own failure modes.
**Defense:** for many tasks a URL/confirmation *is* stronger + cheaper evidence than a video of someone navigating; not forcing video on every task is correct.
**Collision:** **SURVIVE (caveat).** Per-task modality is right, but "directly checkable" ≠ "trivially trustworthy" — each modality (URL, API, confirmation) carries its own verification + persistence + ToS failure modes; treat the modality choice as part of the criterion's *risk*, not a free win. Video remains the safe default when no stronger checkable evidence exists.

### CANDIDATE 5 — C8 dispute-as-appeal-tier (auto → operator → appeal)
**Prosecution:** at launch there is **one operator**, so the "appeal" is re-judged by **the same person** who made the first ruling — not independent recourse. The tiering is real at scale but **hollow at launch**.
**Defense:** the *structure* (a defined recourse path) is correct and matches content-moderation practice; the verdict's reason (citing the frozen criterion) makes a dispute adjudicable.
**Collision:** **SURVIVE + REFINE.** The dispute path is necessary, but **real recourse requires a neutral DIFFERENT from the first judge** — hard with one operator. Launch-honest form: the dispute re-opens the verdict against the **same frozen criterion** (so even the same operator re-checks against a fixed bar, reducing arbitrariness), and a genuinely-independent appeal is a **graduation** when a second neutral exists. Name the launch limitation; don't imply full independent appeal exists day one.

### CANDIDATE 6 — The definition-of-done resolution (it comes from the clarifier's frozen criterion)
**Prosecution:** is this just relocating, not solving? (Tested above.)
**Collision:** **SURVIVE (HIGH).** Relocating the judgment of arbitrary work to **post-time, before work happens** is the correct architecture — it converts an expensive after-the-fact dispute into a cheap before-the-fact clarify-or-reject. This is the finding's spine and it holds.

---

## (d) Coverage Map

| Region | Status |
|---|---|
| The SV6 spine / relocate-to-post-time | Evaluated — SURVIVE (HIGH) |
| Acceptance-checklist | Evaluated — SURVIVE + REFINE (clarifier's new load-bearing work; right-size for launch) |
| AI-drafts/human-confirms | Evaluated — SURVIVE (caveat: automation bias → flag-low-confidence + spot-audit) |
| Per-task proof modality | Evaluated — SURVIVE (caveat: each modality has its own failure modes) |
| Dispute-as-appeal | Evaluated — SURVIVE + REFINE (no independent neutral at launch) |
| Unexplored | The clarifier's *actual* checklist-generation quality across the real task space — measurable only once it runs |

---

## (e) Signal — TERMINATE with the design + corrections

**Clean SURVIVE (no critical caveat):** the **relocate-the-hard-problem-to-post-time** spine — the verdict checks a recording against a criterion the clarifier froze *before* the work; arbitrary-task judgment is handled by **rejecting-or-clarifying at post (the gate)**, not by a smart verdict.

**The design, with corrections:**
1. **The spine holds:** post (gate + freeze an observable criterion) → jump (Jumper sees the bar) → proof → verdict (check vs the frozen criterion) → settlement; basis (settled) ⟂ authority (the open knob; launch = operator-neutral + Launcher-input + dispute).
2. **The criterion form:** an **explicit, observable, frozen criterion** at launch; the **structured multi-item checklist is the graduation** (consistency + machine-checkability). *Criterion-as-prose is itself an anti-pattern.*
3. **The load-bearing dependency (name it):** the verdict's quality is **capped by the clarifier's ability to generate good observable criteria** from arbitrary tasks — relocating the hard problem to post-time is right, but the problem lives there now. This **strengthens "build the clarifier well."**
4. **The authority:** operator-neutral at launch (no sole self-interested judge); **AI-drafts/human-confirms** for leverage — but with low-confidence-flagging + spot-audit to defeat automation bias; full-auto is a *measured-threshold* graduation.
5. **Caveats that travel:** per-task proof modality carries per-modality failure modes; the dispute path is not independent recourse at launch (one operator); a frozen criterion can't be fixed mid-flight.

---

## Convergence Telemetry

- **Dimension coverage:** 6; D3/D4/D5 (the critical ones) each discriminated.
- **Adversarial strength:** STRONG — FP-a (clarifier-can-checklist) prosecuted hard (the relocate-not-solve insight); C4 automation-bias and C8 non-neutral-appeal caught; no candidate rubber-stamped, none nitpicked to death.
- **External-anchor:** SATISFIED — verdicts cite real state (the clarifier is a *detection* engine emitting `normalized_slots` + CJ-I4/CJ-K4; `extraction_capabilities` pattern; jump states; the prior settlement engine). Not quarantined.
- **Landscape stability:** STABLE — one clean SURVIVE (relocate-to-post-time) + a checklist refined to a launch-vs-graduation ladder.
- **Failure modes checked:** Rubber-Stamping (avoided — 4 REFINE/caveats); Nitpicking (avoided — survivors kept on real strengths); Inherited-Frame Preservation (caught — FP-a "clarifier produces good checklists" prosecuted, yielding the relocate-not-solve correction); Wrong-Dimensions (D5 frame-premise added).
- **Verdict: PROCEED** — the design is sound; its honest core is "relocate arbitrary-work judgment to post-time," its load-bearing dependency is the clarifier's criterion-quality, and the corrections right-size the checklist + name the automation-bias / non-neutral-appeal / proof-modality caveats.
