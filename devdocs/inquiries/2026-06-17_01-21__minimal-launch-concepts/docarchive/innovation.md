# Innovation — Minimal Launch Concepts

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/_branch.md` (seed = the 10 loop-closing concepts from `decomposition.md`; the user explicitly asked for "alternatives with smaller simpler scopes").

## Seed + Methodology-Mode

**Seed:** the thinnest custodial / manual / TON-first real-money loop (10 concepts). Where are the simplest-safe forms, the cross-piece collapses, and the load-bearing assumptions worth inverting?
**Inherited mode:** Standard-default (elaborate the committed 10 + find simplifications). **Alternative named:** Contrarian-rethink (Framer-weighted) — challenge whether minimal launch needs real money / custody / on-platform settlement at all. **What follows under the alternative:** harder pressure on real-money/custodial/manual/one-operator → would surface points-only, Stars, peer-to-peer escapes. **Decision:** run **Standard-default**, and route the contrarian work through the **Inherited Frame Audit** (below) on the five central assumptions — defense-in-depth without abandoning the elaboration the user asked for.

**Central assumptions (for the audit):** A1 real-money (Design/Belief) · A2 custodial hot-wallet (Design) · A3 loop closes on-platform (Belief) · A4 manual/human verification (Constraint) · A5 one-operator centralized ops (Design).

---

## Phase 2 — Generate (7 mechanisms × generic / focused / contrarian)

**1. Lens Shifting (Framer)**
- *generic* — under a **closed invite-only beta (≤N trusted users)** lens, the heavy trust/legal concepts (C8 KYC-ish, C9 heavy ToS) shrink to near-zero; the loop stays. The lean forms become correct, not corners cut.
- *focused (C3)* — under an **"operator pays from their own wallet, platform just records it"** lens, settlement is bookkeeping, not payments-engineering: the platform holds no programmatic funds; the operator is a human escrow. Collapses C3+C10 to "a ledger + a human who sends."
- *contrarian* — under a **"platform never touches money"** lens, the Launcher pays the Jumper **directly** after the platform *certifies* completion; the platform is a trust/verification layer, not a custodian. (Challenges A2/A3.)

**2. Combination (Generator)**
- *generic* — **C5 manual-review + C7 admin-console = one "operator cockpit"** (a single screen: pending proofs + fund-confirms + payout/refund). Two concepts → one surface.
- *focused* — **C2 reconciliation + TON transfer-comment + C6 lifecycle**: the deposit comment IS the task id and the deposit event IS the `funded` transition → funding+reconcile+state-advance become one event handler.
- *contrarian* — **C1 wallet-link + C3 payout + Telegram @wallet**: TON's @wallet can send to a **Telegram username** — no address capture. Collapses C1 entirely (pay the handle, not an address).

**3. Inversion (Framer; depth-checked to system level)**
- *generic* — "platform holds funds" → "holds none" (component) → invert again: "something must escrow" → "**nothing escrows — the platform is an escrow of TRUST (a completion certificate), not of MONEY**" (system level). Reveals the real trilemma: custody-of-money risk (platform) vs non-payment risk (Jumper) vs contract complexity.
- *focused (A4)* — "a human watches every recording" → "the human watches **nothing by default**, spot-checks a sample, pays on trust, penalizes on audit" (system level: **verification is exception-based, not gate-based**).
- *contrarian (A1)* — "tasks are paid" → "**tasks are unpaid at launch (reputation/points only)**" (system level: launch with no money; the money half collapses to a points ledger). Proves the task→proof→verify loop with zero financial/regulatory risk.

**4. Constraint Manipulation (Framer; both directions)**
- *ADD* — "platform may never hold a user's funds > 24h" → forces review-within-24h-or-auto-refund (cheap consumer-protection default; shapes C3/C5/C6).
- *ADD* — "every task value ≤ $X at launch" → bounds liability/regulatory exposure → makes custodial acceptable + defers KYC (the controlled-launch from sensemaking, made concrete).
- *REMOVE* — "the platform settles" → **peer-to-peer settlement** (Launcher pays Jumper directly; platform certifies) → escapes custody (= Lens-contrarian / Inversion-generic).
- *REMOVE* — "verification before payout" → pay-on-submission, verify-after (= Inversion-focused; needs a claw-back).

**5. Absence Recognition (Generator; both levels)**
- *patch* — **no post-payout remedy.** The 10 have C-REFUND (pre-payout) but crypto payouts are irreversible; if the Launcher disputes after payout there's no remedy. Missing: a **two-phase release / post-approval hold window** (funds withdrawable only after N days) = a cheap claw-back window.
- *patch* — **no gas/network-fee owner.** TON/USDT transfers cost gas; C3's fee model must say who pays (deduct from payout or platform absorbs).
- *redesign (what-if-from-scratch)* — money and reputation could be **one "value ledger" with a pluggable settlement backend** — the project **already** uses exactly this shape for the clarifier (`CLARIFIER_BACKEND = off|mock|real`, mock-first, keyless CI). Absence: payments are being treated as a separate subsystem when they should be **`SETTLEMENT_BACKEND = off | points | ton | usdt`** — launch on `points`/`off`, flip to `ton` behind a flag.
- *redesign (already-present-in-different-form)* — the `off|mock|real` backend pattern AND the `OPERATOR_USER_IDS` gate already exist in the repo. The launch payments/ops concepts should **reuse** them, not invent new ones.

**6. Domain Transfer (Generator; native + different)**
- *native (P2P crypto)* — early **LocalBitcoins / Paxful**: custodial escrow + staff manual dispute arbitration, started small. Validates custodial+operator as the proven launch form; names the graduation (automated escrow + arbitration tiers).
- *native (Telegram/TON)* — Telegram has **@wallet (TON) + Telegram Stars** (a native fiat-funded rail Telegram itself custodies + compliance-handles). Importing **Stars** could dodge crypto custody entirely (Telegram is the custodian). *Caveat: Stars are scoped to in-app digital goods; paying humans for work may violate Stars ToS — needs validation.*
- *different (gig/ride-share)* — **Uber/DoorDash**: hold the payer's money, pay the worker after completion, claw back on dispute, launched **one city at a time**. Imports: a **geo/category-bounded launch** + the **post-completion hold window** (the absence above).

**7. Extrapolation (Generator)**
- *generic* — manual review saturates one operator fast → **the manual/custodial forms have a hard ceiling in tasks/day-per-operator**; size the launch (invite/cap) under it, or the AI-verify graduation arrives sooner than planned.
- *focused* — Telegram pushing TON wallet toward ~1B users → TON-native + @username payments get easier over time; USDT-on-TON likely arrives → C10's fast-follow gets cheaper. TON-first ages well.
- *contrarian* — crypto regulation tightens → custodial money-handling becomes a **licensing burden with a regulatory expiry** → the custody-escapes (peer-to-peer, Stars, points) aren't just "graduation," they may become mandatory. Raises their priority.

---

## Inherited Frame Audit

| Central assumption | Type | Challenged in candidate set? | By |
|---|---|---|---|
| A1 real-money | Design/Belief | **YES** | Inversion-contrarian (points-only), Constraint-REMOVE, Stars (fiat), Extrapolation-contrarian |
| A2 custodial | Design | **YES** | Lens-contrarian (P2P), Inversion-generic (holds none), Domain (Stars custodies) |
| A3 loop closes on-platform | Belief | **YES** | peer-to-peer direct payment |
| A4 manual verification | Constraint | **YES** | Inversion-focused (exception-based) |
| A5 one-operator centralized | Design | **WEAK → added** | Domain (arbitration tiers) hinted; **added challenge:** peer/jury verification (other Jumpers confirm) — Absence-redesign |

All five central assumptions now carry an explicit challenge → **audit does not fire an override; it STRENGTHENS the answer.** The inherited frame (real-money / custodial / manual / one-operator) is the recommended *launch* form; the challenges become the **"even simpler" alternatives the user asked for** (points-only pilot; Telegram Stars; peer-to-peer direct; peer verification). No infinite loop; one pass sufficient.

---

## Phase 3 — Test (survivors + dispositions)

| # | Candidate | Novelty | Scrutiny survival | Fertile | Actionable | Mech-indep | Disposition |
|---|---|---|---|---|---|---|---|
| **E1** | **`SETTLEMENT_BACKEND = off\|points\|ton\|usdt` selector** (settlement as a pluggable backend, mirroring the clarifier's `off\|mock\|real`) | HIGH | survives — the project already proves the mock-first/keyless pattern works | HIGH | HIGH (a config + an interface) | domain-transfer + absence + reuse-existing-pattern | **ACTIONABLE** |
| **E5** | **Points-only / no-money pilot first** (launch the whole loop with zero money) | HIGH | survives — proves task→proof→verify at zero financial/regulatory risk | HIGH | HIGH (= E1 on the `points` backend) | inversion + lens + constraint-remove (3 converge) | **ACTIONABLE** (converges with E1) |
| **E6** | **Operator cockpit** (merge C5 review + C7 admin into one surface) | MED | survives | MED | HIGH | combination | **ACTIONABLE** |
| **E2a** | **Pay to Telegram @username via @wallet** (collapse C1 wallet-link) | MED-HIGH | survives (TON @wallet supports username sends) | MED | HIGH | combination + domain | **ACTIONABLE** |
| **E3** | **Two-phase release / post-approval hold window** (cheap claw-back; fills the irreversible-payout gap) | MED-HIGH | survives (standard escrow safety) | HIGH | HIGH (a timer + a withdrawable-after state) | absence + domain | **ACTIONABLE** (fold into C3/C6) |
| **E8** | **Geo/category-bounded launch** (one task category, one region) | MED | survives (proven gig pattern) | MED | HIGH | domain | **ACTIONABLE** (launch-scoping) |
| **E2b** | **Telegram Stars as the rail** (Telegram custodies; dodge crypto) | HIGH | PARTIAL — Stars-for-work may violate Stars ToS | HIGH | blocked on ToS check | combination + domain | **DEFERRED** (revival: confirm Stars ToS permits paying for tasks) |
| **E4** | **Exception-based verification** (pay-fast, spot-check, penalize-on-audit) | HIGH | PARTIAL — crypto irreversibility ⇒ needs a stake/hold to claw back (couples to E3+C8) | HIGH | only with E3 | inversion | **DEFERRED** (revival: when review volume justifies trading gate-safety for speed; needs E3 first) |
| **E7** | **Peer-to-peer direct settlement** (platform certifies, Launcher pays directly — escapes custody) | HIGH | PARTIAL — non-payment risk (Launcher ghosts post-certification); needs Launcher-stake or non-platform escrow | HIGH | needs a stake mechanism | lens + inversion + constraint-remove | **RESEARCH FRONTIER** (the cleanest custody-escape; revival: if custodial regulatory burden bites, pair with Launcher-stake) |
| **E9** | **Peer/jury verification** (other Jumpers confirm completion, not one operator) | HIGH | PARTIAL — collusion risk; heavier than one operator at launch | HIGH | defer | absence (A5 challenge) | **RESEARCH FRONTIER** (the A5 escape; revival: when one-operator saturates) |

**RE-TEST trigger:** E1+E5 (settlement-as-backend) recast committed claim C10 ("rail+custody is a foundational build") and C3 ("settlement is the heaviest piece"). Re-tested: under E1, C3+C10 are NOT the heaviest launch work — the **`points`/`off` backend is trivial**, and the `ton` backend is deferred behind the flag. The decomposition's "balance FLAG (C3+C10 heaviest)" **dissolves** at launch: with E1, the heavy money pieces move behind a flag and the launch reduces to the loop + the cheap points backend. ✓ This is the inquiry's most important re-frame.

---

## Assembly Check — the emergent architecture

Combining the ACTIONABLE survivors produces an architecture none of the 10 concepts had alone:

> **"Minimal launch" is not "build a custodial payment system." It is "build the loop once, with settlement as a flag."**

- The loop (C2 fund → C4 store-proof → C5 review → C3 settle → C6 states) is built **once**, against a **`SETTLEMENT_BACKEND` selector (E1)** that mirrors the project's proven `off|mock|real` clarifier pattern.
- **Launch on `points` (E5)** — the whole task→proof→verify→reward loop runs with zero money, zero custody, zero regulatory surface. This is the true minimal launch: it proves the *product hypothesis* (do people post tasks, do Jumpers do them, does manual verification work?) before any financial risk.
- **Flip to `ton` when ready** — TON-native (pay to @username, E2a), **two-phase hold (E3)** for claw-back, **operator cockpit (E6)** for the manual half, **bounded + capped (E8 + constraint-add)** to keep custodial acceptable.
- The custody-escapes (**E7 peer-to-peer**, **E2b Stars**), **exception-based verify (E4)**, and **peer verification (E9)** are the named **deferred graduation/alternative paths** — the "even simpler / even later" scopes — not launch work.

**Emergent value:** this dissolves the sensemaking "real-money-minimal is a contradiction" tension AND the decomposition "C3+C10 heaviest" balance flag in one move — by making real money a *flag flip on a loop that already works*, exactly the mock-first discipline the project already runs. It is strictly simpler than the inherited 10-concept plan and directly answers the user's "smaller simpler scopes" ask at the architecture level, not just per concept.

---

## Telemetry

- Generators applied: **4 / 4** (Combination, Absence, Domain-Transfer, Extrapolation) · Framers applied: **3 / 3** (Lens, Constraint, Inversion)
- **Convergence: YES** — Inversion-contrarian + Lens + Constraint-REMOVE + Absence-redesign + Domain (4–5 mechanisms) converge on **settlement-as-a-pluggable-backend / launch-on-points** (E1+E5). High confidence.
- Survivors tested: **10 / 10** (6 ACTIONABLE, 2 DEFERRED, 2 RESEARCH-FRONTIER) · RE-TEST trigger fired (C3/C10 balance re-tested → dissolves under E1).
- Inherited Frame Audit: fired-and-satisfied (all 5 central assumptions challenged; no override; A5 challenge added).
- Failure modes observed: **none** — not premature-eval (generated before testing); not single-mechanism (7 applied); not early-frame-lock (kept generating past the operator-cockpit; the audit forced the custody-escapes); not innovation-without-grounding (all tested + grounded in the repo's actual patterns); not mechanism-exhaustion (rich survivors); not survival-bias (the uncomfortable custody-escapes E7/E2b/E9 were generated AND surfaced, not killed for being threatening).
- **Overall: PROCEED** — sufficient coverage, strong convergence (E1+E5), all survivors tested. The emergent **"loop-once, settlement-as-a-flag, launch-on-points"** architecture is the headline for Critique to pressure-test.
