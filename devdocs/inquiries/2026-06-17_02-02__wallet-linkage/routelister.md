# Routelister — Wallet Linkage (Route-Map)

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_02-02__wallet-linkage/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs). goal: "a deep design spec of the wallet-linkage concept (where a Jumper, and a Launcher for refunds, receives crypto) within the settled public-real-money / `off|points|real_crypto` / custodial / TON-first / two-phase-hold frame — the data model, the link/validate/edit flows on bot+web, the mechanism (TON Connect / @username vs paste vs both), and the edge cases — serving ship-readiness / money-safety / conversion / de-risk-hidden-complexity." Route-map → `routelister.md`; index → `_route.md` (fresh).

## Map Header

**Identities: 12 · High-priority: 3** · mode: root/project-space (breadth) · entry: fresh

## Route Index

| # | Direction | grain | kind | engagement | Priority |
|---|---|---|---|---|---|
| 1 | the derived-balance ledger view | project-space | teleological | DEVELOP | HIGH |
| 2 | the one-tap cash-out to @username (the default mechanism + orchestration) | project-space | teleological | DEVELOP | HIGH |
| 3 | validate the @wallet behavior (the load-bearing external fact) | project-space | epistemic | TEST | HIGH |
| 4 | the threshold / dormancy auto-sweep | project-space | teleological | DEVELOP | MED |
| 5 | the paste-external self-custody escape + hedge (incl. new-address-hold) | project-space | teleological | DEVELOP | MED |
| 6 | refund-to-funding-sender derivation | project-space | teleological | DEVELOP | MED |
| 7 | the data model + migration | project-space | teleological | DEVELOP | MED |
| 8 | the two-client cash-out UI (bot + web) | project-space | teleological | DEVELOP | MED |
| 9 | the destination/rail axis-separation guard | project-space | epistemic | CONSOLIDATE | LOW-MED |
| 10 | the gas / sweep-policy calibration | project-space | epistemic | REFINE | LOW-MED |
| 11 | the TON Connect graduation | project-space | teleological | INVESTIGATE-FRONTIER | LOW |
| 12 | the balance-as-product frontier | project-space | teleological | INVESTIGATE-FRONTIER | LOW |

## Route Records

**1. The derived-balance ledger view** — Goal: money-safety + ship · project-space · teleological · DEVELOP
Movement: model a Jumper's balance as a *derived view* of the existing `Payment` ledger — `balance = Σ credits − Σ sends` — with each send an idempotent ledger row (unique on a cash-out id); no mutable "debit."
WHY: critique SURVIVE; race-free + no debit-then-fail loss (the D1 money-safety core); reuses the built ledger.
Priority: HIGH · Confidence: HIGH · Guidance: compact — credits come from settlement (C3); this concept only adds the send-rows + the view (bc the credit side is C3's, the send side is wallet-linkage's).
  Meaning-gaps:
    - the held-vs-withdrawable split on the ledger (how the two-phase hold marks a credit not-yet-withdrawable) — high — money-safety; wrong = paying out held funds
    - whether "balance" is per-rail or aggregate (single-rail-per-task implies per-rail credits) — mid — affects the view

**2. The one-tap cash-out to @username** — project-space · teleological · DEVELOP
Movement: the default payout — a no-address tap ("send my balance to my Telegram") that resolves the destination to the user's @username and emits a send-instruction to the rail via @wallet; the (shrunk) withdrawal orchestration (withdrawable-compute → confirm → send → idempotent debit-row).
WHY: critique ranked-#1; eliminates the paste-error loss class for the default Jumper (no address typed); zero-friction conversion.
Priority: HIGH · Confidence: MED · Guidance: compact — the destination for the default IS the identity (no resolver); gated on route 3 (bc @wallet must actually pay a username) (bc critique quarantined it).
  Meaning-gaps:
    - receipt confirmation (how we know @wallet delivered, vs fire-and-forget) — high — money-safety; wrong = silent loss
    - the un-activated-recipient case (does it hold pending or bounce?) — high — couples to route 3

