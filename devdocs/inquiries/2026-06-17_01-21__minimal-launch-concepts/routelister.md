# Routelister — Minimal Launch Concepts (Route-Map)

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs). goal: "a lean, scoped minimal-launch build-backlog (~10 concepts, each with a smaller/simpler alternative) for Crowdjump's launch surface — weighted toward the unbuilt gaps (payments/escrow, verification), verification pinned to manual/human review, payments pinned to USDT + TON — preserving the open axes (real-money vs closed-beta; select-vs-invent-vs-rescope), serving ship-fast / minimize-build-risk / de-risk-money-exposure / planning-scaffold." Route-map → `routelister.md`; index → `_route.md` (fresh).

## Map Header

**Identities: 14 · High-priority: 5** · mode: root/project-space (breadth) · entry: fresh

## Route Index

| # | Direction | grain | kind | engagement | Priority |
|---|---|---|---|---|---|
| 1 | the settlement-backend selector (`off\|points\|ton\|usdt`) | project-space | teleological | DEVELOP | HIGH |
| 2 | the launch loop build (fund→prove→review→settle, once) | project-space | teleological | DEVELOP | HIGH |
| 3 | the operator console / admin surface | project-space | teleological | DEVELOP | HIGH |
| 4 | proof capture + storage + reviewer access | project-space | teleological | DEVELOP | HIGH |
| 5 | the launch-stance decision (real-money vs closed-beta vs play-money) | project-space | epistemic | DIAGNOSE | HIGH |
| 6 | TON rail integration (wallet / send / confirm / @username) | project-space | teleological | INVESTIGATE-FRONTIER | MED-HIGH |
| 7 | the trust + legal minimum (identity floor · payout-approval · platform ToS) | project-space | teleological | DEVELOP | MED |
| 8 | the two-phase hold / claw-back window | project-space | teleological | DEVELOP | MED |
| 9 | validate the quarantined external crypto claims | project-space | epistemic | TEST | MED |
| 10 | the payments component, as its own scoped BOM | project-space | teleological | PURSUE-SEED | MED |
| 11 | the fee / commission + gas-owner model | project-space | epistemic | REFINE | LOW-MED |
| 12 | the custody-escape frontier (peer-to-peer · Stars · regulatory-expiry) | project-space | teleological | INVESTIGATE-FRONTIER | LOW-MED |
| 13 | the verification graduation path (exception-based · peer/jury · AI) | project-space | teleological | INVESTIGATE-FRONTIER | LOW |
| 14 | points-vs-money product strategy (stay non-crypto?) | project-space | epistemic | REFRAME | LOW |

## Route Records

**1. The settlement-backend selector** — Goal: ship-fast + minimize-build-risk · project-space · teleological · DEVELOP
Movement: build `SETTLEMENT_BACKEND = off | points | ton | usdt` as a pluggable backend (interface + selector), exactly mirroring the repo's proven `CLARIFIER_BACKEND = off | mock | real`; launch on `points`/`off`, flip to `ton` behind the flag.
WHY: critique's ranked-#1 SURVIVOR; it dissolves the real-money-minimal tension and the C3+C10 "heaviest" flag by making real money a flag-flip on a working loop; validated against the in-repo clarifier pattern.
Priority: HIGH · Confidence: HIGH · Guidance: compact — reuse the clarifier backend's exact shape (lazy-import, keyless CI, mock-first) (bc the project already runs this pattern).
  Meaning-gaps:
    - the `points` ledger's exact schema (reuse the `Payment` table vs a new ledger) — mid — constrains C2/C3
    - what "verified-but-on-points" settles to (a reputation credit? a redeemable balance?) — mid — shapes the product

**2. The launch loop build** — project-space · teleological · DEVELOP
Movement: implement the end-to-end loop ONCE — C2 funding + C4 proof-store + C5 review + C3 settlement + C6 lifecycle-states — against the selector (route 1); the 10 decomposition concepts are this identity's manifestation-list.
WHY: the loop IS the product; closing it (fund→prove→review→settle) is the goal's correctness core (D1).
Priority: HIGH · Confidence: HIGH · Guidance: compact — critical path C10→C2→C5→C3 (decomposition); build against `points` first so the whole loop runs money-free.
  Meaning-gaps:
    - the C2↔C3 shared escrow-balance idempotency (double-release guard) — high — money-safety; wrong = lost/double funds
    - the lifecycle state set + transition guards (extend the Jump enum vs new) — mid — threads every concept

