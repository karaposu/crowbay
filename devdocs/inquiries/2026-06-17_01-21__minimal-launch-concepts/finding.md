---
status: active
model: claude-opus-4-8[1m]
effort: max
---
# Finding: Minimal Launch Concepts

## Question

From `_branch.md`: **What are the ~10 concepts to implement for a minimal launch of Crowdjump** — the peer-to-peer marketplace where task posters ("Launchers") pay verified humans ("Jumpers") in crypto to perform digital tasks, with completion proven by a screen recording? Three constraints were pinned by the user:

- **Verification can be human-made** — a person manually reviews the recordings and task data, but "we'd need a way to access video recordings and task data and check manually." (So the automated AI-verification pipeline is out for launch.)
- **Payments via USDT + TON** — the Telegram-native coin (TON, formerly "Gram") and the USDT stablecoin are the rails; "maybe TON is better."
- **For the other concepts, give smaller/simpler-scope alternatives** — each concept should come with a leaner fallback.

The goal: a lean, scoped build-backlog (~10 concepts, each with a simpler alternative) for Crowdjump's launch surface, weighted toward the unbuilt gaps (payments/escrow and verification), serving four motivations — ship fast, minimize build risk, de-risk money/legal exposure, and act as a planning scaffold. Two axes were deliberately left open: whether "launch" means real-money-public or a closed beta, and whether the 10 should be selected from the existing roadmap or invented fresh.

**Project context the answer rests on:** Crowdjump already has a working backbone (accounts, tasks, the "jump" = a Jumper taking a task), matching/notifications, phone verification, and a "clarifier" (an AI that turns a messy task description into a clean approved draft). What does **not** exist yet: anything that moves money (payments, escrow) and anything that stores or checks the proof recording. The launch question is really about those two unbuilt halves.

## Finding Summary

- **The answer is ~10 concepts AND a simpler-than-asked way to sequence them.** The ~10 are the thinnest end-to-end loop a marketplace needs; the sequencing insight (below) is what makes the launch genuinely minimal.

- **Minimal launch = the thinnest end-to-end loop, run with humans in the verification and settlement seat.** Four unbuilt stages close the loop: **fund** the task → **store** the proof → **manually review** it → **settle** (pay the Jumper or refund the Launcher). Everything else is either already built or deferrable.

- **The headline insight: build the loop ONCE, with settlement as a flag.** Instead of building a crypto payment system first, make settlement a pluggable backend — `SETTLEMENT_BACKEND = off | points | ton | usdt` — copying the exact pattern Crowdjump already uses for its clarifier (`CLARIFIER_BACKEND = off | mock | real`, which ships mock-first with no API key). You launch the whole loop on **points** (no money, no custody, no legal exposure), prove that people post tasks and Jumpers do them, then **flip the flag to TON** when ready. This dissolves the core tension (a "minimal" launch that handles real money is not actually minimal) by making real money a one-line change on a loop that already works.

- **Verification is manual, but "manual" is not free — it is a small cluster.** The user's own requirement ("access to recordings and task data") means manual review needs three things built: the recording is **stored**, an **operator console** shows it next to the task's expected outcome, and an approve/reject **verdict triggers settlement**. The human supplies the judgment; the substrate must be built.

- **Custody is custodial, not a smart contract — for a structural reason.** Manual verification means a trusted human decides when funds release. A blockchain escrow contract still needs that human to tell it "approved," so the contract adds weeks of work without removing the trust relationship. At launch, the platform holds a hot wallet and the operator releases funds; smart-contract escrow is deferred.

- **TON before USDT, for concrete reasons.** Crowdjump is a Telegram app, and TON is Telegram-native: an in-app wallet (you can pay a Telegram username directly), and a transfer "comment" field that lets a deposit say which task it funds. USDT-on-TRON has no comment field (harder to match deposits to tasks). So TON ships first; USDT — ideally USDT-on-TON — is the fast-follow.

