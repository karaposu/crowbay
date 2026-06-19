# Critique — Wallet Linkage

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-02__wallet-linkage/_branch.md` (evaluating `innovation.md`'s survivors + the inherited 5-piece decomposition, against `sensemaking.md`'s anchors).

---

## Phase 0 — Dimensions (weighted)

| Dim | Asks | Weight | Success criterion |
|---|---|---|---|
| **D1 Money-safety / irreversibility** (project risk) | prevents silent irreversible loss (wrong address · debit-then-fail · send-to-uncontrolled)? | **CRITICAL** | no path silently loses a Jumper's earnings |
| **D2 Loop-completion (Correctness)** | does the Jumper actually RECEIVE their money? | **CRITICAL** | money provably arrives at a destination the Jumper controls |
| **D3 Launch-feasibility** | buildable fast, mock-first? | **CRITICAL** | days–weeks, reuses existing infra |
| **D4 Conversion / friction (UX)** | minimal friction at the moment the Jumper is owed money? | HIGH | a Jumper gets paid without installing/pasting if possible |
| **D5 Frame-fidelity** | consistent with the settled money frame (two-phase hold · custodial · single-rail · **start-small / minimize-custody**)? | **CRITICAL** | doesn't contradict the hold or balloon custody |
| **D6 House-pattern fit** | reuses Payment ledger · phone-verify · capability-flag · server-driven clients? | HIGH | maps onto existing repo patterns |
| **D7 External-dependency risk** | how much hinges on **@wallet** (external, unverified)? | HIGH | a single external dependency can't strand all payouts |

**Frame-premise test** (candidate-space rests on inherited commitments) — three load-bearing premises, each prosecuted:
- **P1 "the two-phase hold exists (⇒ internal-balance)."** If wrong → push model. *Tested in the set:* innovation's Constraint-REMOVE tried to remove internal-balance and found the hold forces it. ✓
- **P2 "@wallet can programmatically pay a @username (incl. un-activated recipients)."** If wrong → auto-sweep + @username-default collapse. **THE load-bearing external premise.** *Hedged in the set:* the paste-external fallback (E6) + validate-first. → must be dimension **D7**. ✓
- **P3 "custodial + start-small (don't hold balances long)."** If wrong → balance-as-product (E7). *Challenged.* ✓

**External-anchor criterion** (on D6 + D7): in-repo claims (Payment ledger, phone-verify, capability flag, server-driven clients) are checkable here; **@wallet behavior is external + unverified** → candidates resting on it carry a quarantine.

---

## Phase 1 — Fitness Landscape

- **Viable:** the Jumper receives the money + no loss path + ships fast + fits the frame + low friction. The **one-tap-cash-out-to-@username + accumulate-balance** shape sits here (if @wallet behaves).
- **Dead:** push-to-stored-address auto-payout (contradicts the hold, D5; risks silent loss, D1); debit-then-fail (D1); stranding all payouts on @wallet with no fallback (D7).
- **Boundary:** auto-sweep (great **if** @wallet auto-receives for un-activated users — the open fact); @username-only without a paste hedge (D7).
- **Unexplored (critique catch):** **gas economics** — sweeping *every* payout = a transaction per payout; for frequent small ($15) tasks that is many tiny gas fees, worse than accumulate-then-cash-out-once. Innovation under-weighted this. → forces a refinement (below).

---

## Phase 2–3 — Candidate Verdicts (adversarial)

**CAND-B — the emergent auto-sweep architecture (auto-sweep-to-@username when the hold clears; P1/P2/P4 dissolve)** *(the headline)*
- *Prosecution:* (1) **gas** — per-payout sweeps are inefficient for frequent small amounts; accumulate-then-withdraw-once is cheaper. (2) **@wallet un-activated-recipient unknown** — if @wallet doesn't auto-receive for a user who never opened it, auto-sweep fails *silently* (D1 + D2 fail). (3) **removes choice** — auto-pushing crypto to users who didn't ask (some don't want @wallet / want to accumulate / want self-custody). (4) *user-perspective:* "simpler to use" but not obviously "simpler to build safely" given (1)+(2).
- *Defense:* eliminates the **paste-error loss class** for the default (huge D1); zero friction (D4); collapses 3 pieces to a job (D3); the PayPal pay-to-identifier pattern proves the shape.
- *Collision:* defense strong on D1/D4, but prosecution wins TWO points that **REFINE** rather than kill: (a) gas → **don't sweep per-payout — accumulate a balance, and cash out on a one-tap "send to my Telegram" OR a threshold/dormancy sweep**; so the withdrawal doesn't fully *dissolve*, it *shrinks* to a one-tap, no-address cash-out (the destination is the identity — no resolver for the default). (b) @wallet-unknown → **validate @wallet's behavior first**, keep the **paste-external hedge**, and **confirm receipt** (not fire-and-forget).
- **Verdict: SURVIVE (ranked #1), refined.** D1 HIGH (no paste errors on the default) · D2 HIGH (conditional on @wallet) · D3 HIGH · D4 HIGH · D5 HIGH (threshold-sweep + don't-hold-long fits start-small) · D6 HIGH · D7 **MED — quarantined** (the @username leg rests on @wallet; the paste hedge is the un-quarantined backstop). **The refined shape: a derived balance + a one-tap cash-out-to-@username (no address) + threshold/dormancy auto-sweep + a paste-external hedge — not a fire-and-forget per-payout push.**

**CAND-A — the inherited 5-piece decomposition (full withdrawal-op + destination-resolver + paste-UI + validation for every Jumper)**
- *Prosecution:* heavy — a paste/validation/withdrawal flow for *every* Jumper when most just want money in their Telegram.
- *Defense:* complete; handles self-custody.
- **Verdict: REFINE → CAND-B.** Subsumed: CAND-B is CAND-A *shrunk for the default* (one-tap @username) with the same pieces surviving as the *self-custody escape path*. The 5 pieces aren't wrong — they're the minority path.

**CAND-C — balance = a derived view of the ledger (no mutable debit; idempotent send-row)**
- **Verdict: SURVIVE.** Strong on D1 (race-free; no debit-then-fail) + D6 (the correct ledger pattern). Fold into the model.

**CAND-D — dormancy / pay-to-identifier policy (abandoned balances)**
- *Prosecution:* "expires/escheat" of users' crypto has legal nuance — you can't simply confiscate.
- **Verdict: SURVIVE, refined.** Dormancy = **auto-sweep-out to @username after X** (return the money), NOT seize it. Supplies the abandoned-balance answer the 5 pieces lacked.

**CAND-E — new-address-hold (a paste to a never-seen external address waits longer / operator ok)**
- **Verdict: SURVIVE.** Low-stakes, clearly-good fraud control on the paste path (D1).

**CAND-F — @username-default + paste-external hedge**
- **Verdict: SURVIVE.** This IS the D7 resilience design — the paste-fallback must exist (even if hidden) so a @wallet outage/deplatform can't strand all payouts. De-risks the load-bearing external dependency.

**CAND-G — balance-as-product (platform is the wallet; fiat-like balance)**
- *Prosecution (D5, critical):* holding user balances long-term = "are you a bank?" + custody liability — contradicts start-small/minimize-custody.
- **Verdict: DEFER → FRONTIER.** A product-strategy bet, not a launch mechanic; **threshold-auto-sweep is its launch-safe slice** (don't hold long — sweep out). Consistent with innovation.

---

## Phase 3.5 — Assembly Check

The SURVIVE set assembles into the refined recommendation (evaluated as one candidate → passes D1–D7):

> **Wallet linkage at launch = a derived-balance view of the `Payment` ledger (C). The Jumper sees their balance and either taps "cash out to my Telegram" — one tap, no address, @username via @wallet — or it auto-sweeps on a threshold/dormancy (B + D, sweep-out-not-seize). Paste-external is the hidden hedge + self-custody escape, with a new-address-hold (E + F). Validated first against @wallet's actual behavior (incl. un-activated recipients), with receipt confirmation. Refunds auto-go to the funding sender (P3). The 5 decomposition pieces shrink — P1 → a one-tap cash-out, P2 → "@username = identity (no resolution); paste = escape", P4 → a button + balance view, P5 → reuse the ledger.**

This is strictly simpler and safer than the original 5-piece for the default Jumper (no address ever typed ⇒ the paste-error loss class is gone) while keeping the self-custody escape and a single-dependency hedge. **SURVIVE (ranked #1).**

---

## Phase 4 — Coverage Map + Signal

**Coverage:** the 5 pieces + the destination mechanisms + the frame premises (P1–P3) are evaluated. Two items pulled from "unexplored" into the answer: **gas economics** (→ accumulate + threshold-sweep, not per-payout) and the **@wallet un-activated-recipient behavior** (→ the validate-first dependency + receipt confirmation).

**Mechanism-independence:** the ledger/UX/house-pattern claims are **validated** against in-repo artifacts (the `Payment` ledger; phone-verification; the capability-flag + server-driven-card pattern from the clarifier). The **@wallet behavior** (programmatic username-send + un-activated-recipient handling) is **quarantined** — external, unverified in-session; the paste-external hedge is the un-quarantined backstop, so the *architecture* is sound even though its @username *leg* is quarantined.

**Signal: TERMINATE** — one clean SURVIVE (the refined one-tap-cash-out/auto-sweep architecture); the candidate space is covered; the boundary candidates (balance-as-product) are parked with triggers; the two prosecution wins (gas, @wallet) refined the headline rather than killing it.

**Ranked survivors:** ① the refined architecture (one-tap-@username-cash-out + accumulate + threshold/dormancy-sweep + paste-hedge) · ② CAND-C derived-balance-ledger · ③ CAND-F @username+paste-hedge (the D7 resilience) · ④ CAND-D dormancy-sweep-out · ⑤ CAND-E new-address-hold · [the 5 pieces survive as the self-custody escape path via CAND-A→REFINE]. Deferred: balance-as-product.

---

## Convergence Telemetry

- **Dimension coverage:** 7 dims (4 critical + 2 high + 1 high); project-specific risk axes included (D1 money-safety, D7 external-dependency); frame-premise test ran (P1–P3). No Wrong-Dimensions / Dimension-Blindness / Axis-Absence — the gas axis (initially unexplored) was pulled in.
- **Adversarial strength: STRONG** — the headline got a real two-point prosecution (gas + @wallet-unknown) that materially refined it; severity-weighted (CAND-G lost on the critical D5; the gas point was a refine, not a kill); user-perspective objection constructed.
- **Landscape stability: STABLE** — survivors cluster in the viable region; the gas point shifted the headline's *shape* (per-payout → accumulate+one-tap) without re-drawing the landscape.
- **Clean SURVIVE exists: YES** (the refined architecture).
- **Failure modes observed:** none — not rubber-stamping (a real REFINE on the headline), not nitpicking (defenses + severity weighting; frontier preserved as a seed), not external-grounding-absence (in-repo verified; @wallet explicitly quarantined).
- **Mechanism-Independence Quarantine:** PARTIAL — the architecture + ledger/UX are validated; the @username leg is quarantined pending @wallet validation (paste hedge backstops).
- **Overall: PROCEED** (→ Routelister, then CONCLUDE). The question is answered: wallet linkage deep-dived into a much-simpler-than-sketched concept — a derived balance + a one-tap (no-address) cash-out to the Telegram identity + a paste hedge — with its single load-bearing dependency (@wallet behavior) named and hedged.