**3. Validate the @wallet behavior** — project-space · epistemic · TEST
Movement: confirm against the real platform — can @wallet programmatically pay a @username; does it deliver to a recipient who hasn't activated their wallet (hold/bounce); is there a receipt/confirmation signal.
WHY: the single external fact the whole default (routes 2, 4) rests on; critique's load-bearing quarantine (same @wallet quarantine as the launch finding, sharpened).
Priority: HIGH · Confidence: HIGH · Guidance: compact — until confirmed, route 5 (paste) is the only un-quarantined payout path (bc one external dependency can't strand all payouts).

**4. The threshold / dormancy auto-sweep** — project-space · teleological · DEVELOP
Movement: accumulate the balance and **sweep it out to @username** on a threshold (size/age) or dormancy — never per-payout (the gas fix) and **sweep-out, not seize** (the abandoned-balance answer).
WHY: critique's refinement of the headline (per-payout sweeps waste gas on frequent small amounts); also resolves the dormant-balance gap + keeps custody short (frame-fidelity).
Priority: MED · Confidence: MED · Guidance: compact — a scheduled job reading the held-vs-withdrawable view (route 1); the thresholds are route 10's knobs.

**5. The paste-external self-custody escape + hedge** — project-space · teleological · DEVELOP
Movement: a paste-a-TON-address path — validated (format · checksum · mainnet · non-bounceable `UQ` · jetton/exchange-memo warnings) + a **new-address-hold** (a never-seen address waits longer / operator ok); built even if hidden, as the @wallet-outage resilience hedge + the crypto-native escape.
WHY: critique SURVIVE — the D7 resilience design (one external dependency can't strand all payouts) + serves self-custody users.
Priority: MED · Confidence: MED · Guidance: compact — validation lives in this adapter, not route 2; ship hidden if @username-default, surface on demand.

**6. Refund-to-funding-sender derivation** — project-space · teleological · DEVELOP
Movement: a Launcher refund auto-derives its destination from the funding record's sender address (C2), with an operator override for non-controlled sources; reuses route 2/5's send path — no separate Launcher linkage.
WHY: sensemaking dissolved the Launcher side into this; avoids a whole second linkage flow.
Priority: MED · Confidence: MED · Guidance: none.

**7. The data model + migration** — project-space · teleological · DEVELOP
Movement: a `withdrawals`/cash-out table (user, amount, rail, destination-kind, status, timestamps); reuse `Payment` for balance; **@username needs no new field** (the Telegram id is on `User`); an optional stored external address (+ provenance) only if "remember my address" is offered; the cap is a config knob.
WHY: the persistence under routes 1/2/4/5; deliberately minimal (the @username default stores almost nothing).
Priority: MED · Confidence: HIGH · Guidance: compact — one migration; no wallet field for the default path (bc the identity is the destination).

**8. The two-client cash-out UI** — project-space · teleological · DEVELOP
Movement: a server-driven cash-out surface in the bot + web — show withdrawable balance, the one-tap @username cash-out, the confirm (exact target + amount), and the paste-escape; capability-flagged.
WHY: the user-facing half; server-driven keeps bot + web identical (the clarifier-card pattern).
Priority: MED · Confidence: MED · Guidance: compact — render-from-server only; reuse the clarifier's capability-flag + card-render pattern.

**9. The destination/rail axis-separation guard** — project-space · epistemic · CONSOLIDATE
Movement: hold the invariant — *where* (destination: @username / paste) and *which coin* (rail: TON / USDT-on-TON) are **separate axes**; the destination resolver and the rail registry must not merge.
WHY: the user explicitly corrected this exact conflation for settlement; innovation flagged it as a near-miss merge to kill; a design invariant that keeps both registries clean.
Priority: LOW-MED · Confidence: HIGH · Guidance: none.

**10. The gas / sweep-policy calibration** — project-space · epistemic · REFINE
Movement: decide the sweep threshold, the dormancy window, and who absorbs gas (deduct from payout vs platform) — config knobs to tune once real volume exists.
WHY: critique's gas catch; the numbers are calibration-gated (no real data yet), like the project's other numeric knobs.
Priority: LOW-MED · Confidence: MED · Guidance: compact — gate: real payout volume (bc the right threshold is data-driven).

**11. The TON Connect graduation** — project-space · teleological · INVESTIGATE-FRONTIER
Movement: add TON Connect (prefill + ownership proof) as the heavier link mechanism when paste-friction or wrong-address sends recur.
WHY: sensemaking deferred it; the named graduation of route 5.
Priority: LOW · Confidence: LOW · Guidance: compact — gate: observed paste-friction / wrong-sends (bc it's an upgrade, not a launch need).

**12. The balance-as-product frontier** — project-space · teleological · INVESTIGATE-FRONTIER
Movement: the bigger bet — the platform as the user's wallet (a fiat-like balance users hold and spend), crypto an implementation detail.
WHY: innovation/critique frontier; threshold-auto-sweep (route 4) is its launch-safe slice; the full bet adds custody liability (out of start-small scope).
Priority: LOW · Confidence: LOW · Guidance: compact — its own product-strategy inquiry; don't fold into this build (bc scope + custody liability).

## Excluded

- **Write the spec / CONCLUDE the inquiry** — control-flow / disposition, not a concept-direction (NOT-list).
- **Pick the launch mechanism** — already decided (@username-default + paste-hedge); a selection, not an enumeration.
- **The settlement (C3) / rail (C4) / funding (C2) / KYC (C8) concepts** — out of this territory; wallet linkage consumes the credit + emits a send-instruction to them, it doesn't build them.
- **The already-built `Payment` ledger / phone-verify / User model** — consumed by the routes (reused), not directions of their own.

## Telemetry

- mode: root/project-space · entry: fresh
- identities: 12 · teleological 8 / epistemic 4 · high-priority 3
- individuations: 16 candidate-directions → 12 (kept lean-to-split: derived-balance vs cash-out [the state vs the operation]; cash-out vs auto-sweep [user-tap vs scheduled-job]; paste-escape folds the new-address-hold in [a sub-control, not its own route]); 4 routed to Excluded
- uncertain individuations: 1 (route 4 auto-sweep borders route 2's cash-out — kept separate: a scheduled job vs a user action are distinct directions)
- convergence: 2 sweep cycles; second yielded no new identities · frontier flags: none (territory compact — 7 artifacts)
- failure modes checked: LAYER 1 (Over-merge, Under-coverage, Wrong-grain, Goal-loss, Type-misassignment, Index-drift) + LAYER 2 (Selection-creep, Process-coupling, Description-collapse, Manifestation-dump) — none fired; the 5 decomposition pieces individuated to design-directions (not dumped); CONCLUDE + mechanism-pick routed to Excluded (anti-Selection-creep / anti-Process-coupling)
- **Self-assessment: PROCEED**
