# Critique — Admin Dashboard (structural layer)

## User Input

> Consume all prior outputs. STRUCTURAL layer. Evaluate the load-bearing structural claims grounded in the REAL code (settle_jump, close_out, ledger._SIGN, record_payment, Settlement UNIQUE, PaymentType, commission_rate stamp, require_operator, the admin read slice) + the solo-founder/points reality (no real disputes yet). Evaluate: (1) the 4 schema-deltas; (2) S1 intrinsic-sign; (3) the "record_transfer general now" framing (right-sized vs speculative generality); (4) the system account as a reserved User (pollution?); (5) the release-default=manual + the test ripple; (6) right-sizedness (dispute designed-now vs built-now). Render SURVIVE/REFINE/KILL with landscape, coverage, signal. SAVE TO critique.md.

---

## (a) Dimensions + Weights

| # | Dimension | What it asks | Weight |
|---|---|---|---|
| D1 | **Conservation-safety** | Does each money delta preserve exactly-once / conservation / append-only? | **CRITICAL** |
| D2 | **Code-groundedness** *(external anchor)* | Does it fit + correctly reuse the real codebase patterns (the money spine, the conventions)? | **CRITICAL** |
| D3 | **Right-sizedness** | Design-now-seam-forward; not over-built (YAGNI) for a solo founder on points? | **CRITICAL** |
| D4 | **Doesn't-break-the-built-engine** *(project-specific risk axis)* | Backward-compat — the test ripple, the commission-ripple, the shipped behavior? | **CRITICAL** |
| D5 | **Completeness** | Any delta under-specified to build? | HIGH |
| D6 | **Buildability** | Can the decomposition's pieces actually be built from this? | HIGH |

**Frame-premise test (the candidate-space rests on the meaning-finding + the resolved G1/G2/G3):**
- **P-a — "G2 was read correctly as an operator-directed transfer."** Re-test: the design's "debit a loss-bearer ∈ {system,jumper,launcher} / credit a beneficiary ∈ {jumper,launcher}" matches the user's own words ("system jumper or task poster eats the loss; pay back to jumper or task poster"). **Holds.**
- **P-b — "the money invariants are inviolable."** Real code; holds.
- **P-c — "design-now-seam-forward is the scope."** The route said "design the NOW surface; leave seams." Holds.

---

## (b) Fitness Landscape

- **Viable region:** a delta that (i) routes money through `record_payment` preserving conservation, (ii) reuses an existing pattern, (iii) is no heavier than the NOW slice needs, (iv) doesn't break the shipped engine. The 4 deltas + S1 land here.
- **Dead region:** any reversal that edits the ledger / breaks conservation — none of the candidates land here (the balanced-pair + status-lock forbid it).
- **Boundary region (the live tensions):** the "record_transfer general now" framing (right-sized thin-signature vs seductive over-reach); the system-User pollution (cosmetic vs real); the dispute-amount basis (gross vs net — under-specified).
- **Unexplored:** the GROSS-vs-NET dispute amount (surfaced here as a genuine gap); the precise behavior of `auto_release` on REJECTED→refunds (the refund-gate flag).

---

## (c) Candidate Verdicts (prosecution · defense · collision)

### C-I1 — release: `Task.auto_release` + Settlement-as-marker + caller-branch
- **Prosecution:** decoupling verdict from settle adds a "verified-but-unpaid" state that could strand money (a verified jump never released → the jumper waits forever).
- **Defense:** `settle_jump` is UNCHANGED (exactly-once preserved); "unreleased" = a derived query (VERIFIED + no Settlement), single-source, no new status; the stranding risk is an *operational* concern (the operator must release), already surfaced as the release queue. Conservation-safe (release = the existing settle).
- **Collision:** Defense holds on all money dimensions. The stranding is a process concern (the next layer), not a structural flaw.
- **Verdict: SURVIVE.** Code-grounded, conservation-safe, right-sized (bool). **Caveat:** the refund-gate (does `auto_release` gate REJECTED→refund too?) is an open sub-decision — recommend payouts-only. **D1/D2/D3 pass.**

### C-I2 — the Dispute entity (against jump, full amount, operator-opened)
- **Prosecution:** "full amount" is under-specified — the Jumper received `you_earn − commission` (net), but the task held `you_earn` (gross), and commission went to the platform. **What amount does a dispute move — the gross `you_earn`, or the net the Jumper actually got?** The design says "full you_earn" without resolving this, and it changes the transfer.
- **Defense:** the entity shape (against-jump, operator-opened, status lifecycle) is right and minimal; the amount is a field, so the *structure* holds regardless.
- **Collision:** Prosecution lands a real hit on COMPLETENESS — the amount *basis* (gross vs net) is genuinely unresolved and is load-bearing for the transfer (I3). The entity shape survives; the amount semantics need specifying.
- **Verdict: REFINE.** Keep the entity; **specify the dispute amount basis** — recommend: the operator enters the amount (defaulting to the gross `you_earn`), since the operator-directed transfer is amount-explicit anyway (the operator picks parties AND amount). This dissolves the gross/net ambiguity (the operator decides the amount per case). **D5 fail-as-stated; fixed by making amount operator-entered.**