- **The ~10 concepts, clustered.** Money: (1) wallet linkage · (2) task funding + escrow-hold · (3) settlement (payout+fee or refund) · (4) the TON rail itself. Proof+verify: (5) proof capture+storage · (6) the operator review console. Spine: (7) the task lifecycle state machine + money notifications. Trust/legal: (8) identity floor + payout-approval · (9) platform terms of service · (10) a two-phase hold (a claw-back window for irreversible crypto payouts).

- **Each concept ships in a lean form with a named graduation trigger** — the user's "smaller simpler scope" ask, satisfied per-concept (e.g., reviewer = an admin screen, or even a private Telegram channel; payout = pay-to-username, or even paste-an-address) AND at the architecture level (launch on points).

- **One genuine user decision remains open: the launch stance.** Real-money-public needs heavier identity/legal controls than a closed/invite beta or a points-only pilot. The recommendation is a *controlled* launch (real but capped/invite, one operator) — but this is presented, not forced, because the user did not commit to it.

## Finding

Crowdjump can already take a task from a Launcher, clean it up with its AI clarifier, and show it to matching Jumpers. What it cannot yet do is the second half of a marketplace: take the Launcher's money, let a Jumper prove they did the work, check that proof, and pay out. This inquiry asked what the ~10 things are that close that gap for a minimal launch — given that the user wants the checking done by humans and the money moved over USDT/TON, with simpler fallbacks for everything.

### 1. The reframe that makes "minimal" real

The literal reading of the question is "list 10 features to build." The load-bearing insight is structural, not a list: **a minimal launch is the thinnest path that closes the loop** — fund → perform-and-record → store-proof → review → settle (pay or refund) → notify. Of those stages, three are already built (posting, matching, notifying) and four are not (fund, store, review, settle). So the 10 concepts are not a wishlist; they are exactly the pieces that close those four stages plus the trust/legal floor that handling money forces.

The user's two pins — manual verification and simple crypto — are not two unrelated preferences. They are the same move applied twice: **defer the two hardest, riskiest subsystems** (automated AI verification, and automated/smart-contract escrow) to cheap human/custodial equivalents that can be built in days. Naming that shared principle is what lets every one of the 10 concepts be offered in a lean "launch form" plus a "graduation trigger" — the condition under which the lean form is replaced by the heavier one.

### 2. The headline: settlement as a flag, launch on points

The single most useful output of this inquiry is not in the 10-concept list — it sits on top of it. Crowdjump already has a proven pattern for "a subsystem we can run in a fake mode now and a real mode later": the clarifier's backend selector (`CLARIFIER_BACKEND = off | mock | real`), which let the whole clarifier ship and demo with a deterministic mock and zero API keys, keeping continuous integration green.

Apply that exact pattern to money: **`SETTLEMENT_BACKEND = off | points | ton | usdt`.** The loop (fund → store → review → settle) is built **once**, against this selector. You launch on `points` — the Launcher "funds" with points, the Jumper "gets paid" in points — which runs the entire product end-to-end with **zero money, zero custody, zero regulatory surface.** That proves the actual product hypothesis (do people post tasks? do Jumpers complete them? does manual review work?) before any financial risk. When you're ready, you flip the flag to `ton` and the same loop now moves real value.

This is why it matters: a "minimal launch that handles real money" is close to a contradiction — handling strangers' money safely is the opposite of minimal. The flag dissolves the contradiction by **sequencing** rather than cutting: prove the cheap half first, turn on the expensive half with a config change. It also happens to be strictly simpler than building a payment system first, and it reuses a pattern the team has already shipped.

A caveat carried from the critique: launching on points proves the *product*, not the *money*. Real money brings fraud, disputes, and irreversibility that points do not. So the `ton` backend must be built alongside (not after) points, and the money-specific safeguards (the two-phase hold, the identity floor, the caps) apply when the flag is `ton`. Points is the safer first step, not a destination — and the architecture also supports launching directly on TON if the user prefers to skip the points stage.

### 3. The ~10 concepts (each: launch form · simpler alternative · graduation trigger)

**Money half**

