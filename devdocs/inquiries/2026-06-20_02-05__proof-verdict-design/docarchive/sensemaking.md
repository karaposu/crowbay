# Sensemaking — The Proof Verdict

## User Input

```
_branch.md + surfacing.md (4 frontier flags + the key discovery: the definition-of-done is the task-meta-definition's frozen observable-end-state slot + the verifiable-in-principle gate). Build the stable model: SHOULD-BE (the spine; authority vs basis orthogonal), SHOULDN'T-BE (anti-patterns), FLEXIBILITY (criterion-as-data + general clarifier + general judge, bounded by the capability envelope). Resolve the definition-of-done source (F1/F2) + the authority fork (F3).
```

---

## SV1 — Baseline Understanding

The proof verdict is "someone watches the recording and rules pass/fail, which moves the money." The obvious hard part: how does the judge know what "done" means for an arbitrary task a Launcher invented?

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- C1 — The verdict **moves money**; correctness is paramount (never pay for undone work; never withhold honest work).
- C2 — Tasks are **dynamic/arbitrary**; per-task verdict code is not viable.
- C3 — **Manual at launch, AI-automatable later** — swapping the judge must not require a redesign.

**Key Insights**
- K1 — **The definition-of-done already exists and is already captured at post-time.** It's the task normal form's `[observable end-state]` slot (completion-criterion, CJ-I4) plus the verifiable-in-principle gate (CJ-K4), carried in `task.normalized_slots`. The verdict **consumes a frozen criterion; it does not invent one.** (F1)
- K2 — **The verdict is the last link of a 4-stage chain, not a standalone step:** post (clarifier sets + freezes the criterion) → jump (the Jumper sees the bar) → proof (the recording shows the end-state) → verdict (check recording vs the frozen criterion). (F2)
- K3 — **Authority (who judges) and basis (what they judge against) are orthogonal.** The basis is largely settled; the authority is the genuinely-open fork. Conflating them is the central confusion. (F3)
- K4 — **Flexibility is bounded by the verification-capability envelope** — what's judgeable *today* gates which tasks pass CJ-K4 at post-time; as the envelope grows (manual → AI), more task kinds become postable. (F4)

**Structural Points**
- SP1 — The verdict's output already has a home: jump `verified|rejected` → settlement trigger.
- SP2 — Three authority hooks already exist: the `launcher_review` flag, the R3 operator-review pattern, and the clarifier (a general LLM-over-any-task, at post-time).
- SP3 — The proof today is **recording bytes only** — no structured "what I did" claim.

**Foundational Principles**
- P1 — **A fair verdict requires the bar be known BEFORE the work** — the Jumper must know what proof will pass. So the criterion must be **frozen at post-time**, not derived at verdict-time.
- P2 — **The judge must be swappable** (operator → AI → hybrid) without changing the basis → authority is a *pluggable role over a fixed basis.*

**Meaning-Nodes**
- M1 — "judge a recording against a frozen, per-task, observable criterion."
- M2 — "the verdict is the chain's last link, not a standalone oracle."

### SV2 — Anchor-Informed Understanding

The hard part from SV1 dissolves: the judge doesn't *figure out* what "done" means — it **checks against a criterion the clarifier already extracted and froze at post-time.** The problem shifts from "how does a judge understand arbitrary tasks?" to "how is the per-task criterion captured, frozen, shown, and checked — and who does the checking?"

*(Meta-inspection H4/H5: "definition-of-done = the observable-end-state slot" and "the 4-link chain" are grounded in the task-meta-definition finding + the code, not loop-coined.)*

---

## Phase 2 — Perspective Checking