### C-I3 — the balanced DISPUTE_DEBIT/CREDIT pair + status-lock anchor + `dispute_id`
- **Prosecution:** the status-lock (not a DB unique key like Settlement) is weaker than the existing exactly-once guard.
- **Defense:** the transfer amount is operator-specified (not conservation-derived), so it CAN'T be idempotent-by-conservation like `close_out` — the status-lock (mirroring `cancel_task`) is the correct pattern; and the design already FLAGS adding a DB unique backstop on `dispute_id` (belt-and-suspenders, like Settlement). Conservation holds by construction (balanced pair).
- **Collision:** Defense wins — the pattern is the right one and the backstop is flagged. Conservation-safe.
- **Verdict: SURVIVE.** Recommend taking the flagged DB-backstop (a partial-unique on the dispute transfer) for money code. **D1/D2 pass strongly.**

### C-I4 — the system account = a reserved `User` row
- **Prosecution:** a non-person `User` pollutes things — it shows in the admin `/users` list; it could be a target for auth/jumps; and the double-entry oracle (`test_settlement`) sums ALL users, so it now includes a "user" that isn't one.
- **Defense:** the pollution is bounded and mostly *correct*: (a) exclude `SYSTEM_USER_ID` from the user-facing/admin user lists (a filter); (b) it has no email/password → can't auth, and isn't a jumper/launcher → never enters a task; (c) the oracle SHOULD include it — its balance is real platform money, so summing it keeps the identity honest. Reuses the whole ledger for free (vs a duplicate Account entity).
- **Collision:** Defense holds, but the prosecution surfaces real *caveats* the design under-stated.
- **Verdict: REFINE.** Keep the reserved-User; **add the caveats explicitly** — filter `SYSTEM_USER_ID` from user lists; guarantee it can't auth/participate; confirm the oracle's inclusion is intentional (its balance is real money). **D2 pass with the pollution-guard added.**

### C-S1 — intrinsic-sign (assert `_SIGN` total over `PaymentType`)
- **Prosecution:** gold-plating — a hardening for a bug that the double-entry oracle test would already catch.
- **Defense:** the decomposition found the `_SIGN` omission (I-3) as the **single highest-risk hidden coupling** — a silent balance corruption that an oracle test catches only IF that path is exercised; a ~3-line totality assertion (a startup check or a one-line test that `set(_SIGN) == set(PaymentType)`) catches it at definition, for every future money-type. Targeted at the identified worst-risk, near-zero cost.
- **Collision:** Defense decisively wins — it's a cheap, targeted fix for the worst hidden coupling, not generic gilding.
- **Verdict: SURVIVE.** A NOW addition to the design. **D1/D3 pass strongly** (cheap + high-value).