1. **Wallet linkage** — capture where a Jumper (and a Launcher, for refunds) receives crypto. *Launch:* link an in-Telegram TON wallet. *Simpler:* the Jumper pastes an address at payout time (nothing stored). *Graduates:* when paste-friction or wrong-address sends recur.

2. **Task funding + escrow-hold** — the Launcher's budget is held against a specific task. *Launch:* platform hot-wallet; the TON transfer "comment" carries the task id so the deposit is matched automatically. *Simpler:* the operator confirms each deposit by hand. *Graduates:* when deposit volume outgrows manual/comment matching.

3. **Settlement (payout + fee, or refund)** — on a "verified" verdict the Jumper is paid the budget minus commission; on "rejected"/expiry the Launcher is refunded. *Launch:* the operator clicks pay/refund; the platform signs the send. *Simpler:* the operator sends from a wallet app and marks it settled. *Graduates:* automatic release on verdict when trust/volume warrants. **This is the piece where money-safety concentrates** (no double-release; idempotent on the held balance).

4. **The TON rail** — the custodial hot-wallet, the send/confirm primitives, the deposit-comment reconciliation, and pay-to-Telegram-username. *Launch:* TON native. *Simpler:* TON only, operator sends manually. *Graduates:* add USDT (ideally USDT-on-TON) when stable-value demand appears; add contract escrow when liability/volume bites.

**Proof + verification half**

5. **Proof capture + storage** — persist the uploaded recording (today it is dropped) plus a snapshot of the task's expected outcome (the clarifier's cleaned-up task slots). *Launch:* store the file plus the snapshot, linked to the jump. *Simpler:* forward the recording to a private Telegram channel (no storage system). *Graduates:* managed object storage when volume/compliance needs it.

6. **The operator review console** — a human views the recording next to the expected outcome and approves or rejects; the verdict triggers settlement. This is the "manual verification" the user asked for, plus the access the user said it needs. *Launch:* one admin screen merging the review queue and the fund-confirm/payout/refund actions (one "operator cockpit"). *Simpler:* operator runs `verify`/`reject` commands in a Telegram channel. *Graduates:* AI pre-screen, then the deferred AI verification pipeline. *(Keep the verdict logic separable so AI can later replace the human at exactly that seam without touching the rest.)*

**Spine**

7. **Task lifecycle state machine + money notifications** — the shared states (`funded → submitted → under_review → verified|rejected → paid|refunded`) that thread the loop, each transition notifying the right person. *Launch:* extend the existing jump-status machine; reuse the existing notifier. *Simpler:* a minimal status field plus a few hardcoded notifications. *Graduates:* a formal state-machine service when states multiply.

**Trust · legal**

8. **Identity floor + payout-approval** — who may move money, and what stops a bad payout. *Launch:* must be phone-verified (already built) and have accepted the terms; the operator approves payouts above a threshold; the signing key's custody is documented. *Simpler:* the operator approves 100% of payouts by hand. *Graduates:* identity tiers / multisig / risk scoring when fraud or volume appears.

9. **Platform terms of service** — the money-handling, refund, and custody terms, accepted at signup, distinct from the task-content policy that already exists. *Launch:* a terms document plus an acceptance flag plus a custodial-funds + crypto-risk disclosure before funding. *Simpler:* a terms link with implicit acceptance at first deposit. *Graduates:* counsel-reviewed, per-jurisdiction terms as exposure grows.

10. **Two-phase hold (claw-back window)** — approved funds are withdrawable only after a short hold, giving a cheap remedy for the fact that crypto payouts cannot be reversed. *Launch:* an N-day hold before withdrawal. *Simpler:* a very short hold. *Graduates:* a fuller dispute system when contested cases appear. *(This fills a real gap: the rest of the 10 have no remedy once a payout is sent.)*

These map cleanly onto the marketplace lifecycle: 1–4 move money in and out, 5–6 capture and check the proof, 7 threads the states, 8–10 are the floor that real money forces. Already-built components (accounts, tasks, jumps, matching, notifications, phone verification, the clarifier) are the substrate these attach to — not re-listed because they aren't "to implement."

