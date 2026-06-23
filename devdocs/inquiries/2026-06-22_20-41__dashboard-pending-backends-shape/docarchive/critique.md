# Critique — dashboard pending-backends shape

## User Input

```text
devdocs/inquiries/2026-06-22_20-41__dashboard-pending-backends-shape/_branch.md
Consume ALL priors (surfacing/sensemaking/decomposition/innovation). STRUCTURAL layer (the
per-backend shape+activation MAP). Evaluate the load-bearing claims, grounded in the CONFIRMED
ledger/auth code + the points-scale solo-founder reality. Especially: (1) M3 claim-ledger-first
money-safety vs the EXACTLY-ONCE constraint; (2) the assembly claim (REVERSE = the one hard
thing, or well-precedented?); (3) M4 invite side-effect caution; (4) the COST⊥TIMING spine;
(5) read-view dominance + role display/grant split; (6) right-sizedness. Re-test the Synthesis-
Trigger priors (DEFLECT/REVERSE + REVERSE mechanics) against the ledger code.
(Full confirmed code facts are in the skill invocation.)
```

---

## (a) Dimensions + Weights

Extracted from sensemaking's constraints (C1-C6), principles (FP1-FP3), and meaning-nodes:

| Dim | What it asks | Weight | Source |
|---|---|---|---|
| **D1 Grounding** (external-anchor) | Does the claim match the confirmed code (settlement.py, PaymentType, user.py, auth_service)? | **CRITICAL** | the determine-the-shape ask rests on canonical code |
| **D2 Money-safety** (project-risk) | Does the claim preserve the ledger invariants — exactly-once, conservation, atomicity? | **CRITICAL** | C5 (money-path), the settlement engine |
| **D3 Consolidation-fidelity** (frame-premise) | Does the consolidated Dispute shape faithfully realize the inherited dispute-meaning / structural-surface designs? | **CRITICAL** | the Synthesis Trigger |
| **D4 Right-sizedness** | Is the map the simplest sufficient shape for "shape + activation," not over/under-engineered? | HIGH | FP1 (cheapest-correct) |
| **D5 Actionability** | Does it give buildable per-backend shapes + activation, answering the literal ask? | HIGH | the deliverable (build-cards) |
| **D6 Honesty** | Does it state cost/deferral honestly, not optimism-bias the deferred mass? | MED-HIGH | the negative spec |

**Frame-premise test (fires — the candidate-space rests on inherited commitments):**
- **Premise P-a: held/paid is the right DEFLECT/REVERSE routing axis.** What-if-wrong: if held-vs-paid isn't real, the resolve shapes are fiction. **Survives** — `settlement.py`'s `Settlement.jump_id UNIQUE` makes held (no Settlement row → release/refund open) vs paid (Settlement row exists → re-settle blocked) a *code-enforced* distinction. The ledger itself validates the routing axis.
- **Premise P-b: the REVERSE balanced-pair is realizable on the ledger.** What-if-wrong: if the ledger can't express a compensating counter-event, REVERSE is fiction. **Survives** — `COMMISSION(−1,Jumper)+COMMISSION_CREDIT(+1,system)` is an existing balanced ±1 pair; the system-User is (per `user.py:48-49` comment) "the counterparty for platform-absorbed dispute losses." The mechanic has an exact in-code template + a ready counterparty.
- **Premise P-c: the read-views mirror list_users with no hidden new state.** What-if-wrong: if Task/User detail needs new state, "cheap read-view" collapses. **Survives** — `Settlement`/`Jump`/`Payment` all exist + queryable; the `(rows,total)`+subquery idiom is confirmed. (Amounts-via-Payment-join is a grain note, not new state.)

**External-anchor status: VALIDATED** — verdicts below cite `settlement.py` invariants, the `PaymentType` enum, the `user.py` system-User comment, `auth_service` (canonical code), not structural argument alone. Mechanism-independence NOT quarantined.

---

## (b) Fitness Landscape