- **Technical:** the criterion lives in `normalized_slots`; the verdict is a function `(recording, frozen_criterion) → {pass|fail, reason}`. The "authority" is simply *who or what computes that function*. → anchors K1, P2.
- **Jumper:** needs the bar **upfront** (to know what to record) and **recourse** if wrongly rejected. → P1 + a dispute need.
- **Launcher:** needs the work actually done (not paying for garbage) and may want a say (`launcher_review`) — but **cannot be the sole judge** (they're incentivized to refuse and keep their money). → the both-sided-protection anchor.
- **Strategic:** the clarifier already proves "a general LLM over any task" works at *post*-time; the AI verdict is **its mirror at proof-time.** So the path manual→AI is a role-swap, not a redesign — *if* the basis is fixed. → C3, P2.
- **Risk/Failure:** the anti-patterns, each a negation of a should-be — re-derive "done" at verdict-time, hardcode per-task logic, Launcher-sole-judge, AI-auto-approve-no-audit, operator-guess-no-criteria, admit unverifiable tasks, no dispute path. → the shouldn't-be list.
- **Resource/Feasibility:** the criterion-capture is **already built** (the clarifier); the verdict only needs to *consume* it + an authority + the settlement wire. The should-be rides existing pieces. → cheap.
- **Ethical/Systemic:** a fair marketplace protects **both** sides — the Jumper from a refusing Launcher, the Launcher from a fraudulent Jumper. A single self-interested judge cannot; the authority needs a **neutral backstop + recourse.** → the dispute anchor.

### SV3 — Multi-Perspective Understanding

The model crystallizes into **two orthogonal axes**: the **basis** (what the verdict checks against — the frozen observable criterion, settled) and the **authority** (who checks — the open fork). The Launcher perspective adds a hard constraint (no sole self-judge); the Strategic perspective adds the swap-without-redesign requirement; the Ethical perspective adds the dispute/recourse requirement. None of these is about making the *verdict* smart — they're about the *chain* and the *authority*.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity A1 (F1/F2) — where does the per-task "definition of done" come from?
**Strongest counter-interpretation:** "The judge can read the task's `desc` and just tell whether it was done — no pre-frozen criterion needed."
**Why it fails (structural grounds):** the task-meta-definition exists *because* free-text `desc` systematically under-specifies — the live "like my Instagram photos" task passed the wizard while failing four instance attributes (goal, target, actions, completion-criterion). A judge reading only the desc **re-derives "done" at verdict-time**, so (i) the Jumper never knew the exact bar (unfair, dispute-generating) and (ii) two judges disagree (inconsistent). The verifiable-in-principle GATE and the completion-criterion CLARIFY exist precisely to force an **observable, frozen** criterion at post-time.
**Confidence:** HIGH.
**Resolution:** the definition-of-done **is the clarifier's frozen `[observable end-state]` slot** — set at post-time, shown to the Jumper, checked by the verdict.
**Fixed:** the basis is post-time-frozen, per-task data. **No longer allowed:** verdict-time criterion derivation.

### Ambiguity A2 (F3) — who is the authority (who judges)?
**Strongest counter-interpretation:** "Let the Launcher approve — they know if their task was done, and it scales (no operator)."
**Why it fails (structural grounds):** the Launcher is **structurally conflicted** — refusing the verdict keeps their money, so Launcher-sole-judge systematically under-pays honest Jumpers and kills supply. (The symmetric failure — Jumper-self-judge — over-pays.) Neither party can be the sole authority.
**Confidence:** HIGH on the exclusion (no sole self-interested judge); MED on the exact launch choice.
**Resolution:** the authority is a **pluggable role over the fixed basis.** At launch = the **operator** (neutral, consistent, mirrors attribute-extraction, reuses the R3 pattern), with the **Launcher's view as an input** (`launcher_review` can signal satisfied/dispute) and a **dispute backstop**. Swappable later — AI-pre-screen + operator-backstop; or Launcher-approve + operator-dispute for low-stakes — **without touching the basis.**
**Fixed:** authority = pluggable role; launch = operator-neutral + Launcher-input + dispute. **No longer allowed:** any single self-interested party as sole judge. **Open (refinement trigger):** the exact future authority progression (depends on stake + the capability envelope).

### Ambiguity A3 — what actually makes it flexible for dynamic tasks?
**Strongest counter-interpretation:** "Dynamic tasks need a *smart/flexible verdict* — per-task rules or a clever model."
**Why it fails (structural grounds):** flexibility does **not** come from a smart verdict — it comes from two things the chain already supplies: the criterion is **per-task DATA** (a slot, not code), and the judge is **GENERAL** (a human, or an LLM, that reads *any* criterion against *any* recording). The clarifier already demonstrates a general-LLM-over-any-task; the verdict is its proof-time mirror. Per-task verdict code would re-introduce exactly the rigidity the design avoids.
**Confidence:** HIGH.
**Resolution:** flexibility = **criterion-as-data + general-judge + envelope-bound.** The verification-capability envelope (CJ-K4) is the *deliberate* flexibility boundary: it admits only tasks judgeable by today's judge, and widens as the judge gets stronger.
**Fixed:** no per-task verdict code; the envelope is the flexibility boundary. **No longer allowed:** hardcoded per-task verdict logic.

### Ambiguity A4 — what are the anti-patterns (the shouldn't-be), structurally?
**Resolution (each is a negation of a should-be principle):**
- Re-derive "done" at verdict-time → violates P1 (bar-known-before-work).
- Hardcode per-task verdict logic → violates C2 + criterion-as-data.
- Launcher- (or Jumper-) sole-judge → violates both-sided-protection (conflict of interest).
- AI-auto-approve with no audit/recourse → violates correctness + recourse (silent wrong payouts).
- Operator guesses with no frozen criterion → violates the fixed basis (inconsistency).
- Admit unverifiable-in-principle tasks (skip CJ-K4) → violates the envelope-bound (unjudgeable proofs).
- No dispute path → violates both-sided-protection (no recourse for either side).
**Confidence:** HIGH (each maps to a violated anchor).

### SV4 — Clarified Understanding

Four collapses land: (A1) the basis is the frozen observable criterion, not verdict-time judgment; (A2) the authority is a pluggable role, launch = operator-neutral + Launcher-input + dispute, never a sole self-interested judge; (A3) flexibility = criterion-as-data + general-judge + envelope-bound, not a smart verdict; (A4) the anti-patterns are the structured negations. What's clear: **the should-be is a chain + a pluggable authority over a fixed basis; the design is mostly *consuming* the already-built criterion-capture.**

---

## Phase 4 — Degrees-of-Freedom Reduction

**Now fixed:**
- The **basis** = the frozen, per-task, observable completion criterion (set at post-time by the clarifier; shown to the Jumper).
- The verdict is the **last link of the chain** post→jump→proof→verdict→settle.
- The **authority** is a pluggable role; launch = operator-neutral + Launcher-as-input + dispute-backstop.
- **Flexibility** = criterion-as-data + general-judge + verification-capability-envelope bound.

**Eliminated:** verdict-time criterion derivation; per-task verdict code; any sole self-interested judge; AI-auto-approve-no-audit; admitting unverifiable tasks.

**Viable paths (left open):** the exact authority *progression* over time (operator → AI-pre-screen+operator → Launcher-approve+operator-dispute), gated on stake + the capability envelope; whether the proof gains a structured Jumper evidence-claim alongside the bytes.

### SV5 — Constrained Understanding

The solution space narrows to one shape with one open knob. The shape: **a chain that freezes an observable per-task criterion at post-time and checks the recording against it, with a pluggable neutral authority + a dispute path.** The open knob: **the authority progression** (who judges, as scale + AI capability grow) — which the fixed-basis design makes swappable without redesign.

---

## Phase 5 — Conceptual Stabilization

### SV6 — Stabilized Model

**The proof verdict should be a general judge checking a screen-recording against a per-task, observable completion criterion that the clarifier froze at post-time — not a fresh "was this done?" judgment invented at verdict-time.**

- **The should-be (the spine):** a 4-link chain — **post** (the clarifier gates the task as verifiable-in-principle and clarifies an observable completion criterion, then *freezes* it) → **jump** (the Jumper sees that exact bar before working) → **proof** (the Jumper submits a recording showing the frozen end-state) → **verdict** (a judge checks the recording against the frozen criterion → pass/fail + reason → settlement fires).

- **Two orthogonal axes — stop conflating them:**
  - **Basis** (what it's judged against) = the **frozen observable criterion**. *Settled.* This is what makes the verdict fair (the bar was known) and consistent (two judges check the same thing).
  - **Authority** (who judges) = the **open fork**, a *pluggable role*. Launch = the **operator** (neutral, reuses the R3 pattern), with the **Launcher's view as an input** and a **dispute backstop**. Never a sole self-interested party. Swappable later (AI-pre-screen + operator-backstop) **because the basis is fixed.**

- **The flexibility for dynamic tasks** comes from the **chain, not the verdict**: the criterion is **per-task data** (a slot the general clarifier fills), the judge is **general** (a human or LLM reading any criterion against any recording), and the **verification-capability envelope** (CJ-K4) is the deliberate boundary — it admits only tasks judgeable today and widens as the judge strengthens. **No per-task verdict code, ever.**

- **The shouldn't-be (anti-patterns), each a negation of a should-be:** re-deriving "done" at verdict-time; hardcoding per-task logic; letting either party be the sole judge; AI auto-approving with no audit/recourse; operators guessing with no frozen criterion; admitting unverifiable-in-principle tasks; shipping with no dispute path.

**How SV6 differs from SV1:** SV1 saw a hard judgment problem ("how does a judge understand arbitrary tasks?"). SV6 dissolves it: the judge never understands the task from scratch — it **checks a recording against a criterion the clarifier already froze at post-time.** The real design is the *chain* that captures-freezes-shows-checks the criterion, plus a *pluggable neutral authority* over that fixed basis. Dynamic-task flexibility is a property of the chain (criterion-as-data + general-judge + capability-envelope), not a clever verdict.

---

## Telemetry

- SV1→SV6 delta: **large** (hard-judgment-problem → check-against-a-frozen-criterion-via-a-chain). Healthy.
- Perspective saturation: 7 perspectives; Launcher (conflict-of-interest), Strategic (swap-without-redesign), Ethical (both-sided-recourse) each produced new anchors. Reached.
- Ambiguity resolution: 4/4 collapsed; A2 carries an explicit OPEN (the authority *progression*) — flagged, not dropped.
- Anchor diversity: constraints + insights + structural points + principles + meaning-nodes, across 7 perspectives.
- Failure modes checked: Status-quo bias (didn't protect "the verdict must be smart"); Anchor-dominance (the frozen-criterion anchor was stress-tested by the read-the-desc counter); Clean-resolution (A2 kept MED + an OPEN rather than forcing a single launch-authority answer).
