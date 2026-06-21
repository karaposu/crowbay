# Surfacing — Criterion Kinds + Quality

## User Input

```
_branch.md + TERRITORY NOTE: POSSIBILITY (the criterion-kind typology) + ARTIFACT (the 2 prior findings' commitments + clarifier categories). Surface the kind typology (beyond state/count/quality), the epistemic-vs-intrinsic-meta axis, the prior commitments to re-test, and the kind→verdict mapping. Center on: the criterion-KIND as the attribute that propagates into both prior designs.
```

**Mode:** dual (possibility-dominant + artifact) · **Entry:** signal-first · **Territory:** explicit-bounded.

---

## Traversal Trace

| # | Region | Item(s) | Relevance | Conf | Note |
|---|---|---|---|---|---|
| P1 | KIND — State | "now following X", "post liked (filled heart)", "account exists", "app installed" | **core** | HIGH | mechanical; observable end-state; binary |
| P2 | KIND — Count | "3 recent posts", "5 follows", "10 signups" | **core** | HIGH | mechanical; count occurrences |
| P3 | KIND — Threshold/Quantitative | "watched ≥30s", "scrolled to bottom", "rated ≥4 stars" | **core** | HIGH | mechanical; measure a quantity |
| P4 | KIND — Existence/Artifact | "a review posted at <url>", "a screenshot uploaded", "a generated output exists" | **core** | HIGH | existence = mechanical; "the *right* one" tips semantic |
| P5 | KIND — Sequence/Process | "completed the checkout flow in order", "didn't skip steps" | **core** | MED | order = mechanical-trace; "properly" = semantic |
| P6 | KIND — Identity/Self | "from the Jumper's OWN account" (CJ-K2 self-contained) | **core** | HIGH | mechanical-ish but fraud-sensitive |
| P7 | KIND — **Match/Correspondence** | "the comment is about the post", "the translation matches the source", "the data entered matches what was given" | **core** | HIGH | **SEMANTIC** — relational judgment (output vs given context) |
| P8 | KIND — **Quality** | "comment relevant, not generic", "thoughtful review", "natural-sounding text" | **core** | HIGH | **SEMANTIC** — judgment against a rubric; the user's example |
| P9 | KIND — **Negative/Constraint (anti-gaming)** | "no bot/automation", "not copy-pasted/spam", "not a fake account", "didn't just refresh" | **core** | HIGH | proving a NEGATIVE — hardest; may need signals BEYOND the recording |
| A1 | AXIS — mechanical ↔ semantic (check-mode) | mechanical = observable fact (P1–P6); semantic = rubric/relational judgment (P7,P8); negative = inferential (P9) | **core** | HIGH | the axis that maps kind → verdict difficulty / authority / automation |
| A2 | AXIS — epistemic-meta vs intrinsic-meta | epistemic = concrete-exists-LLM-doesn't-know (any kind, knowledge gap); intrinsic = no-fixed-answer (≈ the SEMANTIC kinds) | **core** | HIGH | the two meta-reasons; NOT the same as the kinds — intrinsic-meta ≈ semantic kinds |
| R1 | PRIOR — proof-verdict commitments | verdict-vs-frozen-criterion · basis⟂authority · swappable-authority · criterion-form-ladder (statement→checklist) | **core** | HIGH | to re-test BREAK/REFINE/HOLD |
| R2 | PRIOR — criterion-honesty commitments | per-slot {value,level,provenance} · concretize-load-bearing/abstract-incidental · cite-or-abstain · meta=observable-invariant · recording-supplies-concreteness | **core** | HIGH | to re-test BREAK/REFINE/HOLD |
| C1 | Clarifier task categories (artifact) | `clarifier_registry.py`: klass = channel/kind/instance/composition; categories engagement (CJ-C5), public_review/spam (CJ-K3) | **sub** | MED | the task-space the kinds live in; engagement tasks (likes/comments/follows) span multiple kinds |

---

## State Summary

