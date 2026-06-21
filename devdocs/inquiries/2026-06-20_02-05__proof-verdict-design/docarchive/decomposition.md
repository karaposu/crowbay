# Decomposition — The Proof-Verdict Design

## User Input

```
_branch.md + sensemaking.md + surfacing.md. Decompose the proof-verdict DESIGN (SV6: the 4-link chain + the two orthogonal axes basis/authority + flexibility + dispute) into coupling map + question tree + interface map + dependency order; make the basis↔authority orthogonality a clean boundary; show what's settled vs the open authority knob.
```

**Whole being decomposed:** *the proof-verdict design* — how a screen-recording becomes a money-moving pass/fail ruling for an arbitrary task. Sensemaking clarified it (SV6), so coupling perception runs on an understood whole.

---

## 1. Coupling Map

Five clusters; the dominant structure is the **basis ⟂ authority** split (the two orthogonal axes), joined by the verdict function:

- **Cluster A — THE BASIS (the criterion lifecycle):** `capture → freeze → display`. One criterion flowing through three states; tightly coupled. *Answers "what is it judged against?"* **Largely SETTLED** — rides the clarifier + the task-meta-definition.
- **Cluster B — THE VERDICT FUNCTION:** `(recording, frozen_criterion) → {pass|fail, reason}`. The core operation; **authority-agnostic** (the same function whoever computes it). Couples to A (consumes the criterion) + the proof (consumes the recording).
- **Cluster C — THE AUTHORITY:** `who/what computes B` (operator / Launcher-input / AI / hybrid) + the swap mechanism. **The OPEN fork.** Couples to B (runs it) but is **orthogonal to A** (the basis).
- **Cluster D — THE CONSEQUENCES:** `settlement trigger + dispute path`. Couples to B's output (pass/fail) + both-sided-protection.
- **Cluster E — THE CAPABILITY ENVELOPE:** what's judgeable today. **Cross-cuts** A (bounds the post-gate) and C (grows with the authority). The flexibility boundary.

**Boundaries (low-coupling cut points):**
- A│B — the **frozen criterion** (A produces, B consumes). Clean.
- **B│C — the judge role: B is the function, C is who runs it.** THE key orthogonality boundary (basis vs authority). Clean *iff* B is defined independent of who computes it.
- B│D — the **verdict output** (pass/fail + reason → settlement + dispute). Clean.
- E cross-cuts A + C (not a single cut — a parameter both depend on).

---

## 2. Question Tree (pieces + verification criteria)

