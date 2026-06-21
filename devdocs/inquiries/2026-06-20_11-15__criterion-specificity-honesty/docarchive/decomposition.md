# Decomposition — Calibrated Criterion-Generation

## User Input

```
_branch.md + sensemaking.md + surfacing.md. Decompose the calibrated-criterion-generation mechanism (SV6): slot-extraction + load-bearing/incidental classification → grounding + abstain-to-meta (honesty core) → propose-and-confirm loop (built, CJ-I2/I3/I4) → CJ-K4 floor + specificity-level tag + freeze → verdict interface. Make the honesty cluster clean; surface the hidden coupling (the grounding check has the same calibration risk → propose-and-confirm is its backstop); show settled vs new.
```

**Whole being decomposed:** *the mechanism that produces a frozen, observable, honestly-calibrated completion criterion from a posted task.* Sensemaking clarified it (SV6).

---

## 1. Coupling Map

Five clusters; the dominant structure is the **honesty core** (grounding + confirm + abstain) wrapped around the slot-classification:

- **Cluster A — SLOTS + LOAD-BEARING CLASSIFICATION:** fill the normal-form slots `[do action] on [target] until [observable end-state]`, and classify each specific as **load-bearing** (the target, the observable outcome — matter for judging) vs **incidental** (the exact UI path — differs per Jumper/region). Tightly coupled (the classification operates on the slots).
- **Cluster B — GROUNDING + ABSTENTION (the honesty core):** for each *load-bearing* specific, is the concrete value **grounded** (derivable from the Launcher's text or a genuinely-known referent)? Grounded → concrete; ungrounded → **ask** (route to C) or **abstain to the meta invariant**; never fabricate. Incidental specifics are abstracted by default.
- **Cluster C — PROPOSE-AND-CONFIRM (already built — CJ-I2/I3/I4):** propose the criterion to the Launcher (concrete-where-grounded + meta-where-not) → confirm / correct / paste. The Launcher supplies missing load-bearing concreteness or accepts the meta. **This is also B's structural backstop** (the Launcher catches a wrong grounding).
- **Cluster D — FLOOR + LEVEL-TAG + FREEZE:** apply the CJ-K4 floor (reject/transform if no observable on-screen moment), tag the criterion's **specificity level** (concrete / meta / per-slot provenance), and freeze it.
- **Cluster E — THE VERDICT INTERFACE (downstream):** the specificity level tells the verdict *how strict* to judge (concrete → check steps; meta → check the invariant). The interface to the verdict (the proof-verdict inquiry's R3), not built here.

**Boundaries:**
- A│B — the **classified slots** (load-bearing vs incidental). Clean.
- **B│C — the "ask" branch + the confirm-backstop.** B *decides* to ask (ungrounded load-bearing); C *runs* the ask AND catches a wrong grounding. This is the honesty seam — grounding and confirm together.
- B/C│D — the **resolved criterion** (per-slot concrete/meta) → floor + level + freeze. Clean.
- D│E — the **level-tagged frozen criterion** → the verdict. The level is the interface. Clean.

---

## 2. Question Tree (pieces + verification criteria)

**P1 — Slots + load-bearing classification: "What do the task's `[target]`/`[actions]`/`[observable end-state]` require, and which specifics are load-bearing for judging vs incidental?"** *(new)*
- ✔ each slot filled; each specific tagged **load-bearing** (target, observable outcome) or **incidental** (exact UI path). The classification is the move that makes "concretize the load-bearing, abstract the incidental" operational.

**P2 — Grounding + abstention (THE HONESTY CORE): "For each load-bearing specific, is the concrete value grounded — and if not, ask or abstain to the meta invariant, never fabricate?"** *(new)*
- ✔ a concrete value is asserted **only** when derivable from the Launcher's text or a genuinely-known referent; an ungrounded load-bearing specific routes to **ask** (P3) or **abstains to the observable invariant**; **no fabricated specifics** appear. Incidental specifics are abstracted.

**P3 — Propose-and-confirm: "How does the Launcher confirm / correct / supply the load-bearing concreteness?"** *(SETTLED — already built, CJ-I2/I3/I4)*
- ✔ the Launcher sees the proposal (concrete-where-grounded + meta-where-not), and confirms / corrects / pastes; **their input overrides the LLM's inference.** Also the backstop that catches a wrong grounding.

**P4 — Floor + level-tag + freeze: "Is the resolved criterion observable (above CJ-K4), what's its specificity level, and freeze it."** *(partly new — the level-tag)*
- ✔ a criterion with **no on-screen moment is rejected/transformed** (CJ-K4); the criterion carries its **specificity level** (concrete / meta / per-slot); it is **frozen** (from the proof-verdict design).

**P5 — The verdict interface: "How does the specificity level tell the verdict how strict to judge?"** *(interface to the proof-verdict R3)*
- ✔ **concrete** level → the verdict checks the specific steps; **meta** level → the verdict checks the observable invariant (looser, more judge interpretation). The level travels with the frozen criterion.

---

## 3. Interface Map

| Source → Target | What flows | Direction | Note |
|---|---|---|---|
| P1 → P2 | the **classified slots** (load-bearing vs incidental) | one-way | A│B seam |
| P2 → P3 | the **ask-request** (an ungrounded load-bearing specific) | one-way | B triggers C's ask |
| P3 → P2/P4 | the **Launcher's input** (concreteness or confirm) — overrides the LLM | one-way | the confirm |
| P2/P3 → P4 | the **resolved criterion** (per-slot concrete/meta) | one-way | to floor+level+freeze |
| P4 → P5 | the **level-tagged frozen criterion** | one-way | the level is the verdict interface |
| **P2 ↔ P3** | the **grounding-confirm dependency** (an *assumption*) | bidirectional | **HIDDEN-COUPLING RISK (the key one):** P2's grounding check is *itself* an LLM judgment with the **same calibration risk** it's meant to solve — the LLM may "think it knows" a site it doesn't, asserting an ungrounded specific as grounded. The structural fix: **P3 (the Launcher's confirm) is P2's backstop** — grounding alone is not honesty; grounding **+ confirm** is. Surfaced, not buried. |

---

## 4. Dependency Order (settled vs new)

```
SETTLED (already built):
  P3 propose-and-confirm loop (CJ-I2 target, CJ-I3 actions, CJ-I4 end-state)
        ▲ (B's ask-branch + the grounding backstop)
        │
NEW (the refinement):
  P1 slots + load-bearing/incidental classification
        │  (classified slots)
        ▼
  P2 grounding + abstain-to-meta  ◄──── backstopped by ──── P3
        │  (resolved per-slot concrete/meta)
        ▼
  P4 CJ-K4 floor + specificity-LEVEL tag + freeze   [floor is built; the level-tag is new]
        │  (level-tagged frozen criterion)
        ▼
INTERFACE (downstream, the proof-verdict R3):
  P5 the level tells the verdict how strict to judge
```

- **P3 (propose-and-confirm) is settled** — the CJ-I2/I3/I4 propose-and-ask loop exists. The design *refines* it, doesn't rebuild it.
- **The new work is P1 (load-bearing classification) + P2 (grounding + abstain-to-meta) + the level-tag in P4.** These are the three additions that turn the existing propose-and-confirm loop into a *calibrated, honest* generator.
- **P2 + P3 are inseparable for honesty** — the order isn't "P2 then P3"; they form a loop (P2 grounds + abstains, proposes; P3 confirms/corrects; P2's grounding is only trustworthy *because* P3 backstops it).
- **P5 is downstream** (the verdict consumes the level — the proof-verdict inquiry's concern).

**Settled vs new, in one line:** the **propose-and-confirm loop + the CJ-K4 floor are built**; the **new work is the load-bearing/incidental classification, the grounding + abstain-to-meta honesty core, and the specificity-level tag.**

---

## 5. Self-Evaluation

| Dimension | Verdict | Evidence |
|---|---|---|
| **Independence** | PASS | P1 (classify), P2 (ground/abstain), P3 (confirm), P4 (floor/level/freeze), P5 (verdict interface) are each designable alone; the P2↔P3 honesty loop is explicit (not hidden). |
| **Completeness** | PASS | Covers SV6: the ladder = P2's concrete/meta + P4's reject; invariant-targeting = P1's classification + P2's meta; honesty = P2 grounding + P3 confirm + P2 abstain; floor = P4; level = P4; verdict-per-level = P5. |
| **Reassembly** | PASS | P1→P2↔P3→P4 = a calibrated frozen criterion; P5 hands its level to the verdict. **Determination-mechanism check:** the runtime determination is "is this specific grounded?" — P2 specifies HOW (derivable-from-text-or-known-referent), and P3 is the named backstop for when P2 is wrong. No presupposed determination. |
| **Tractability** | PASS | Each piece is a focused build; P2 (the honesty core) is the densest and correctly isolated. |
| **Interface clarity** | PASS (1 flagged risk) | All flows explicit; the **P2↔P3 grounding-confirm coupling** is the one hidden risk, surfaced as the load-bearing honesty mechanism. |
| **Balance** | PASS | Weight concentrates in P1+P2 (the new calibration work); P3 is built, P4's floor is built, P5 is an interface. Correctly proportioned. |
| **Confidence** | HIGH | Top-down clusters (slots / honesty-core / confirm / floor-level-freeze / verdict) agree with bottom-up atoms (CJ-I2/I3/I4 + CJ-K4 + the normal form's target/end-state slots) and with SV6. |

**Failure modes checked:** Wrong-boundaries (cut at the B│C honesty seam — the genuine grounding+confirm loop, not through it); Hidden-coupling (the P2↔P3 grounding-has-the-same-calibration-risk surfaced — the key insight); Missing-pieces (the load-bearing classification P1 + the level-tag P4 both included, not folded away); Premature-decomposition (sensemaking clarified the whole first — the "incidental UI" dissolution is what makes P1's classification clean).
