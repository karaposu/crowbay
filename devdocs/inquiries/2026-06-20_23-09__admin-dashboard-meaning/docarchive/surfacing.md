# Surfacing — Admin Dashboard (meaning layer)

## User Input

> Territory: `_branch.md` for this inquiry. DUAL case — (1) ARTIFACT: the existing codebase concepts the dashboard's MEANING must sit on / make visible (the money loop, operator gate, proof/attribute concepts, entity models, and the critical ABSENCES); (2) POSSIBILITY: the meaning-layer space of what the admin dashboard IS (candidate essences, operator-role, the coherence axis, the entity+action taxonomy at the meaning level, the manual-phase meaning, visibility-vs-control, the WHY motivations, and the meaning-GAPS a plain reading misses). MEANING-LAYER only (structural/process excluded). Center on: essence + operator-role + coherence position. Save surfacing.md.

- **Mode:** dual — `artifact` (existing code concepts) + `possibility` (meaning candidates). **Entry point:** signal-first (purpose given).
- **Purpose (bias source):** define what the Crowdjump admin dashboard IS at the meaning layer — its essence, the operator-role it names, and its coherence position — for the manual cold-start phase (≤250 tasks).

---

## WORKSPACE (the substantive product — surfaced items, relevance-tagged)

Relevance levels: **core** (directly defines the meaning) · **sub** (a component of the meaning) · **side** (adjacent/grounding) · **umbrella** (kept under uncertainty).

### Region A — ARTIFACT: what "operator" ALREADY means in code (grounding)

- **A1 · `OPERATOR_USER_IDS` as the operator primitive** — `core` / HIGH. The system already HAS an operator concept: a config list of user-ids that may perform privileged actions. The dashboard's meaning is the *surface* of this already-existing role, not a new role. The operator is currently a **scattered capability** (gated per-endpoint), not a unified seat.
- **A2 · operator-gated endpoints already shipped** — `core` / HIGH. `verification.operator_verify`/`operator_reject` (attribute extraction = R3), `tasks.rule_jump_verdict` (the proof verdict), `tasks.sweep_expired`, `wallet.faucet`. These ARE the manual operations the user names — they exist but are *headless* (API calls, no console). The dashboard's meaning is "give the scattered operator actions a single seat + the visibility to perform them."
- **A3 · the verdict trigger = the proof-approval the user wants** — `core` / HIGH. `services/verdict.py rule_jump(verified|rejected)` already IS "approving task proof videos." The operator rules a SUBMITTED jump → settle. So "approve proof videos" is a NAMED, BUILT concept the dashboard surfaces (the queue of SUBMITTED jumps awaiting a verdict).
- **A4 · attribute extraction = R3 operator write** — `sub` / HIGH. `verification.verify_user` (operator types extracted attributes) IS "extracting info from attribute proof videos." Built, headless. The dashboard surfaces the queue of attribute-proofs awaiting extraction.
- **A5 · the POINTS faucet + ledger balance** — `sub` / HIGH. `wallet.grant_points` + `ledger.balance` already give operator money-in + per-user balance reads. The dashboard surfaces these as "who has what."

### Region B — ARTIFACT: the money/entity concepts the dashboard makes visible

- **B1 · the derived-balance ledger (no stored balances)** — `core` / HIGH. Every balance is Σ(signed Payment rows). MEANING CONSEQUENCE: "how much a user made," "how busy," "wallet holdings" are all **derived queries**, not stored fields. The dashboard's visibility is a *projection over the ledger*, not a new datastore.
- **B2 · Payment type vocabulary** — `sub` / HIGH. DEPOSIT/WITHDRAWAL/ESCROW_HOLD/PAYOUT/COMMISSION/REFUND. The operator's money-world is exactly these six verbs. "How much a user made" = Σ(PAYOUT − COMMISSION); platform revenue = Σ(COMMISSION).
- **B3 · the entity spine: User / Task / Jump / Payment / Settlement** — `sub` / HIGH. The surfacable nouns. "Users + earnings + task-count" = User joined to Payment + Jump aggregates. "Disputes" has NO noun yet (see D1).
- **B4 · Jump lifecycle states** — `side` / MEDIUM. PENDING/ACTIVE/SUBMITTED/VERIFIED/REJECTED/FORFEITED. "Proofs awaiting verdict" = jumps in SUBMITTED. The operator's proof-queue is a state-filter.
- **B5 · "system busyness" as a derived liveness projection** — `sub` / MEDIUM. No metric exists; meaning = a derived count of in-flight tasks/jumps/pending-operator-actions. "Busy" = backlog of things needing the human.

