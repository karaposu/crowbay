# Critique — Minimal Launch Concepts

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/_branch.md` (evaluating `innovation.md`'s survivors + the inherited 10-concept plan from `decomposition.md`, against `sensemaking.md`'s anchors).

---

## Phase 0 — Dimensions (weighted, extracted from sensemaking)

| Dim | Asks | Weight | Success criterion |
|---|---|---|---|
| **D1 Loop-closure (Correctness)** | Does it let a task go post→fund→do→prove→verify→settle? | **CRITICAL** | a real task can be funded, done, proven, reviewed, and paid/refunded |
| **D2 Launch-feasibility (Feasibility)** | Can a small team ship it fast? | **CRITICAL** | buildable in days–weeks, mock-first, keyless CI |
| **D3 Money-safety (project risk axis)** | Bounds custodial / regulatory / irreversibility risk? | **CRITICAL** | custodial exposure capped; no irreversible-loss path without a remedy |
| **D4 User-pin fidelity (Coherence-with-ask)** | Honors manual-verify + USDT/TON + smaller-simpler-scopes? | **CRITICAL** | the three pins are respected, not sidestepped |
| **D5 Elegance / parsimony** | Simplest sufficient? | HIGH | no concept heavier than the loop needs |
| **D6 House-pattern fit (project coherence)** | Reuses proven idioms (off\|mock\|real selector, operator gate, plain services) vs invents? | HIGH | maps onto existing repo patterns |
| **D7 Graduation clarity (Robustness-over-time)** | Each lean form has an honest graduation trigger? | MED | every scaffold names what replaces it + when |

**Frame-premise test** (candidate space rests on inherited sensemaking/decomposition commitments — required). Three load-bearing premises, each prosecuted "what-if-wrong":
- **P1 "minimal launch needs REAL money."** If wrong → the money half is premature; launch on points. *Challenged in the set* (E5 points-pilot). ✓
- **P2 "the platform must custody funds."** If wrong → peer-to-peer / Stars. *Challenged* (E7, E2b). ✓
- **P3 "verification must gate payout (human, pre-pay)."** If wrong → exception-based. *Challenged* (E4). ✓
→ The inherited frame's premises are visible AND challenged in the candidate set (innovation's audit did this). No invisible frame; no upstream re-pass needed.

**External-anchor criterion** (on D6 + D3): in-repo claims (clarifier `off|mock|real`, `OPERATOR_USER_IDS`, plain-service style) are checkable here; crypto-platform claims (TON @wallet username-send, Telegram Stars ToS) are external and unverified in-session → candidates resting on them carry a mechanism-independence quarantine.

---

## Phase 1 — Fitness Landscape

- **Viable:** closes the loop + ships fast + bounds money risk + honors the pins + reuses house patterns. The emergent "loop-once + settlement-flag" architecture sits here.
- **Dead:** blocks launch on hard infra (contract escrow); unbounded custodial public money (no caps/identity); drops the loop.
- **Boundary:** great-but-one-open-risk — Stars (ToS unknown), peer-to-peer (non-payment hole), exception-verify (claw-back needs a stake).
- **Unexplored:** non-crypto / stay-points-forever as a *product strategy* (not a launch-concept gap — flagged); the KYC depth for a *truly public* (uncapped) money launch.

---

## Phase 2–3 — Candidate Verdicts (adversarial)

**CAND-B — the emergent architecture: "build the 10-concept loop ONCE, settlement as a flag (`off|points|ton|usdt`), launch on points → flip to TON"** *(the headline)*
- *Prosecution:* "launch on points" isn't a money-marketplace launch — it's a different product (a free task board), and proving the loop on points gives **false confidence about the hard part** (money brings fraud/disputes/irreversibility that points don't). User-perspective objection: the user named USDT/TON as good options — they want a money launch, not a points demo.
- *Defense:* the selector is the project's OWN proven pattern (`CLARIFIER_BACKEND = off|mock|real`, verified in-repo) → near-zero new abstraction; it sequences PRODUCT-hypothesis before FINANCIAL-hypothesis (correct MVP order); it doesn't skip money, it flips a flag to TON-first/manual exactly as the user asked.
- *Collision:* the "points ≠ money / false confidence" objection is real but REFINES, not KILLS → fix: build the `ton` backend **alongside** (not after) points; frame points as a PRODUCT-hypothesis test, not money-readiness; the money-specific risks are carried by the other survivors (D, F, identity floor) when the flag is `ton`.
- **Verdict: SURVIVE.** D1 HIGH · D2 HIGH · D3 HIGH (points=0 risk; ton inherits safeguards) · D4 **MED-HIGH (caveat:** the points framing slightly sidesteps the money pin — present points as an *optional safer first step*; the architecture also supports launching **directly on TON**) · D5 HIGH · D6 HIGH (it IS the house pattern) · D7 HIGH. Mechanism-independence **validated** (rests on the in-repo clarifier pattern).

**CAND-A — the inherited 10-concept plan (custodial / manual / TON-first, settlement as foundational build)**
- *Prosecution:* front-loads the hardest, riskiest part — building custodial real-money settlement (C3+C10) FIRST means the first thing live is the riskiest thing; that's the opposite of the user's "defer the hard things."
- *Defense:* it's the honest complete inventory — nothing hidden; custodial+manual is buildable in days.
- *Collision:* not wrong, **SUBSUMED** by CAND-B (which is CAND-A with settlement behind a flag).
- **Verdict: REFINE → CAND-B.** The 10 concepts are correct AS the content; the refinement is "wrap C3/C10 in the selector + sequence via points/off." (The 10 survive as the build-list; CAND-B is the better framing.)

**CAND-C — pay-to-@username via TON @wallet (collapse C1 wallet-link)**
- *Prosecution:* depends on TON @wallet username-send behaving frictionlessly — **external, unverified**; if the recipient must claim/hold a wallet it isn't frictionless; ties fund-receipt to a Telegram account (account loss = fund loss).
- *Defense:* lowest-friction payout for a Telegram-native app.
- **Verdict: SURVIVE (quarantined).** Strong on D2/D5; **mechanism-independence QUARANTINED** — validate @wallet username-send before relying on it; keep address-paste (the lean alt) as the fallback.

**CAND-D — two-phase release / post-approval hold window**
- *Prosecution:* adds payout latency (Jumper waits N more days) — dents Jumper-trust UX.
- *Defense:* the only cheap claw-back for irreversible crypto payouts; fills a real gap (no post-payout remedy in the 10).
- **Verdict: SURVIVE.** Strong on D3 (money-safety); tune N small. Fold into C3/C6.

**CAND-E — operator cockpit (merge C5 review + C7 admin)**
- **Verdict: SURVIVE.** Pure simplification (D5/D2). Caveat: keep the verdict logic (C5) conceptually separable so AI-verify can later replace the human at that seam without touching the shell (D7).

**CAND-F — geo/category-bounded launch**
- **Verdict: SURVIVE.** Bounds the trust/legal/regulatory surface (D3); a launch-scoping decision, not a build (D2). Proven gig pattern.

**CAND-G — Telegram Stars as the rail**
- *Prosecution:* Stars are scoped to in-app digital goods; paying humans for tasks likely **violates Stars ToS**, and user cash-out is restricted → platform-ban risk, worse than custodial crypto. External, unverified, likely-adverse.
- *Defense:* if allowed, Telegram custodies + handles compliance — dodges the whole custody problem.
- **Verdict: DEFER (quarantined).** Huge upside hinging on an unverified, likely-adverse ToS reading. Revival: confirm Stars ToS permits paying for tasks + user cash-out.

**CAND-H — exception-based verification (pay-fast, spot-check, penalize-on-audit)**
- *Prosecution (D3, critical):* crypto irreversibility ⇒ "penalize on audit" has nothing to claw back from without a stake/hold; pay-before-verify invites do-nothing-get-paid fraud at launch.
- **Verdict: DEFER.** Loses on the critical money-safety dimension at launch; needs CAND-D + a stake first. Honest graduation, not launch work. Revival: when review volume justifies + hold/stake exists.

**CAND-I — peer-to-peer direct settlement (platform certifies, Launcher pays directly)**
- *Prosecution (D1, critical):* non-payment hole — Launcher ghosts after certification; Jumper worked for nothing; the platform's certificate is worthless leverage without escrow. Breaks the core "Jumpers get paid" promise.
- **Verdict: REFINE → FRONTIER.** The cleanest custody-escape but structurally needs the trust-leverage moved off-platform too (Launcher upfront-stake / non-platform escrow) — and that re-introduces custody. Seed: "custody-escape requires escrowing the *leverage*, not just the money." Revival: pair with Launcher-stake.

**CAND-J — peer/jury verification (other Jumpers confirm)**
- *Prosecution:* collusion risk; slower + heavier than one trusted operator at low launch volume.
- **Verdict: DEFER → FRONTIER.** Wrong tool for launch scale (one operator wins at low volume); the decentralized-verification seed is the *scaling* answer, not the launch answer. Revival: when one operator saturates.

---

## Phase 3.5 — Assembly Check

The SURVIVE set assembles into the finding's recommended shape (evaluated as one candidate against D1–D7 → passes):

> **Build the 10-concept loop ONCE, with settlement as a flag (`off|points|ton|usdt`). Launch BOUNDED (geo/category, capped, invite-only). Operator cockpit for the manual half. TON-native payout to @username with a two-phase hold. Deferred escapes — Stars, peer-to-peer, exception-verify, peer-jury — named as the graduation paths.**

This assembly is strictly better than any single survivor: it dissolves the sensemaking "real-money-minimal contradiction" (money is a flag-flip on a working loop) AND the decomposition "C3+C10 heaviest" flag (the heavy pieces move behind the flag) — while honoring all three user pins when the flag is `ton`. **SURVIVE (the ranked #1).**

---

## Phase 4 — Coverage Map + Signal

**Coverage:** the 10 lifecycle concepts (loop) + the money/custody/verification axes + the frame premises (P1–P3) are all evaluated. One **unexplored** region flagged (product-strategy, not a launch-concept gap): *should the platform stay points-only / non-crypto indefinitely?* — out of this inquiry's scope (the user asked about money rails), routed to Open Questions.

**Mechanism-independence:** the headline (CAND-B) and the house-pattern claims are **validated** against in-repo artifacts read this session (the clarifier `off|mock|real` selector; `OPERATOR_USER_IDS`; plain-service style). The crypto-platform claims (CAND-C @wallet username-send; CAND-G Stars ToS) are **quarantined** — external, unverified in-session; flagged for validation before reliance.

**Signal: TERMINATE** — one clean SURVIVE (CAND-B + the assembly) with no critical-dimension caveat (the only caveat, D4, is resolved by presenting points as optional and TON-direct as supported); the candidate space is well-covered; the two boundary candidates (Stars, peer-to-peer) are correctly parked with revival triggers, not forced.

**Ranked survivors:** ① the assembly architecture (CAND-B core) · ② CAND-D two-phase hold · ③ CAND-E operator cockpit · ④ CAND-F bounded launch · ⑤ CAND-C pay-to-@username *(quarantined)* · [the 10 concepts survive as the build-list via CAND-A→REFINE]. Deferred: Stars, exception-verify, peer-to-peer, peer-jury.

---

## Convergence Telemetry

- **Dimension coverage:** 7 dims (4 critical + 2 high + 1 med); project-specific risk axis (D3 money-safety) + house-pattern axis (D6) included; frame-premise test ran (P1–P3 challenged). No Wrong-Dimensions / Dimension-Blindness / Axis-Absence signals.
- **Adversarial strength: STRONG** — real KILL-adjacent verdicts (2 DEFER-to-frontier, 2 DEFER, 1 REFINE-subsume); every candidate got prosecution + defense + collision; user-perspective objection constructed on the headline; severity-weighted (CAND-H/I lost specifically on the critical D3/D1, not on minor flaws).
- **Landscape stability: STABLE** — survivors cluster in the viable region; no candidate forced a re-draw.
- **Clean SURVIVE exists: YES** (CAND-B + assembly).
- **Failure modes observed:** none — not rubber-stamping (differentiated verdicts), not nitpicking (defenses + severity weighting; frontier candidates preserved as seeds not killed), not external-grounding-absence (in-repo claims verified; crypto-external explicitly quarantined, not silently passed).
- **Mechanism-Independence Quarantine:** PARTIAL — the headline is validated (in-repo anchor); CAND-C + CAND-G quarantined pending external (crypto-platform) validation.
- **Overall: PROCEED** (→ Routelister, then CONCLUDE). The question is answered: a ranked, loop-closing, risk-bounded set of ~10 concepts + a simpler-than-asked emergent architecture, with the user's "smaller simpler scopes" delivered both per-concept and at the architecture level.