**Territory:** the criterion-kind typology (possibility) + the 2 prior findings' commitments (artifact) + the clarifier's task categories.

**Coverage map:**
- The kind typology — **enumerated**: 9 candidate kinds (State, Count, Threshold, Existence, Sequence, Identity, Match, Quality, Negative) along the mechanical↔semantic axis.
- The two axes — **identified**: KIND (what's checked) × CHECK-MODE (mechanical/semantic); + the meta-reason axis (epistemic/intrinsic).
- The prior commitments — **listed** for re-test (proof-verdict ×4, criterion-honesty ×5).

**Confirmed-absent regions:** the prior designs have **no explicit `kind` attribute** on the criterion/slot; **no per-kind verdict-difficulty/automation mapping**; **no treatment of the negative/anti-gaming kind** (proving a negative from a recording).

**Concept-names (provenance → gloss):**
- `criterion-kind typology` (P1–P9) — 9 kinds along mechanical↔semantic.
- `mechanical↔semantic axis` (A1) — the check-mode that maps kind → verdict difficulty/authority/automation.
- `epistemic-meta ≠ intrinsic-meta` (A2) — knowledge-gap (any kind) vs no-fixed-answer (≈ semantic kinds).
- `semantic-kinds ≈ intrinsic-meta` (A1+A2) — Match + Quality are rubric-judged, no fixed answer.
- `negative-kind needs supra-recording signals` (P9) — the recording alone can't prove "no bot".

**Frontier flags (for sensemaking — surfaced, not interpreted):**
- F1 — **Two orthogonal axes:** criterion-KIND (what's checked) × CHECK-MODE (mechanical vs semantic). The kinds cluster — **mechanical** (state/count/threshold/existence/sequence/identity) vs **semantic** (match/quality). The semantic kinds **≈ intrinsic-meta**.
- F2 — **The two meta-reasons are NOT the kinds.** Epistemic-meta = a knowledge gap (orthogonal — any kind whose concrete detail is unknown). Intrinsic-meta ≈ the **semantic kinds** (no fixed answer). The prior finding's "meta" was mostly **epistemic** (unknown UI of a *state* criterion); **quality is intrinsic** — needing a different honesty form (a **rubric**, not cite-or-abstain) and a different recording-role (**judged-against**, not **filled-in-by**).
- F3 — **The criterion-KIND propagates as a per-slot attribute into BOTH priors** — it adds `kind` to the per-slot object (criterion-honesty) and makes verdict-difficulty/authority/automation **per-kind** (proof-verdict). The reconciliation is mostly **REFINE/EXTEND, likely no BREAK**.
- F4 — **The Negative/anti-gaming kind is a genuine gap.** Proving a *negative* ("no bot was used", "not a fake account") from a recording is the hardest kind and **may need signals beyond the recording** (device fingerprint, timing, cross-account) — which the prior "recording-as-the-proof" designs didn't address. This is the one place the kinds insight may expose a real hole.

**Workspace-populated:** `{populated: true, populated-at: 2026-06-20_11-54, extent: 9-kind typology + the two axes + the 9 prior commitments + the clarifier categories all read}`

---

## Telemetry

- Mode: dual (possibility-dominant + artifact) · entry: signal-first
- Cycles: 3 regions (kinds / axes / prior-commitments) · items: ~14 · core: 12 · sub: 1
- Boundary-discovery: not fired (explicit-bounded)
- Convergence: reached (kind typology enumerated to 9; the two axes + the prior-commitment set surfaced)
- Failure modes checked: Missed-relevance (the Negative/anti-gaming kind F4 + the Match kind surfaced — beyond the user's 3), Surfaced-irrelevance, Recency-Equates-Idleness (avoided)
- **Self-assessment: PROCEED** — the typology is enumerated (9 kinds, 2 axes), the prior commitments are staged for re-test (F3), and the genuine gap (the negative/anti-gaming kind, F4) is surfaced for sensemaking.