- **Viable region** (high on D1/D2/D3): the SV6 map's spine (COST⊥TIMING), the read-view dominance, the build-card deliverable, the consolidated Dispute shape — all land here, grounded in cited code.
- **Boundary region** (strong core, specific weakness): **M3 claim-ledger-first** (money-safe but the held/paid asymmetry must be stated) and **M4 invite caution** (right conclusion, wrong justification). Both REFINE, not KILL.
- **Dead region**: empty — no load-bearing claim fails a critical dimension outright. (The naive "4 backends, 2 cheap, handle-by-hand uniformly" framing the loop *refuted* would have landed here on D2.)
- **Unexplored**: the real-money-scale dispute behavior (O-1 intake; the actual REVERSE implementation) — correctly deferred, not this inquiry's scope.

---

## (c) Candidate Verdicts (adversarial)

### C1 — M3 claim-ledger-first (the sharpest; innovation's RE-TEST TRIGGER)
- **Prosecution:** Shipping the Dispute entity + lane *without* a resolve action is a half-feature — and the "handle money by hand via release/refund" claim is **FALSE for a PAID jump**: `Settlement.jump_id UNIQUE` means a settled jump *cannot* be re-settled, so there is no manual clawback path. The claim-ledger could lull the founder into thinking a paid dispute is "handled" when the money is stuck.
- **Defense:** At points-scale a paid dispute doesn't *need* clawback — points are throwaway test currency; the founder records the claim and **absorbs** it (the system-User is literally the absorb-counterparty in the schema). For a **held** jump, the normal release/refund path *is* open (no Settlement row yet) — so held disputes genuinely resolve by hand. The ledger stays invariant-safe either way (no re-settlement attempted).
- **Collision:** The prosecution lands a real correction — "handle by hand" is not uniform. But it doesn't kill the move; it forces precision. The money-safety is **ASYMMETRIC**: held → manual release/refund (existing path); paid → record-and-absorb until REVERSE exists (safe because points are disposable + the absorb-counterparty exists). The claim-ledger never violates exactly-once/conservation (it writes no Payment rows). 
- **Verdict: REFINE** (D2 boundary). **Constructive:** the Disputes build-card must carry an explicit **"money-safety: asymmetric"** line — *held disputes → manual release/refund; paid disputes → record-and-absorb until REVERSE (points-scale-safe; the system-User absorbs).* This converts the innovation RE-TEST TRIGGER into a stated property. The claim-ledger-first increment survives as the cheapest dispute de-placeholder.

### C2 — The assembly claim ("the one hard thing is REVERSE-resolve")
- **Prosecution:** "Everything else is a read-view or near-copy" under-rates integration (near-copies still need wiring + tests + frontend tails); and "REVERSE is the one hard thing" may *over*-rate it — it has the `COMMISSION_CREDIT` template + the ready system-User — or *under*-rate the invite reconciliation + the MIGRATE.
- **Defense:** The claim is about the **cost-shape** (a long tail with one heavy point), not literal zero-effort. Grounded: read-views mirror a tested function; invite/grant are near-copies on a built seam; DEFLECT reuses `release_jump`; only REVERSE adds new ledger vocabulary (`DISPUTE_*`) + a new counter-event. That is the one genuinely-new money mechanic.
- **Collision:** The prosecution's "REVERSE is well-precedented" *strengthens* rather than refutes — REVERSE is the one genuinely-new event AND it rides the `COMMISSION_CREDIT` balanced-pair template + the already-schema'd system-User, so the hard part is **not from-scratch**. The "near-copy" framing holds as a cost-shape claim with the honest caveat that near-copies still need wiring.
- **Verdict: SURVIVE** (sharpening caveat). **Constructive:** state it as *"REVERSE-resolve is the one genuinely-new money event — and even it rides an existing balanced-pair template (`COMMISSION_CREDIT`) + the already-schema'd system-User, so it's the hard part but not from-scratch."* Caveat: "near-copy" ≠ zero — wiring + tests + the frontend tails remain (already flagged in decomposition).