### Region C — POSSIBILITY: candidate ESSENCES (what the dashboard IS)

- **C1 · Operator's control room** — `core` / HIGH. The single seat where the human performs every not-yet-automated function and sees what's needed to do so. (Subsumes the scattered A2 endpoints.)
- **C2 · Trust-&-safety console** — `core` / HIGH. Fraud-prevention + money-integrity; the operator's eyes + veto over the loop.
- **C3 · Observability surface** — `core` / HIGH. A live model of users/earnings/activity/busyness/wallets; seeing over acting.
- **C4 · Settlement / money-authority console** — `core` / HIGH. The trusted hand on payouts + dispute reversal; wallets as the accounting backbone.
- **C5 · Learning instrument** — `sub` / MEDIUM. The manual phase generates the automation spec; the dashboard makes the manual work observable so its patterns become requirements. (Directly serves the "till 250" framing.)
- **C6 · Unified operator-role model** — `core` / HIGH. A single concept ("the operator is the marketplace's manual trust+settlement+verification ENGINE during cold-start") from which the capability-set derives as facets. (The candidate answer to the coherence axis.)

### Region D — POSSIBILITY: the operator-role meaning + the coherence axis (CENTERED)

- **D-role · "the human IS the not-yet-built automation"** — `core` / HIGH. The deepest operator-role meaning: every dashboard action is a function the system will later automate (proof verdict → AI criterion; attribute extraction → OCR/face; payment approval → auto-release; dispute → policy engine). The operator is a *temporary stand-in for missing machines*. This reframes the dashboard as "the manual implementation of the automation backlog."
- **D-coherence · UNIFIED-ROLE vs CAPABILITY-BAG** — `core` / HIGH (the MQA joint axis). Is the dashboard one purpose (C6) from which proofs/payments/users/disputes/wallets derive as facets, OR a screen bolting together independent concerns? The meaning-layer answer must take a position; this is the inquiry's load-bearing decision.
- **D-spectrum · the four essences are not rivals but EMPHASES** — `sub` / MEDIUM. C1–C4 may be facets of C6 differing in what they foreground (control-room=do, T&S=protect, observability=see, money-authority=settle). Surfaced as candidate-unifiable, not yet resolved (resolution = sensemaking).

### Region E — POSSIBILITY: the manual-phase + visibility-vs-control meanings

- **E1 · "till 250 tasks" — scaffold vs permanent** — `core` / HIGH. Is the dashboard a THROWAWAY cold-start crutch (deprecated when automation lands) or the PERMANENT trust-&-safety console (automation reduces its load but never removes the human veto)? Meaning-defining — determines whether to invest in it as disposable or durable. (Asymmetric hint: T&S consoles rarely die; "250" may be when load drops, not when the seat closes.)
- **E2 · human-in-the-loop: deliberate trust-building vs cost-of-no-automation** — `sub` / MEDIUM. Two readings of WHY manual: (a) a virtue — a human gate IS the trust signal at launch; (b) a necessity — automation isn't built, the human is the stopgap. The essence tilts T&S (a) vs control-room/learning (b).
- **E3 · visibility-vs-control duality (SEE vs ACT)** — `core` / HIGH. The dashboard has two verbs: *perceive* (users/earnings/busyness/wallets/disputes) and *act* (approve/extract/refund). The coherence question recurs here: is SEEING in service of ACTING (control-room) or an end in itself (observability)? Most dashboard items are dual (you see a SUBMITTED jump → you act on it).

### Region F — POSSIBILITY: the entity+action TAXONOMY at the meaning level