### 4. The decisions inside the answer

Three load-bearing decisions were made on structural grounds, and one was deliberately left to the user.

- **Custodial, not contract escrow** — because manual verification already requires a trusted human to authorize release, a smart-contract escrow does not remove the trust, it just adds contract-engineering on top. Custodial + operator-release ships in days.
- **TON-first** — because Crowdjump is a Telegram app and TON is Telegram-native (in-app wallet, pay-to-username, and a transfer comment field that solves "which task did this deposit fund?"). USDT-on-TRON lacks the comment field. USDT is the fast-follow, ideally as USDT-on-TON.
- **~10 grouped, not a flat list** — the loop's lifecycle gives non-arbitrary concept boundaries (funding is one concept, not four).
- **Left open — the launch stance.** Real-money-public requires heavier identity and legal controls than a closed/invite beta or a points-only pilot. The recommendation is a *controlled* launch (real value, capped/invite audience, one operator), but the user did not commit, so the heavier-public additions are presented as the alternative.

### 5. The simpler alternatives, at two levels

The user asked for "smaller simpler scope" alternatives. The answer delivers them twice: **per concept** (each of the 10 has a lean fallback above) and **at the architecture level** (launch on `points`, which is simpler than building any payment system at all). Beyond those, four genuinely-simpler escapes were found but deferred because each has an open risk: paying via Telegram Stars (Telegram would custody the money — but Stars' terms may forbid paying people for work), peer-to-peer direct payment (escapes custody — but the Launcher could refuse to pay after the work is certified), exception-based verification (pay fast, audit later — but crypto is irreversible so there's nothing to claw back without a stake), and peer/jury verification (scales past one operator — but invites collusion at small scale). These are the named graduation paths, not launch work.

## Next Actions

### MUST
- **What:** Decide the launch stance — real-money-public vs controlled (capped/invite) vs points-only pilot — since it sets how heavy concepts 8 (identity floor + payout-approval) and 9 (platform terms) must be.
  **Who:** the user (a product/risk call, not a build task).
  **Gate:** before concept 4 (the TON rail) is built — i.e., before any real money can move.
  **Why:** it is the one open axis the inquiry preserved; it changes the mandatory-vs-light weight of the trust/legal concepts.

- **What:** Build the loop once against a `SETTLEMENT_BACKEND = off | points | ton | usdt` selector, launching on `points` (the headline architecture).
  **Who:** AI/build session, reusing the clarifier's backend-selector pattern.
  **Gate:** at implementation start (it is the spine every money concept hangs off).
  **Why:** dissolves the real-money-minimal tension; lets the whole loop ship and be tested with no money and no API key, exactly as the clarifier did.

### COULD
- **What:** Spin the money half (concepts 1–4, 8, 10) into its own scoped build-of-materials document plus an inquiry, mirroring the existing clarifier-component build-of-materials at `devdocs/scoped/be/clarifier/bom.md`.
  **Who:** AI/build session.
  **Gate:** after the launch stance is decided.
  **Why:** the money half is large enough to deserve the same work-order discipline the backbone and clarifier components used.
  **Depends-on:** MUST item "decide the launch stance". GATED — the BOM's identity/legal scope depends on the stance.

- **What:** Validate the two quarantined external claims — that TON's in-app wallet can pay a Telegram username frictionlessly, and whether Telegram Stars' terms permit paying people for tasks.
  **Who:** AI/build session (external platform check).
  **Gate:** before relying on pay-to-username (concept 4) or considering Stars (a deferred escape).
  **Why:** the critique could not verify these in-session; concept 4's payout path and the Stars escape both hinge on them.