### C-TRANSFER-GENERAL — "build `record_transfer` general now (the first brick of double-entry)"
- **Prosecution (the user's stress-test #3):** speculative generality — building a "general" primitive for a double-entry future that may never arrive (or arrive differently) is exactly the over-engineering the meaning layer warned against.
- **Defense:** "general" here is *only a thin signature* — `record_transfer(from_user, to_user, amount, *, reason, dispute_id)` — NOT the double-entry machinery (escrow/revenue accounts, leg-signs). The dispute transfer writes the same two rows either way; "general" just means the function isn't named/branched on "dispute." The cost of general-vs-specific is ≈0.
- **Collision:** Defense holds, BUT the prosecution correctly identifies a *seduction risk* — the "first brick of double-entry" framing could invite building S2b. The line must be stated.
- **Verdict: REFINE.** Keep the thin general signature; **bound it explicitly** — "general" = a `from→to` function signature ONLY; the double-entry refactor (escrow/revenue as accounts, retiring `_SIGN` for leg-signs) stays DEFERRED to the crypto-rail rewrite. The line: *a thin function signature now; the accounting architecture later.* **D3 fail-as-framed; fixed by drawing the line.**

### C-RELEASE-DEFAULT — global default = manual + the test ripple (I-4)
- **Prosecution:** flipping the global default to manual changes shipped behavior and breaks the existing money-loop/admin tests (which assume verdict→pays).
- **Defense:** the prior project decision ("drop auto-release at launch; explicit-approve") already committed manual-default — this implements a decided position. The test ripple is BOUNDED: the existing tests already monkeypatch `SETTLEMENT_BACKEND=points`; they'd add `auto_release=True` (or the global default can stay auto in tests via the existing config-override pattern). A known chore, not a redesign.
- **Collision:** Defense holds; the ripple is real but bounded and required.
- **Verdict: SURVIVE (with a MUST).** The test-suite update is a **required, bounded Next-Action** (update the existing verdict-pays tests to opt into auto-release). **D4 pass with the MUST.**

### C-DISPUTE-TIMING — the dispute subsystem: designed-now vs built-now
- **Prosecution:** disputes are premature on points (no real disputes yet) — designing the whole subsystem now is over-scope.
- **Defense:** the user asked for the structural layer of the WHOLE seat (which includes disputes, per the resolved G2); DESIGNING it now is in scope. BUILDING it is correctly DEFERRED — the decomposition's order ships P1 (release) first and the dispute cluster (P2+P3→P4) later. So design ≠ build; nothing is over-BUILT.
- **Collision:** Defense wins — the design-now/build-later split is exactly the meaning layer's "design NOW, seam FORWARD" honored.
- **Verdict: SURVIVE.** Right-sized; the build-deferral is already in the dependency order. **D3 passes.**

### C-GRADUATION — naming the deferred double-entry architecture
- **Prosecution:** scope-creep / a distraction from the NOW build.
- **Defense:** it's DEFERRED (named, not built); naming it is what KEEPS the NOW dispute primitive from being a throwaway hack (the C-TRANSFER-GENERAL connection) and marks the natural adoption point (the crypto rewrite).
- **Collision:** Defense holds — valuable foresight, zero build cost.
- **Verdict: SURVIVE (as a Research Frontier / Open Question).** **D3 passes.**

---

## (d) Assembly Check — the refined structural design

The survivors + refinements assemble into a coherent, conservation-safe, right-sized structural surface:

> The 4 schema-deltas **as sensemaking resolved them**, with three refinements: (I2) the **dispute amount is operator-entered** (defaulting to gross `you_earn`) — dissolving the gross/net ambiguity; (I4) the **reserved system-User carries explicit guards** (filtered from user lists, can't auth/participate, intentionally summed by the oracle); and the dispute transfer is built via a **thin general `record_transfer(from, to, amount, reason)`** — explicitly NOT the deferred double-entry refactor. PLUS the NOW hardening **S1 intrinsic-sign** (assert `_SIGN` total over `PaymentType`). The **release-default flips to manual** (a bounded test-update MUST). The **double-entry GRADUATION** is named + deferred to the crypto rewrite. Build order (from decomposition): release first → the dispute cluster later.

This is a buildable NOW spec + a FORWARD seam-map with the open decisions (commission-ripple, DB-backstop, refund-gate, dispute amount-basis, partial/user-opened) located and the one worst landmine (`_SIGN`) hardened.

---

## (e) Coverage Map + Signal

| Region | Status |
|---|---|
| The 4 schema-deltas | Evaluated — I1/I3 SURVIVE; I2/I4 REFINE (amount-basis; pollution-guards) |
| S1 intrinsic-sign | Evaluated — SURVIVE (NOW hardening) |
| record_transfer-general | Evaluated — REFINE (bound to a thin signature) |
| release-default + test ripple | Evaluated — SURVIVE + a MUST (test update) |
| dispute timing / right-sizing | Evaluated — SURVIVE (design-now ≠ build-now) |
| double-entry graduation | Evaluated — SURVIVE (deferred frontier) |

**Signal: TERMINATE with ranked survivors** (the structural surface is designed; the REFINEs are specifications the finding folds in, not structural holes needing another pass).

**Ranked survivors:**
1. The **4 schema-deltas** (release · Dispute · balanced-transfer · reserved-system-User) — conservation-safe, code-grounded; with the amount-basis + pollution-guard refinements.
2. **S1 intrinsic-sign** — the cheap NOW hardening of the worst landmine.
3. The **thin general `record_transfer`** + the **deferred double-entry graduation** — the right-sized first-brick framing.
4. The **release-default=manual** + the bounded test-update MUST.

---

## (f) Convergence Telemetry

- **Dimension coverage:** 6 dimensions (conservation / code-fit / right-sizing / backward-compat / completeness / buildability), all relevant; frame-premise re-test on P-a/P-b/P-c. No dimension produced only noise.
- **Adversarial strength: STRONG** — prosecutions grounded in the real code (the `_SIGN` model, the oracle summing all users, the existing tests' assumptions) and the points/solo reality (no disputes yet), not abstract "could fail." The dispute-amount gross/net catch and the system-User pollution caveats are concrete, code-level findings.
- **Landscape stability: STABLE** — the REFINEs sharpened boundary-region claims; no candidate moved to dead; no new region.
- **Clean SURVIVE exists:** YES — the release delta, the balanced-transfer, and S1 intrinsic-sign survive with no critical-dimension caveat.
- **External-grounding:** VALIDATED (not quarantined) — checked against `ledger._SIGN`, `Settlement` UNIQUE, `record_payment`, the double-entry oracle, the per-task stamp pattern.
- **Failure modes observed:** none. Guarded against Rubber-Stamping (issued 3 REFINEs + a MUST, not all-SURVIVE) and Nitpicking (zero KILLs — the design is sound; the defects are specifications, not fatal flaws). Purpose-fitness: each REFINE is a gap the delta's frame ABSORBS (specify an amount field / add a filter / draw a line), not a frame-replacement → REFINE, not KILL.

**Overall: PROCEED** — the structural surface is sound, code-grounded, and conservation-safe; the three REFINEs (dispute amount-basis, system-User pollution-guards, the record_transfer line) + the S1 hardening + the test-update MUST fold into the finding. No iteration needed.