### C3 — M4 invite side-effect caution
- **Prosecution:** The justification ("member-register seeds a wallet/bonus a staff shell mustn't inherit") is **wrong** — balances are ledger-derived (`balance = Σ Payment rows`); `register_user` seeds no wallet. A caution built on a phantom mechanism is itself a phantom.
- **Defense:** The *conclusion* (invite = its own endpoint reusing the token+email machinery, not `register()` overloaded) is still right — `register()` assigns no role and sends a member **verify-email** an invite shouldn't trigger (it sends an invite instead); invite needs role-assignment + `TokenPurpose.INVITE` + the invite template.
- **Collision:** Prosecution kills the *justification*; defense saves the *conclusion* on other grounds.
- **Verdict: REFINE** (D1 grounding). **Constructive:** correct the build-card's invite line to *"own endpoint reusing the token/email machinery — because `register()` assigns no role and triggers a member email-verification an invite shouldn't; NOT because of a wallet side-effect (balances are ledger-derived; no seeded wallet)."*

### C4 — The SV6 spine (COST⊥TIMING)
- **Prosecution:** Two axes over-engineers a solo-founder decision; "build cheap now, defer the rest" is the whole call — the formalism is cleverness the user didn't ask for.
- **Defense:** The two axes earn their keep on the **internal counter-example**: the dispute-LANE is cheap (a read-view) yet timed LATE (gated on the entity + no referent). A single cost-axis says "build the lane now" — but you *can't* (no entity) and *shouldn't* (no disputes). The referent axis is what correctly defers the cheap-but-unreferenced lane.
- **Collision:** The counter-example is decisive — a one-axis model mis-orders the lane. The split is the *minimum* needed to not mis-order, not over-engineering.
- **Verdict: SURVIVE** (presentation caveat). **Constructive:** present it plainly — *"build what's needed now; cost is the tiebreaker"* — not as heavy theory, to avoid the over-engineering *perception* the prosecution names.

### C5 — Read-view dominance (M1) + role display/grant split
- **Prosecution:** "Covers most of the surface" over-counts — the dispute-lane is a read-view only *after* the entity exists; counting it inflates "dominant."
- **Defense:** The claim is about the **pattern**, not now-timing: Tasks + user-detail + role-display ship the read-view pattern NOW (3 surfaces); the lane reuses the *same* pattern later. `UserRow.role` = a column read (confirmed cheap); the display(P1)/grant(P2) split is a clean read/write cut at `User.role`.
- **Collision:** The prosecution's point is already handled — the finding marks the lane "gated on the entity, NOT now-shippable." Stated as "the read-view *pattern* is dominant (3 now + 1 later)," it doesn't over-count.
- **Verdict: SURVIVE.** **Constructive:** keep the "lane gated on entity" qualifier explicit so "dominance" reads as a pattern claim, not "4 sections now."

### C6 — Right-sizedness (the whole run)
- **Prosecution:** A 7-discipline loop for "determine the shape of 4 backends" is over-machinery; the answer fits in a paragraph ("2 cheap reads now, defer disputes + staff").
- **Defense:** The loop surfaced **load-bearing structure a paragraph misses**: the held/paid money-safety asymmetry (C1 — prevents a money-stuck bug), the role display/grant split (C5 — lets a staff fragment ship now), the claim-ledger-first increment (C1), the `COMMISSION_CREDIT`/system-User precedent (C2), the M4 justification fix (C3). A paragraph would have shipped the naive "4 backends, 2 cheap, handle-by-hand" framing the loop *refuted* on D2.
- **Collision:** The extra over the literal ask is **grounded + load-bearing, not padding**. The deliverable (build-cards: shape + activation per backend) directly answers "their shape + what's needed to make them active." The money-safety asymmetry alone justifies the depth.
- **Verdict: SURVIVE** (output-leanness caveat). **Constructive:** the finding should present as crisp build-cards (the actionable shape), NOT a re-narration of the 7 disciplines.