**3. The operator console / admin surface** — project-space · teleological · DEVELOP
Movement: build the operator role (generalize `OPERATOR_USER_IDS`) + one surface hosting fund-confirm / review / payout / refund (E6 cockpit = merge C5+C7).
WHY: everything is manual at launch → the operator surface is the home of the manual half (verification + settlement); critique SURVIVE.
Priority: HIGH · Confidence: HIGH · Guidance: compact — keep the verdict logic (C5) separable so AI-verify can later replace the human at that seam (critique caveat).

**4. Proof capture + storage + reviewer access** — project-space · teleological · DEVELOP
Movement: persist the uploaded recording (today it's dropped) + a snapshot of the clarifier's expected-outcome slots; expose both to the reviewer (C4 + C-PROOF-ACCESS).
WHY: **user-named** ("we'd need a way to access video recordings and task data"); manual verification is impossible without it.
Priority: HIGH · Confidence: HIGH · Guidance: compact — lean alt = forward to a private Telegram channel (no object store) (bc storage infra is deferrable).
  Meaning-gaps:
    - storage target (object store vs disk vs Telegram channel) — mid — retention/compliance later
    - retention TTL + PII posture on recordings — mid — legal surface

**5. The launch-stance decision** — project-space · epistemic · DIAGNOSE
Movement: resolve the open axis — real-money-public vs closed/invite beta vs play-money pilot — which sets how heavy the trust/legal concepts (routes 7) must be.
WHY: the inquiry's #1 preserved-open axis (sensemaking Ambiguity 1, held LOW-MED); it gates mandatory-vs-light on identity/ToS/payout-approval; a user decision.
Priority: HIGH · Confidence: MED · Guidance: compact — the recommended baseline is *controlled* (invite/capped real money, one operator); present the heavier public-money additions as the alternative (bc the user didn't commit to a stance).

**6. TON rail integration** — project-space · teleological · INVESTIGATE-FRONTIER
Movement: integrate TON — custodial hot-wallet, send/confirm primitives, deposit-comment reconciliation, pay-to-@username (C10 + E2a); USDT (ideally USDT-on-TON) as the named fast-follow.
WHY: the real-money enabler behind the flag (route 1); TON-first is structurally simplest for a Telegram app (native wallet UX + memo reconciliation).
Priority: MED-HIGH · Confidence: MED · Guidance: compact — gated on route 9 (the @wallet/username claim is quarantined) and route 5 (only needed when the flag flips to `ton`).
  Meaning-gaps:
    - @wallet username-send actual behavior (frictionless vs claim-required) — high — quarantined; wrong = no payout path
    - custodial key-custody + signing model — high — money-safety / theft surface

**7. The trust + legal minimum** — project-space · teleological · DEVELOP
Movement: identity floor (phone-verified + ToS-accepted to transact) + operator payout-approval (C8) + a platform ToS covering custodial funds/refunds (C9).
WHY: any real money forces a trust/legal floor (sensemaking KI6); the weight is set by route 5.
Priority: MED · Confidence: MED · Guidance: compact — lean alt = operator approves 100% of payouts manually (no threshold logic).

**8. The two-phase hold / claw-back window** — project-space · teleological · DEVELOP
Movement: hold approved funds N days before the Jumper can withdraw (E3), giving a cheap claw-back for the irreversible-crypto-payout gap the 10 lacked.
WHY: critique SURVIVE on money-safety (D3); fills the no-post-payout-remedy absence.
Priority: MED · Confidence: HIGH · Guidance: compact — fold into C3/C6; tune N small to limit Jumper-payout latency.

**9. Validate the quarantined external crypto claims** — project-space · epistemic · TEST
Movement: verify TON @wallet username-send behavior + Telegram Stars ToS (does it permit paying humans for tasks + user cash-out?) against the actual platforms.
WHY: critique quarantined both (external, unverified in-session); routes 6 and 12 depend on the answers.
Priority: MED · Confidence: HIGH · Guidance: none.

**10. The payments component, as its own scoped BOM** — project-space · teleological · PURSUE-SEED
Movement: spin the money half (routes 1/6/7/8) into its own scoped BOM + finding, mirroring the clarifier-component-BOM pattern the project already executes against.
WHY: the money half is large enough to deserve the same work-order discipline (backbone/clarifier BOMs); the project has a proven template.
Priority: MED · Confidence: MED · Guidance: compact — mock-first (`points`/`off` backend) keeps it shippable + testable with no API key (bc that's how the clarifier BOM stayed CI-green).

**11. The fee / commission + gas-owner model** — project-space · epistemic · REFINE
Movement: define the commission %, min task size, and who absorbs network/gas fees (C-FEE + the gas-owner absence innovation found).
WHY: a small but load-bearing money parameter; unspecified gas-ownership is a real correctness gap at payout.
Priority: LOW-MED · Confidence: MED · Guidance: none.

**12. The custody-escape frontier** — project-space · teleological · INVESTIGATE-FRONTIER
Movement: the deferred custody-escapes — peer-to-peer direct (needs Launcher-stake to close the non-payment hole), Telegram Stars (Telegram custodies), and the regulatory-expiry question (when does custodial money-handling become a licensing burden).
WHY: critique parked these as boundary candidates with revival triggers; the regulatory-expiry extrapolation may make them mandatory, not optional.
Priority: LOW-MED · Confidence: LOW · Guidance: compact — gate: route 9 (Stars ToS) + a stake mechanism (bc P2P's non-payment hole is fatal without it).

**13. The verification graduation path** — project-space · teleological · INVESTIGATE-FRONTIER
Movement: the post-manual verification options — exception-based (pay-fast + spot-check, needs the hold/stake), peer/jury, then the deferred AI screen-recording pipeline.
WHY: manual review has a hard tasks/day-per-operator ceiling (innovation extrapolation); these are the named graduations when it saturates.
Priority: LOW · Confidence: LOW · Guidance: compact — gate: the manual operator saturating (bc one operator wins at low launch volume).

**14. Points-vs-money product strategy** — project-space · epistemic · REFRAME
Movement: the unexplored region critique flagged — should the platform stay points-only / non-crypto indefinitely (a different product), rather than flipping to money at all?
WHY: a genuine strategic fork the inquiry bounded out (the user asked about money rails); worth an explicit product decision before route 6 is built.
Priority: LOW · Confidence: LOW · Guidance: none.

## Excluded

- **Write the finding / CONCLUDE the inquiry** — control-flow / disposition, not a concept-direction (NOT-list, §1.3).
- **Pick which concept to build first** — a selection/disposition decision; routelisting enumerates, it doesn't choose.
- **The already-built components** (backbone, matching, notifications, phone-verify, clarifier, rate-caps) — engaging them advances nothing toward the launch-*gap* goal; they are the substrate the routes attach to, not directions.
- **Re-open the clarifier / catalog / ToS-matrix** — out of this territory; the inquiry consumes them as given, doesn't re-litigate them.
- **The escrow `Payment` table itself** — already exists (backbone); it's consumed by routes 1/2/8, not a direction of its own.

## Telemetry

- mode: root/project-space · entry: fresh
- identities: 14 · teleological 9 / epistemic 5 · high-priority 5
- individuations: 18 candidate-directions → 14 (kept lean-to-split: settlement-selector vs loop-build [distinct: the flag-architecture vs the loop content]; trust-legal vs launch-stance [the build vs the decision that sizes it]; custody-escape vs verification-graduation [money-side vs verify-side frontiers]); merged the 10 decomposition concepts into route 2 as manifestations (avoiding manifestation-dump / wrong-grain); 4 routed to Excluded
- uncertain individuations: 1 (route 10 "payments BOM" borders PURSUE-SEED vs a control-flow "spin up an inquiry" — kept as a concept-direction: the payments *component* is the concept, the BOM is how it's engaged)
- convergence: 2 sweep cycles; second yielded no new identities · frontier flags: none (territory compact — 7 artifacts)
- failure modes checked: LAYER 1 (Over-merge, Under-coverage, Wrong-grain, Goal-loss, Type-misassignment, Index-drift) + LAYER 2 (Selection-creep, Process-coupling, Description-collapse, Manifestation-dump) — none fired; the 10 concepts merged to identity-grain (anti-Wrong-grain); CONCLUDE + first-build-pick routed to Excluded (anti-Selection-creep / anti-Process-coupling)
- **Self-assessment: PROCEED**