**P1 — The criterion lifecycle (THE BASIS): "How is the per-task observable criterion captured, frozen, and shown?"** *(SETTLED — rides the clarifier)*
- P1a — **Capture:** the clarifier extracts the observable completion criterion (CJ-I4) + gates verifiable-in-principle (CJ-K4). ✔ every accepted task has an observable criterion in `normalized_slots`.
- P1b — **Freeze:** the criterion is immutable after post. ✔ the criterion shown to the Jumper **==** the one the verdict checks (the bar can't move under the Jumper).
- P1c — **Display:** the Jumper sees the exact bar before working. ✔ the jump view renders the frozen criterion.

**P2 — The verdict function (THE CORE): "How is a recording judged against a frozen criterion → pass/fail + reason?"** *(authority-agnostic)*
- ✔ given `(recording, criterion)` it yields pass/fail **+ a reason that cites the criterion**; same inputs → same verdict regardless of who/what runs it. *(This is the generality that delivers flexibility — one function over any (recording, criterion) pair, no per-task branch.)*

**P3 — The authority (WHO judges): "Who computes the verdict, and how is it swappable?"** *(the OPEN fork)*
- P3a — **Launch authority:** operator-neutral + Launcher-view-as-input + dispute-backstop. ✔ no sole self-interested judge; an operator can run P2 and emit the ruling (reuses the R3 operator pattern).
- P3b — **Swap mechanism:** the authority is a pluggable role over the fixed basis. ✔ swapping operator → AI-pre-screen → hybrid does **not** change P1 or P2.

**P4 — The consequences: "How does the verdict move money + provide recourse?"**
- P4a — **Settlement trigger:** pass → pay the Jumper; fail → refund the Launcher (the exactly-once engine from the prior money-loop inquiry). ✔ the verdict event fires settlement.
- P4b — **Dispute path:** either side can contest → re-judged by a neutral (the operator). ✔ recourse for *both* a wrongly-rejected Jumper and a wrongly-charged Launcher.

**P5 — The capability envelope (THE FLEXIBILITY BOUNDARY): "What is judgeable today, and how does it bound + grow?"** *(cross-cutting)*
- ✔ CJ-K4 admits only tasks judgeable by the current authority; the envelope is **versioned** and widens as the judge strengthens (manual → AI).

*The anti-patterns map to piece-violations:* re-derive-at-verdict-time = skip P1b-freeze; per-task code = violate P2's generality; sole-judge = violate P3a; auto-approve-no-audit = violate P3+P4b; operator-guess = violate the P1→P2 basis; admit-unverifiable = violate P5.

---

## 3. Interface Map

| Source → Target | What flows | Direction | Note |
|---|---|---|---|
| P1 → P2 | the **frozen criterion** | one-way | A│B clean seam |
| proof (recording) → P2 | the recording bytes | one-way | the other P2 input |
| P2 → P3 | the **verdict-function contract** (P3 *runs* P2) | — | the B│C orthogonality — keep P2 authority-independent |
| P2 → P4 | the **verdict output** (pass/fail + reason) | one-way | drives settlement + dispute |
| P3a → P4b | the **neutral authority** (operator) | shared | the dispute re-judge reuses the launch authority |
| **P1b → P2** | the **freeze guarantee** (an *assumption*) | one-way | **HIDDEN-COUPLING RISK:** P2's "reason cites the criterion" assumes P1 froze an **observable, specific** criterion. If P1 freezes a vague criterion, P2 can't produce a defensible reason → disputes. CJ-I4/CJ-K4 enforce observability — but the verdict design depends on it. Surface it. |
| P5 ↔ P1 | the **judgeability bound** | bidirectional-ish | E bounds what P1's gate admits |
| P5 ↔ P3 | the **envelope grows with the judge** | one-way | a stronger authority widens E |

---

## 4. Dependency Order (settled vs the open knob)

```
SETTLED (rides existing pieces):
  P1 criterion lifecycle ── capture (clarifier CJ-I4/CJ-K4) → freeze → display
        │  (the frozen criterion)
        ▼
THE CORE:
  P2 verdict function (recording, criterion) → pass/fail + reason   [authority-agnostic]
        │                                   │
        ▼ (the ruling)                      ▼ (who runs it)
THE CONSEQUENCES:                     THE OPEN KNOB:
  P4a settlement (prior engine)         P3 authority
  P4b dispute path (new)                  P3a launch = operator + Launcher-input + dispute
                                          P3b swap (operator → AI → hybrid)

CROSS-CUTTING:  P5 capability envelope — bounds P1's gate, grows with P3
```

- **P1 (the basis) is settled and first** — everything checks against it; it rides the clarifier + the meta-definition. The design work here is mostly *consume + freeze + display*, not invention.
- **P2 (the verdict function) is the core** — it depends on P1's criterion + the recording, and it must be **authority-independent** (that independence IS the orthogonality the user asked for, and what makes flexibility + swappability work).
- **P3 (the authority) is the genuinely OPEN knob** — launch = operator-neutral; the rest of the progression (AI, hybrid) is deliberately left open, *enabled* by P2's authority-independence.
- **P4** splits: settlement = the already-designed exactly-once engine; the **dispute path is the one genuinely-new consequence piece**.
- **P5** is a versioned parameter, not a build — it records what's judgeable and bounds the post-gate.

**What's settled vs open, in one line:** the **basis (P1) and the verdict function's shape (P2) are settled**; the **authority (P3) and the dispute path (P4b) are the open design work**; P5 is the flexibility dial.

---

## 5. Self-Evaluation

| Dimension | Verdict | Evidence |
|---|---|---|
| **Independence** | PASS | P1 (capture/freeze/show), P2 (the function), P3 (who runs it), P4 (money+recourse), P5 (envelope) are each designable alone; cross-piece needs are explicit interfaces (frozen criterion, verdict-function contract, neutral authority). |
| **Completeness** | PASS | Covers SV6: chain = P1+P2+P4a; basis = P1; authority = P3; flexibility = P2-generality + P1-criterion-as-data + P5; dispute = P4b; anti-patterns = piece-violations. |
| **Reassembly** | PASS | P1+P2+P3+P4 = the verdict end-to-end; P5 bounds it. **Determination-mechanism check:** the runtime determination is "does the recording satisfy the criterion?" — P2 specifies HOW (the matching function), P3 specifies WHO — no presupposed-determination gap. |
| **Tractability** | PASS | P2 (the function) + P3 (authority) carry the design weight and are isolated; P1 is mostly "consume the clarifier"; P4a is the prior engine. |
| **Interface clarity** | PASS (1 flagged risk) | The B│C orthogonality + the P1→P2 frozen-criterion are explicit; the **P1b→P2 "freeze a *citeable* criterion" assumption** is the one hidden-coupling risk, surfaced. |
| **Balance** | PASS | Weight concentrates in P2 + P3 (correctly — the function + the open authority); P1/P4a ride existing pieces. Not falsely flattened. |
| **Confidence** | HIGH | Top-down clusters (basis / function / authority / consequences / envelope) agree with bottom-up atoms (capture, freeze, the matching function, operator, settlement, dispute) and with SV6's two-axis model + the code. |

**Failure modes checked:** Wrong-boundaries (cut at the B│C judge-role seam — the genuine orthogonality, not through the function); Hidden-coupling (the P1b→P2 citeable-criterion assumption surfaced); Missing-pieces (the dispute path P4b + the freeze P1b both included, not dropped); Ignoring-dependencies (settled-vs-open ordering is the deliverable).
