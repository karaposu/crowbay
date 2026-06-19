# Surfacing — Minimal Launch Concepts

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/_branch.md`

Purpose (from `_branch.md` Goal): surface the candidate concepts for a **lean, scoped minimal-launch build-backlog (~10 entries, each with a simpler alternative)** across Crowdjump's launch surface — weighted toward the unbuilt gaps (payments/escrow, verification), with **verification pinned to manual/human review** (access to recordings + task data) and **payments pinned to USDT + TON** — preserving the open axes (real-money-launch vs closed-beta; select-from-roadmap vs invent-new vs rescope).

## Mode + Entry

- **Territory-type-mode:** `possibility` (candidate concepts generated for the launch surface; many are grounded in existing built components, which are surfaced as DONE for inventory completeness).
- **Entry point:** `signal-first` (purpose given).
- **Territory specification:** `abstract-bounded` — the end-to-end marketplace lifecycle (post → fund → match → perform+record → submit proof → verify → settle → handle failure), plus its cross-cutting surfaces (identity/trust, operations/admin, legal, support). Boundary-discovery sub-phase **skipped** (territory is abstract-bounded, not unbounded).
- **Relevance key:** `core` = must-implement-for-minimal-launch · `sub` = sub-piece of a core concept · `side` = relevant but deferrable past minimal launch · `umbrella` = cross-cutting / granularity-uncertain. **Built-status** is carried in the step note (DONE = already implemented in repo; this is inventory context, not a relevance verdict).

---

## Traversal Trace

| # | Region | Concept id(s) | Relevance | Conf | Step note |
|---|---|---|---|---|---|
| 1 | R1 money-in | `C-WALLET-LINK` (link a user crypto address) | core | HIGH | unbuilt; precondition for both in and out |
| 2 | R1 money-in | `C-RAIL-CHOICE` (TON-native vs USDT-on-chain; which chain for USDT) | core | HIGH | unbuilt **decision**; user leans TON ("maybe toncoin is better"); TON is native to Telegram |
| 3 | R1 money-in | `C-FUND` (Launcher funds the task budget → escrow-in) | core | HIGH | unbuilt; today tasks "launch unfunded" |
| 4 | R1 money-in | `C-DEPOSIT-CONFIRM` (on-chain confirmation a deposit arrived) | sub | MED | sub-piece of C-FUND; unbuilt |
| 5 | R2 escrow/custody | `C-CUSTODY-MODEL` (custodial hot-wallet vs non-custodial contract) | umbrella | HIGH | unbuilt **fork**; the load-bearing simpler-vs-complex split (custodial+manual = simple; TON smart-contract escrow = complex) |
| 6 | R2 escrow/custody | `C-ESCROW-HOLD` (hold task funds until outcome) | core | HIGH | unbuilt; the Payment table exists (backbone) but no hold logic |
| 7 | R2 escrow/custody | `C-RELEASE` (release-to-Jumper / refund-to-Launcher trigger) | sub | HIGH | sub-piece of escrow; simpler = operator-triggered, complex = automatic |
| 8 | R3 money-out | `C-PAYOUT` (pay the Jumper on verification + take commission) | core | HIGH | unbuilt |
| 9 | R3 money-out | `C-FEE-MODEL` (platform commission %, min task size) | core | MED | unbuilt; small (config + applied at payout) |
| 10 | R3 money-out | `C-WITHDRAW` (internal balance → external wallet) | side | MED | deferrable: pay-direct-to-wallet-on-verify avoids an internal-balance ledger entirely |
| 11 | R4 proof capture | `C-PROOF-STORE` (store the uploaded recording) | core | HIGH | unbuilt; today "the file was not stored yet" |
| 12 | R4 proof capture | `C-PROOF-ACCESS` (reviewer can access recordings + task data) | core | HIGH | unbuilt; **explicitly named by the user** ("we would need a way to access video recordings and task data") |
| 13 | R4 proof capture | `C-PROOF-UPLOAD` (the upload path) | sub | MED | partly built (bot accepts a file, size-checked) but not persisted |
| 14 | R5 verification | `C-MANUAL-REVIEW` (human reviewer console: see proof+data, approve/reject) | core | HIGH | unbuilt; **THE verification concept for launch** (user: "validation can be human made") |
| 15 | R5 verification | `C-VERIFY-OUTCOME` (approve→settle-payout, reject→refund/redo) | core | HIGH | unbuilt; ties verification to escrow |
| 16 | R5 verification | `C-AI-VERIFY` (automated AI screen-recording verification) | side | HIGH | **explicitly out for launch** (manual replaces it); confirmed-deferred |
| 17 | R6 failure/dispute | `C-REFUND` (refund Launcher when a task fails / no valid proof) | core | HIGH | unbuilt; small |
| 18 | R6 failure/dispute | `C-REDO` (re-open a slot when proof rejected) | sub | MED | sub-piece of outcome handling |
| 19 | R6 failure/dispute | `C-DISPUTE` (full contest/appeal resolution flow) | side | HIGH | deferrable: at launch the operator decides case-by-case |
| 20 | R7 identity/trust | `C-IDENTITY-FLOOR` (minimal identity gate to handle money) | core | MED | partly built (phone-verify DONE); minimal = phone + maybe a stake |
| 21 | R7 identity/trust | `C-KYC` (real ID/KYC verification) | side | MED | the 8-table verification schema exists but full KYC is heavy; defer |
| 22 | R7 identity/trust | `C-PAYOUT-APPROVAL` (operator approves payouts as anti-fraud floor) | sub | MED | sub-piece of operator; simple fraud control |
| 23 | R8 ops/admin | `C-OPERATOR-ROLE` (operator/admin role) | core | HIGH | partly built (`OPERATOR_USER_IDS` minimal gate in clarifier); needs generalizing |
| 24 | R8 ops/admin | `C-ADMIN-CONSOLE` (minimal admin surface: list tasks, view proof, approve/reject/pay) | core | HIGH | unbuilt; **needed precisely because everything is manual** — pairs with C-MANUAL-REVIEW + C-PROOF-ACCESS |
| 25 | R9 legal | `C-PLATFORM-TOS` (platform ToS: money handling, refunds, acceptance at signup) | core | MED | unbuilt; distinct from the task-policy ToS matrix (which IS built) |
| 26 | R9 legal | `C-JURISDICTION` (geo restrictions for money) | side | MED | defer/operator at launch |
| 27 | R10 comms/support | `C-SUPPORT-CHANNEL` (contact operator / report a problem) | side | MED | small but needed; could be a single Telegram contact |
| 28 | R10 comms/support | `C-MONEY-NOTIFS` (notification events: funded / paid / rejected) | sub | HIGH | notifications DONE — only the event types are new |
| 29 | R11 built (inventory) | `C-BUILT-BACKBONE` (auth, users, tasks, jumps) | core | HIGH | **DONE** — foundation; not "to implement" |
| 30 | R11 built (inventory) | `C-BUILT-MATCHING` (filters, audience preview, fan-out) | core | HIGH | **DONE** |
| 31 | R11 built (inventory) | `C-BUILT-NOTIFS` (notification ledger) | core | HIGH | **DONE** |
| 32 | R11 built (inventory) | `C-BUILT-PHONE-VERIFY` (phone verification) | core | HIGH | **DONE** — feeds C-IDENTITY-FLOOR |
| 33 | R11 built (inventory) | `C-BUILT-CLARIFIER` (task-consumer LLM + draft card) | core | HIGH | **DONE** — task authoring/quality gate |
| 34 | R11 built (inventory) | `C-BUILT-RATE-CAPS` (rate limits / abuse guard) | sub | HIGH | **DONE (partial)** — feeds anti-abuse floor |
| 35 | R12 lifecycle | `C-TASK-COMPLETION-STATES` (submitted → under-review → verified/rejected → paid/refunded) | core | HIGH | unbuilt; extends the existing Jump status machine to close the loop |
| 36 | R12 lifecycle | `C-ANTI-COLLUSION` (Launcher↔Jumper collusion / sybil detection) | side | MED | defer past minimal launch (operator + manual review cover dev volume) |

---

## State Summary

- **Territory echo:** Crowdjump's end-to-end minimal-launch surface (post → fund → match → perform+record → submit proof → verify → settle → fail-handle) + cross-cutting (identity/trust, ops/admin, legal, support, lifecycle).
- **Purpose echo:** a lean ~10-entry scoped build-backlog (each with a simpler alternative), verification pinned manual, payments pinned USDT+TON; open axes preserved (launch-stance; select-vs-generate).

**Coverage map (per region — coverage confidence · aggregate relevance):**
- R1 money-in — confirmed · core-dominant
- R2 escrow/custody — confirmed · core/umbrella (the custody fork is the pivot)
- R3 money-out — confirmed · core-dominant
- R4 proof capture — confirmed · core-dominant (user-named)
- R5 verification — confirmed · core (manual) + one confirmed-deferred (AI)
- R6 failure/dispute — confirmed · core(refund) + side(dispute)
- R7 identity/trust — confirmed · core-small + side(KYC)
- R8 ops/admin — confirmed · core-dominant
- R9 legal — scanned · core-small(ToS) + side(geo)
- R10 comms/support — scanned · side/sub
- R11 built-inventory — confirmed · core-but-DONE
- R12 lifecycle/anti-abuse — confirmed · core(states) + side(collusion)

**Confirmed-absent regions:** none fully absent. **Confirmed-deferred (relevant-but-explicitly-out for minimal launch):** `C-AI-VERIFY` (region R5), `C-DISPUTE` (R6), `C-KYC` (R7), `C-JURISDICTION` (R9), `C-ANTI-COLLUSION` (R12).

**Concept-names list (id · type · provenance · gloss):**
- `C-WALLET-LINK` · coined · #1 · link a user's crypto receive/send address
- `C-RAIL-CHOICE` · coined · #2 · pick the rail: TON-native vs USDT-on-chain
- `C-FUND` · coined · #3 · Launcher funds the task budget (escrow-in)
- `C-DEPOSIT-CONFIRM` · coined · #4 · confirm a deposit landed on-chain
- `C-CUSTODY-MODEL` · coined · #5 · custodial-wallet vs non-custodial-contract fork
- `C-ESCROW-HOLD` · coined · #6 · hold task funds until outcome
- `C-RELEASE` · coined · #7 · release/refund trigger (operator vs automatic)
- `C-PAYOUT` · coined · #8 · pay Jumper + take commission
- `C-FEE-MODEL` · coined · #9 · commission %, min task size
- `C-WITHDRAW` · coined · #10 · internal balance → external wallet
- `C-PROOF-STORE` · coined · #11 · persist the uploaded recording
- `C-PROOF-ACCESS` · coined · #12 · reviewer access to recordings + task data (user-named)
- `C-PROOF-UPLOAD` · coined · #13 · the proof upload path
- `C-MANUAL-REVIEW` · coined · #14 · human reviewer approve/reject console
- `C-VERIFY-OUTCOME` · coined · #15 · verification result → settlement trigger
- `C-AI-VERIFY` · structural-ref · #16 · automated AI verification (deferred)
- `C-REFUND` · coined · #17 · refund Launcher on failure
- `C-REDO` · coined · #18 · re-open a slot on rejection
- `C-DISPUTE` · coined · #19 · full contest/appeal flow (deferred)
- `C-IDENTITY-FLOOR` · coined · #20 · minimal identity gate for money
- `C-KYC` · structural-ref · #21 · full ID/KYC (deferred)
- `C-PAYOUT-APPROVAL` · coined · #22 · operator approves payouts
- `C-OPERATOR-ROLE` · structural-ref · #23 · operator/admin role (partly built)
- `C-ADMIN-CONSOLE` · coined · #24 · minimal admin surface for manual ops
- `C-PLATFORM-TOS` · coined · #25 · platform terms (money/refunds)
- `C-JURISDICTION` · coined · #26 · geo restrictions (deferred)
- `C-SUPPORT-CHANNEL` · coined · #27 · contact/report path
- `C-MONEY-NOTIFS` · coined · #28 · money event notifications
- `C-BUILT-*` · structural-ref · #29–34 · already-implemented components (inventory)
- `C-TASK-COMPLETION-STATES` · coined · #35 · close the task lifecycle loop
- `C-ANTI-COLLUSION` · coined · #36 · collusion/sybil detection (deferred)

**Recency distribution:** all 36 items are possibility-mode concept-candidates → `{source: none, value: null}`. Built-vs-unbuilt status is carried descriptively in the step note (not as a recency/relevance proxy). `{all-regions: {newest: null, oldest: null, no-mtime-count: 36, total-items: 36}}`.

**Frontier flags:**
- The **custody fork** (`C-CUSTODY-MODEL`) is the pivot the simpler-vs-complex framing turns on; sensemaking should treat it as a decision, not a build item.
- The **launch-stance axis** (real-money vs closed-beta) is unresolved and changes which of {`C-PLATFORM-TOS`, `C-IDENTITY-FLOOR`, `C-PAYOUT-APPROVAL`} are mandatory vs deferrable.
- The "~10" target requires **selection + grouping** of these 36 candidates into ~10 named concepts (e.g., the money-in items collapse into one "funding" concept) — that compression is downstream (sensemaking/decomposition), not surfacing.

**Workspace-populated status:** `{populated: true, populated-at: 2026-06-17_01-2x, extent: 36 candidate concepts across 12 regions, all tagged}`.

---

## Telemetry

- Mode: `possibility` · entry: `signal-first`
- Cycles run: 12 (one per region) · items enumerated: 36 · tagged — core: 19, sub: 8, side: 8, umbrella: 1
- Sub-phase fired: no (abstract-bounded)
- Convergence: territory exhaustively swept at concept-granularity; no item filtered at uncertain-relevance (5 deferrable items retained as `side`, not dropped); rejections: none at HIGH-confidence (AI-verify retained as side+deferred, not rejected)
- Workspace-overload trigger: not fired
- Failure modes checked: Missed-relevance · Surfaced-irrelevance · Over-coverage · Territory-mis-binding · Workspace-overload · Artifact-under-specification · Workspace-artifact-desync · Recency-Equates-Idleness · Recency-Bias-Filter — none fired
- `items_with_mtime`: 0 · `items_without_mtime`: 36 (all possibility-mode concepts)
- **Self-assessment verdict: PROCEED**

## Frontier (open for downstream)

- **Compression to ~10:** which of the 19 core candidates merge into single named concepts (money-in cluster; escrow cluster; verification cluster; ops cluster) — sensemaking/decomposition.
- **The custody fork** decides the simpler-vs-complex scope of the entire money half — critique should pressure-test custodial+manual vs contract-escrow.
- **Launch-stance** (real-money vs closed-beta) gates which trust/legal concepts are mandatory.
- **Rail pick** (TON vs USDT, and which chain) — a decision the user already leans on (TON); innovation should surface the simplest concrete rail.