### DEFERRED
- **What:** Smart-contract (non-custodial) escrow. **Gate:** when custodial money-handling becomes a licensing burden, or a trustlessness requirement appears. **Why if revived:** removes platform custody/liability.
- **What:** The AI screen-recording verification pipeline. **Gate:** when one operator's manual-review throughput saturates (a measurable tasks/day-per-operator ceiling). **Why:** restores scale once manual review is the bottleneck.
- **What:** USDT support (ideally USDT-on-TON). **Gate:** when users demand stable-value payouts. **Why:** stablecoin value with TON's wallet/comment advantages.
- **What:** The custody-escape options (Telegram Stars; peer-to-peer with a Launcher stake) and exception-based or peer/jury verification. **Gate:** when their open risk is closed (Stars terms confirmed; a stake mechanism exists; or operator review saturates). **Why:** simpler/cheaper money and verification once their specific hole is plugged.

## Reasoning

**Why "build the loop once, settlement as a flag" survived as the answer.** The critique pitted it against the straightforward "build the 10 concepts including a real custodial payment system first." The prosecution was real: launching on points isn't a money launch, and proving the loop on points gives false confidence about the hard part (money brings fraud and irreversibility that points don't). But the defense held on structural grounds — the selector is the project's own proven pattern (near-zero new risk), it sequences the product hypothesis before the financial one (the right order for an MVP), and it doesn't skip money, it flips a flag. The objection refined the answer (build the `ton` backend alongside points; carry the money-safeguards on the `ton` path) rather than killing it. The straightforward 10-concept plan was not wrong — it was *subsumed*: it is the same 10 concepts with settlement behind a flag.

**Why custodial beat smart-contract escrow (a clean structural kill of the "more correct" option).** Smart-contract escrow looks more correct (trustless, no platform liability). It was killed for launch because manual verification means a human must authorize release, and a contract still needs that human's "approved" signal — so the contract keeps the trust relationship and adds weeks of audited contract code on top. The seed preserved: contract escrow becomes worth it when the trust *can* be removed (automated verification) or when custody liability forces it.

**Why the simpler escapes were deferred, not adopted.** Telegram Stars would dodge custody entirely, but Stars' terms likely forbid paying people for work — an unverified, probably-adverse legal reading, so it can't be a launch dependency. Peer-to-peer direct payment escapes custody but reopens a worse hole (the Launcher can refuse to pay after the work is certified) unless paired with a Launcher stake — which reintroduces custody. Exception-based verification (pay first, audit later) has nothing to claw back from once crypto is sent. Each is a real future simplification gated on a specific risk being closed; none is launch-ready.

**Why the launch stance was left open rather than decided.** A single operator manually reviewing recordings and releasing custodial funds cannot scale past a small, controllable user set, and holding strangers' funds is a regulated activity — so the coherent reading of the user's constraints is a *controlled* launch. But the user named USDT/TON as real rails and never said "closed beta," so committing the inquiry to a stance would over-reach. It is surfaced as the one MUST decision.

## Open Questions

### Blocked
- The exact identity/legal weight of concepts 8 (identity floor) and 9 (platform terms) is blocked on the launch-stance decision (the MUST above).
- Concept 4's pay-to-username path and the Telegram Stars escape are blocked on the external validation (the COULD above).

### Research Frontiers
- **Should Crowdjump stay points-only / non-crypto indefinitely?** The critique flagged this as an unexplored region — a points-only task board is a different (and far simpler) product than a crypto marketplace. The inquiry was scoped to money rails by the user, so this product-strategy fork was bounded out, but it is worth an explicit decision before the `ton` backend is built.
- The decentralized-verification direction (peer/jury) as the eventual answer to the one-operator throughput ceiling.

### Refinement Triggers
- If manual review saturates one operator (a measurable tasks/day ceiling), the verification-graduation routes (exception-based, then AI) re-open.
- If custodial money-handling draws regulatory/licensing attention, the custody-escape routes (contract escrow, Stars, peer-to-peer) move from "optional graduation" to "mandatory."

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
what are 10 concepts we should implement for minimal launch?

validation can be human made , we would need a way to access video recordings and task data and check manually still tho

usdt transfer and also toncoin (telegram coin ) are  good options. maybe toncoin also known as gram with new name is better maybe?

and for other concepts try to come up alternatives with smaller simpler scopes

list them
```

</details>
