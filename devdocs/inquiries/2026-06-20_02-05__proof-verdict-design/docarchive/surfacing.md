# Surfacing — The Proof Verdict territory

## User Input

```
_branch.md + TERRITORY NOTE: dual case (ARTIFACT — clarifier/task-structure, task/jump/proof models, settlement spine, approve_jump, R3 operator pattern, task-meta + task-consumer inquiries; POSSIBILITY — authority models, definition-of-done sources, anti-patterns). Center on: where the per-task definition-of-done comes from.
```

**Mode:** dual (artifact + possibility) · **Entry:** signal-first · **Territory:** explicit-bounded (the proof-verdict-relevant code + inquiries + the design option-space).

---

## Traversal Trace

| # | Region | Item(s) | Relevance | Conf | Note |
|---|---|---|---|---|---|
| 1 | Task-meta-definition (the DEFINITION OF DONE, already designed) | `2026-06-12_10-43__crowdjump-task-meta-definition/finding.md` — 11 attributes / 2 axes; the **task normal form** *"[Do action(s)] on [target] until [observable end-state], within [bound]"* | **core** | HIGH | THE find: the per-task "definition of done" is the **`[observable end-state]` / completion-criterion** slot — already a designed concept, not greenfield |
| 2 | Verifiable-in-principle gate | CJ-K4 ("unverifiable in principle", **GATE**, `clarifier_registry.py:180`) | **core** | HIGH | Post-time gate: a task that *can't* be verified is **rejected at post**, so the verdict only ever sees judgeable tasks |
| 3 | Completion-criterion-observable | CJ-I4 ("completion criterion missing", **CLARIFY**, registry) + CJ-I1 "what outcome do you want?" | **core** | HIGH | The clarifier *clarifies* the observable completion criterion at post-time → it becomes a slot the Jumper sees and the verdict checks |
| 4 | The structured task carrier | `task.normalized_slots` (JSON, the clarifier's parse), `operation_requirements`, `desc` (free text), the FREEZE after clarify (`clarifier_card` `_FREEZE`) | **core** | HIGH | The frozen normalized_slots is where the definition-of-done LIVES on each task; flexibility = it's **data per task**, not code |
| 5 | Jump lifecycle (the states the verdict drives) | `jump.py`: ACTIVE → submitted → **verified \| rejected** \| forfeited; `submitted_at`/`resolved_at` | **core** | HIGH | The verdict's output already has a home — flip submitted→verified/rejected; the verdict just needs the *basis* + the *authority* |
| 6 | The proof artifact | `proof.py`: bytes (locator/hash/mime/size), `captured_at` — **bytes only, no structured "what I did" claim** | **core** | HIGH | Today the Jumper submits a recording, not a structured evidence-claim; a gap/option for the verdict |
| 7 | Launcher-review authority (schema-anticipated) | `task.launcher_review` (Boolean), `task.accept_jumpers_manually`, `submission_deadline` | **core** | HIGH | The schema already anticipates "the Launcher reviews" + a review window — an authority-model hook |
| 8 | The reusable operator-verdict pattern | `services/verification.py` R3 (`_require_operator`/audit/approve-reject endpoint) | **sub** | HIGH | The operator-authority plumbing is built (from Proof Uploading) — reusable for the verdict console |
| 9 | Settlement trigger | `ledger.py` + `settlement_backend.py` (off) | **sub** | HIGH | What the verdict fires; the verdict is the *event*, settlement the *consequence* |
| 10 | approve_jump (NOT the verdict) | `services/tasks.py` `approve_jump`/`reject_jump` | **sub** | HIGH | Confirms the disambiguation: this is Jumper *selection*, upstream of any proof |
| 11 | The verification-capability envelope OPEN | task-meta finding's deliberately-open "verification capability envelope version" | **core** | HIGH | What the platform CAN verify is a **versioned, open parameter** — this IS the flexibility envelope + a frontier |
| 12 | The clarifier as a general task-judge | `services/clarifier.py` (detection engine: LLM + code executors → archetype) — built, off | **sub** | MED | A general LLM-over-any-task pattern already exists at POST time; the verdict is its mirror at PROOF time |
| P1 | POSSIBILITY — definition-of-done sources | clarifier-structured-criterion / Launcher-freetext / operator-judgment-at-verdict / Jumper-claimed-evidence | **core** | HIGH | the load-bearing axis; #1–#4 point hard at clarifier-structured-criterion |
| P2 | POSSIBILITY — authority models | operator / Launcher-self / AI / hybrid-staged | **core** | HIGH | who rules; each with a distinct failure mode (bottleneck / conflict-of-interest / capability-limit) |
| P3 | POSSIBILITY — anti-patterns ("how it SHOULDN'T be") | verdict re-derives "done" at verdict-time / hardcoded per-task logic / Launcher-judges-unilaterally-no-recourse / AI-auto-approves-no-audit / operator-guesses-no-criteria / accept-unverifiable-tasks | **core** | HIGH | a first-class deliverable; each is the negation of a should-be |

---

## State Summary

**Territory:** the proof-verdict-relevant slice of Crowdjump (task/jump/proof models, clarifier, settlement spine, R3 operator pattern) + 2 prior inquiries (task-meta-definition, task-consumer-llm) + the verdict design option-space.

**Coverage map:**
- The definition-of-done — **confirmed, and already designed**: the task normal form's `[observable end-state]` slot (completion-criterion CJ-I4) + the verifiable-in-principle gate (CJ-K4), carried in `normalized_slots`, frozen at post-time.
- The verdict's output states — **confirmed present** (jump verified/rejected).
- The proof artifact — **confirmed**: recording bytes only (no structured claim).
- Authority hooks — **confirmed**: `launcher_review` flag + the R3 operator pattern + the clarifier-as-general-judge.
- Settlement trigger — **confirmed** (off, awaiting the verdict + the engine).

**Confirmed-absent regions:** no verdict service / no verdict→settlement wiring (expected — it's the gap); no structured "what I did" evidence-claim on the proof; no dispute path.

**Concept-names (provenance → gloss):**
- `definition-of-done = the [observable end-state] slot` (#1) — the per-task completion criterion the verdict checks against.
- `verifiable-in-principle gate` (#2) — the post-time GATE (CJ-K4) ensuring every accepted task is judgeable.
- `freeze-at-post-time` (#4) — the task (incl. its criterion) is frozen after clarification, so the bar is set before the work.
- `criterion-is-data-not-code` (#4, P1) — the flexibility mechanism: per-task criterion in `normalized_slots`.
- `verification-capability-envelope` (#11) — the versioned, open boundary of what the platform can verify.
- `verdict ≠ selection ≠ attribute-extraction` (#10) — the three-way disambiguation confirmed in code.

**Frontier flags (for sensemaking — surfaced, not interpreted):**
- F1 — The "definition of done" the verdict needs is **NOT greenfield** — it's the task-meta-definition's completion-criterion slot + the verifiable-in-principle gate, captured by the clarifier at post-time. The verdict *consumes a frozen criterion*; it does not invent one. Sensemaking should center the design here.
- F2 — The chain **post (clarifier sets+freezes criterion) → jump (Jumper sees the bar) → proof (recording shows end-state) → verdict (check recording vs the frozen criterion)** is the real spine. The "flexibility for dynamic tasks" is delivered by this chain (general clarifier + per-task criterion-as-data + general judge), not by the verdict alone.
- F3 — The authority (who judges) and the basis (what they judge against) are **two orthogonal axes** — often conflated. The basis is largely settled (the frozen criterion); the authority (operator/Launcher/AI/hybrid) is the genuinely-open fork.
- F4 — The verification-capability envelope (what's judgeable *today*) couples back to the post-time gate: as the envelope grows (manual→AI), MORE task kinds pass CJ-K4. The verdict's "flexibility" is bounded by this envelope.

**Workspace-populated:** `{populated: true, populated-at: 2026-06-20_02-08, extent: task-meta definition + clarifier structure + task/jump/proof models + settlement + authority/criterion/anti-pattern option-space all read}`

---

## Telemetry

- Mode: dual (artifact + possibility) · entry: signal-first
- Cycles: 4 regions (task-structure / verdict-states / authority-hooks / option-space) · items: ~15 · core: 11 · sub: 4
- Boundary-discovery: not fired (explicit-bounded)
- Convergence: reached (the definition-of-done axis traced to its designed source; option-space enumerated)
- Workspace-overload: not fired
- Failure modes checked: Missed-relevance (the task-meta finding surfaced — the key one), Surfaced-irrelevance, Recency-Equates-Idleness (avoided)
- **Self-assessment: PROCEED** — the load-bearing axis (definition-of-done) is traced to an already-designed source (F1/F2); the open fork (authority) and the anti-patterns are surfaced for sensemaking.