- **F1 · the operator's perception-objects** — `sub` / HIGH. What the operator must SEE: users (+earnings +task-counts), proofs-awaiting-verdict, attribute-proofs-awaiting-extraction, payments-awaiting-approval, disputes-open(+refundable), system-busyness, system-wallet(s)/balances. (A *worklist + a state-of-the-world*, surfaced as two kinds: queues-of-pending-actions vs standing-totals.)
- **F2 · the operator's action-verbs** — `sub` / HIGH. approve(proof) · extract(attributes) · approve(payment) · refund(dispute) · view(everything). Each maps to a built or absent capability.
- **F3 · "multiple wallets" as a meaning question** — `core` / MEDIUM. What IS a system wallet, and why plural? Candidates surfaced (not resolved): per-coin wallets (POINTS vs TON vs USDT) · escrow-pool vs revenue(commission) vs operating-float · on-chain hot/cold split. MEANING-GAP: today there is NO wallet ENTITY at all (B1: balances are derived, commission is Σ(rows), no platform account). "System wallet" may mean a *named derived aggregate*, or it may demand a NEW first-class entity.

### Region G — POSSIBILITY: the meaning-GAPS a plain reading misses (CRITICAL)

- **G1 · "manually approve payments" ⟂ settlement already auto-moves on verdict** — `core` / HIGH. THE central tension. Today `rule_jump(verified)` settles immediately — the verdict IS the payment. So "separately approve payments" means one of: (a) the verdict and the money-release are the SAME act (no second gate — user is describing the verdict); (b) a SECOND gate (verdict ≠ release; operator approves payout separately — a two-step approve-then-pay the engine doesn't currently do); (c) batch payout-approval (verify many, release money in a reviewed batch). Meaning-defining — picks whether the dashboard adds a release-gate concept.
- **G2 · "give back the money on dispute" ⟂ no dispute model + settlement is one-way (no clawback)** — `core` / HIGH. Disputes have NO entity, NO path; settlement is forward-only (close_out refunds *undrawn* hold, but a COMPLETED payout to a Jumper has no reversal). "Give the money back" demands a NEW meaning: a dispute object + a clawback/reversal concept the ledger doesn't have. (Reversing a paid PAYOUT = a compensating negative entry against a Jumper who may have spent it — a genuinely new money-meaning, not just a screen.)
- **G3 · "system wallet" ⟂ no platform account exists** — `core` / HIGH (links F3). Platform revenue is *virtual* (Σ COMMISSION rows, no account holding it). "How much the system wallet has" forces a meaning choice: name a derived aggregate "the wallet," OR introduce a real platform-account entity that commission credits.
- **G4 · "users and how much they made / how many tasks" ⟂ no aggregate view exists** — `sub` / HIGH. Derivable (B1/B2/B3) but unnamed. Low-risk gap: a projection, not a new concept.
- **G5 · operator = a USER in OPERATOR_USER_IDS ⟂ "admin" as a distinct identity** — `side` / MEDIUM. The operator is currently a flagged ordinary user, not a separate admin entity with its own auth/roles. The dashboard's meaning may (or may not) demand a real admin/role concept vs the current config-list gate.
- **G6 · the dashboard as the AUTHORITY SEAT (basis⟂authority)** — `sub` / MEDIUM. Prior design (proof-verdict) separated *basis* (the criterion) from *authority* (who rules — operator now, AI later). The dashboard is where AUTHORITY is exercised; its meaning persists even as the BASIS automates. Connects E1 (permanent vs scaffold): the authority-seat endures; the manual-basis is what 250 retires.

---

## THIN ARTIFACT

### Traversal Trace

| # | Region | Item id(s) | Verdict | Conf | Note | Recency |
|---|---|---|---|---|---|---|
| 1 | A (operator-in-code) | A1 OPERATOR_USER_IDS; A2 gated-endpoints; A3 verdict-trigger; A4 attr-extract; A5 faucet+balance | core,core,core,sub,sub | HIGH | operator already exists, scattered + headless | fs / this-session |
| 2 | B (money/entity) | B1 derived-ledger; B2 payment-vocab; B3 entity-spine; B4 jump-states; B5 busyness-projection | core,sub,sub,side,sub | HIGH/MED | visibility = projection over ledger | fs / this-session |
| 3 | C (essences) | C1 control-room; C2 T&S; C3 observability; C4 money-authority; C5 learning; C6 unified-role | core×4,sub,core | HIGH/MED | 6 candidate essences (from _branch) | none |
| 4 | D (role+coherence) | D-role human-as-automation; D-coherence unified-vs-bag; D-spectrum essences-as-emphases | core,core,sub | HIGH | CENTERED — the load-bearing axis | none |
| 5 | E (manual-phase+duality) | E1 scaffold-vs-permanent; E2 trust-vs-cost; E3 see-vs-act | core,sub,core | HIGH/MED | lifespan + the two verbs | none |
| 6 | F (taxonomy) | F1 perception-objects; F2 action-verbs; F3 multiple-wallets-meaning | sub,sub,core | HIGH/MED | worklist + state-of-world; wallet plural = open | none |
| 7 | G (meaning-GAPS) | G1 approve-payments⟂auto-settle; G2 refund⟂no-dispute/no-clawback; G3 system-wallet⟂no-account; G4 user-aggregate-absent; G5 admin-identity; G6 authority-seat | core×3,sub,side,sub | HIGH/MED | where a plain reading breaks | none |

### State Summary

- **Territory echo:** Crowdjump codebase (money-loop + operator concepts) ∪ the meaning-space of "admin dashboard," meaning-layer only.
- **Purpose echo:** define the dashboard's essence + operator-role + coherence position for the manual phase.
- **Coverage map:**
  - A operator-in-code — **confirmed** (core: operator exists, scattered+headless).
  - B money/entity — **confirmed** (core: visibility = derived projection).
  - C essences — **confirmed** (6 candidates surfaced; resolution deferred to sensemaking).
  - D role+coherence — **confirmed** (CORE axis isolated).
  - E manual-phase/duality — **confirmed**.
  - F taxonomy — **scanned**; F3 (wallet plurality) left open.
  - G meaning-gaps — **confirmed** (the load-bearing tensions G1/G2/G3 isolated).
- **Confirmed-absent regions (in code, load-bearing for the meaning):** dispute entity/path; platform/system-wallet entity; payout clawback/reversal; user-aggregate view; admin/role identity distinct from OPERATOR_USER_IDS; any dashboard/console.
- **Concept-names:** operator-seat · human-as-automation · unified-role-vs-capability-bag · see-vs-act · worklist-vs-state-of-world · derived-projection-over-ledger · scaffold-vs-permanent · authority-seat(basis⟂authority) · verdict-is-the-payment (G1) · clawback/reversal (G2) · platform-account (G3) · multiple-wallets-as-derived-aggregate-or-entity (F3).
- **Recency distribution:** Region A/B reference files modified THIS session (fs, newest); Regions C–G are possibility candidates (`source:none`, no mtime) — recency carries no relevance weight (meaning candidates are timeless).
- **Frontier flags (for sensemaking):**
  - F-1: resolve the COHERENCE axis (D-coherence) — unified operator-role (C6) vs capability-bag. *This is the inquiry's spine.*
  - F-2: resolve the three money meaning-gaps (G1 approve-payments, G2 dispute-clawback, G3 system-wallet) — each forces a meaning choice that a screen-level reading hides.
  - F-3: resolve scaffold-vs-permanent (E1) + authority-vs-basis (G6) — the lifespan/identity of the seat.
  - F-4: resolve "multiple wallets" (F3) — derived aggregate vs new entity.
- **Workspace-populated:** {populated: true, populated-at: 2026-06-20_23-12, extent: Regions A–G fully read into attention with per-item tags}.

### Telemetry

- Mode: dual (artifact + possibility); entry: signal-first.
- Cycles: 7 regions; items enumerated: ~30; tags — core: 14, sub: 12, side: 3, umbrella: 0.
- Sub-phase (boundary-discovery): not fired (explicit-bounded).
- Convergence: territory traversed at meaning resolution; no item filtered under uncertainty; only HIGH-confidence-out items suppressed (none — all kept).
- Workspace-overload: not triggered.
- Failure modes checked: Missed-relevance (mitigated via G-region gap sweep), Surfaced-irrelevance (none flagged), Interpretive-overstep (avoided — gaps/essences surfaced, NOT resolved/structured — resolution explicitly deferred to sensemaking), Purpose-loss (purpose held throughout).
- items_with_mtime: ~9 (Regions A,B); items_without_mtime: ~21 (Regions C–G).

**Self-assessment verdict: PROCEED** — the meaning-space is surfaced with the coherence axis (D) and the three money meaning-gaps (G1–G3) isolated as the load-bearing items; resolution is correctly left to sensemaking. Frontier flags hand sensemaking a sharp agenda.