### Synthesis-Trigger re-test (consolidation fidelity, D3)
- **DEFLECT/REVERSE routing** realizes the dispute-meaning design AND is code-validated (P-a: the `jump_id UNIQUE` constraint *is* the held/paid boundary). ✓
- **REVERSE mechanics** (dispute_id-keyed balanced pair, `_SIGN`, system-User) realize the structural-surface design AND have an exact in-code template (P-b: `COMMISSION_CREDIT` + the system-User comment naming dispute-absorption). ✓ — *strengthened* vs sensemaking's IC-2 (the template is concrete, not just "the ledger exists").
- **Caveat (carried from IC-2):** the `DISPUTE_*` `PaymentType` values are not yet enumerated in code — a build-time ADD, correctly deferred. Confirmed absent (the enum lists DEPOSIT/WITHDRAWAL/ESCROW_HOLD/PAYOUT/COMMISSION/COMMISSION_CREDIT/REFUND only).

---

## (d) Coverage Map

| Dimension | C1 | C2 | C3 | C4 | C5 | C6 |
|---|---|---|---|---|---|---|
| D1 Grounding | ✓ | ✓ | ✗→fix | ✓ | ✓ | ✓ |
| D2 Money-safety | boundary→REFINE | ✓ | n/a | n/a | n/a | ✓ |
| D3 Consolidation | ✓ | ✓(strengthened) | n/a | ✓ | ✓ | ✓ |
| D4 Right-sized | ✓ | ✓ | ✓ | boundary | ✓ | ✓ |
| D5 Actionability | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D6 Honesty | →REFINE | caveat | →REFINE | ✓ | ✓ | ✓ |

All 6 load-bearing claims tested against all critical dimensions. No dimension produced only-noise (each discriminated). No unexplored region adjacent to a viable one (the real-money REVERSE impl is correctly out-of-scope).

## (e) Signal + Convergence Telemetry

- **Verdicts:** 4 SURVIVE (C2, C4, C5, C6 — with caveats) + 2 REFINE (C1 money-safety-asymmetry, C3 justification-correction). 0 KILL.
- **Dimension coverage:** 6 dimensions, all critical ones (D1/D2/D3) tested + external-anchor cited. Frame-premise test fired (3 premises, all survived against the ledger code).
- **Adversarial strength: STRONG** — every claim faced a real prosecution; two (C1, C3) landed corrections that change the finding (the asymmetry; the justification). Not rubber-stamping (2 REFINEs), not nitpicking (the REFINEs are load-bearing — C1 prevents a money-stuck misconception, C3 removes a phantom risk).
- **Landscape stability: STABLE** — the SV6 map survives intact; the 2 REFINEs are precision-adds, not structural changes.
- **Clean SURVIVE exists:** YES (C2 assembly, C4 spine, C5 dominance — no critical-dimension caveat).
- **Mechanism-independence: VALIDATED** (verdicts cite `settlement.py`, `PaymentType`, `user.py`, `auth_service` — external anchors; not quarantined).
- **Failure modes observed:** none (no wrong-dimensions — dims extracted from sensemaking + the money-path; no rubber-stamp/nitpick — balanced verdicts; no external-grounding-absence — code cited throughout; no self-reference — subject is code, not the discipline).

**Signal: PROCEED / TERMINATE** the SIC loop — convergence reached (a clean SURVIVE exists; the landscape is stable; coverage is sufficient). The 2 REFINEs are **constructive corrections the finding (CONCLUDE) must fold in**, not re-run triggers:
1. **Disputes build-card** gains a "money-safety: asymmetric (held→manual release/refund; paid→record-and-absorb until REVERSE)" line.
2. **Staff&Roles build-card's invite line** corrects the justification (own-endpoint because register assigns-no-role + sends-member-verify-email; NOT a wallet side-effect).
3. **Assembly claim** sharpens to "REVERSE is the one genuinely-new money event — well-precedented, not from-scratch."
4. **Presentation:** crisp build-cards; the COST⊥TIMING spine stated plainly; the dispute-lane's "gated on entity" qualifier kept explicit.
