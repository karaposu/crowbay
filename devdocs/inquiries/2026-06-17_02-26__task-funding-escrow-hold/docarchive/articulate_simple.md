# Articulate-Simple — Task Funding + Escrow-Hold

## User Input

```text
Task funding + escrow-hold — the Launcher's budget is held against a specific task. Launch: platform hot-wallet; the TON transfer "comment" carries the task id so the deposit is matched automatically. Simpler: the operator confirms each deposit by hand. Graduates: when deposit volume outgrows manual/comment matching.

now lets dive deep into this one
```

(Saved to `devdocs/inquiries/2026-06-17_02-26__task-funding-escrow-hold/articulate_simple.md`.)

---

## Substrate (warm context)

This is **concept C2 (task funding + escrow-hold)** from the minimal-launch finding (`devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/finding.md`) for **Crowdjump** (a Telegram marketplace; Launchers pay Jumpers in crypto for tasks). It is the **inbound / funding** side — how the Launcher's money gets INTO the platform and tied to a specific task, held until settlement. Settled this session:
- **public real-money, amounts start small**; settlement `off | points | real_crypto` (multi-rail inside `real_crypto`: TON first, USDT-on-TON; **single rail per task**); **custodial** (platform hot-wallet); a **two-phase hold** on payouts.
- The just-concluded **wallet-linkage finding** (the *outbound* side) established: the two-phase hold forces an **internal-balance model** (a derived view of the `Payment` ledger; a send is an idempotent ledger row); **refund-to-funding-sender** (the platform sees the sender's address at funding time); **one TON address covers TON + USDT-on-TON** (jettons).
- **Project state:** a `Task` model exists (no funding/escrow fields); the `Payment` ledger exists; today "tasks launch unfunded."

Funding is the **first concept on the money path for the Launcher** — no funded task, no payout to a Jumper.

---

## Step 1 — Itemize

**count = 1.**

- **Item A** — *"Deep-dive the task-funding + escrow-hold concept — fully work out how a Launcher's budget gets deposited, matched to a specific task, and held until settlement, including its nuances."*

Keep-together. The "Launch / Simpler / Graduates" lines are the concept's *current sketch* (lean form + alternative + graduation trigger). "Now lets dive deep into this one" = one deepening operation on one concept. count = 1.

---

## Step 2 — Articulate Item A

### Item A — "Deep-dive task funding + escrow-hold"

**MQ1 (verdict-axis) — "What is the user asking for?"**
identified-ambiguities-list:
- `deliverable kind`: fully **specify** the concept (design spec) **vs** **decide** the open sub-questions (the deposit→task matching mechanism; when a task counts as funded) **vs** **decompose** to buildable pieces **vs** **stress-test** the failure modes.
- `"concept" scope`: the **deposit→task reconciliation** mechanism **vs** the **escrow-hold state model** (how a task becomes/stays funded) **vs** the **Launcher funding UX** **vs** all three.

**MQ2 (context-need axis) — "What context does the answer need?"**
identified-ambiguities-list:
- `verdict`: the settled frame (custodial, `off|points|real_crypto`, single-rail-per-task, two-phase hold) + the **wallet-linkage finding** (the internal-balance/derived-`Payment`-ledger model; refund-to-funding-sender; one TON address) + project state (a `Task` model with no funding fields; the `Payment` ledger; "tasks launch unfunded" today).
- `kinds`: whether the deliverable is a written spec, a resolved decision-set, or a model + endpoints + a reconciler + UX.
- `stance`: funding mode — does this cover **points funding** (the `points` backend), **real-crypto funding** (the deposit-matching problem), or **both** (the hard part is `real_crypto`)?

**MQ3 (intent-axis, WHAT) — "What is the user trying to accomplish?"**
identified-ambiguities-list:
- `action-endpoint`: a **design spec covering the nuances** **vs** a **matching-mechanism decision** (TON transfer-comment/memo vs a unique per-task deposit address vs an internal points-debit vs both) **vs** a **build decomposition** **vs** a **reconciliation-risk map**.
- `which funding`: **points-funding** (likely a trivial ledger commit) **vs** **real-crypto-funding** (the deposit-watcher/reconciliation problem) — the load-bearing complexity is the latter.

**MQ4 (boundary-axis) — "What is the user explicitly excluding?"**
identified-ambiguities-list (NOT-list):
- NOT the **settlement / payout** side (C3 — outbound; this is inbound) nor the **wallet-linkage / withdrawal** (the prior inquiry — the Jumper's payout destination; this is the Launcher's deposit).
- NOT the **rail's on-chain send** internals (the rail adapter) — though funding uses the rail's **receive/confirm** side.
- NOT **re-deciding** the settlement-backend shape or the launch stance (settled).
- NOT **KYC / identity** (concept C8).

**MQA — alignment:**
**reconcile + surface.**
- *Reconcile (joint axis = the deep-dive's deliverable-shape):* MQ1's "specify/decide/decompose/stress-test" and MQ3's "spec/decision/decompose/risk-map" span ONE axis; the `/traverse` deep-dive endpoint folds them into a **specified-and-decided funding design covering its nuances and failure modes**.
- *Surface (irreducible residual):* the **deposit→task matching mechanism** (transfer-comment/memo vs unique per-task deposit address vs internal-points-debit) is a real sub-decision — open, like the wallet-linkage mechanism was.

**Deconstruct:**
tuple = **(deliverable: a deep design spec of task funding + escrow-hold — the deposit→task **reconciliation** mechanism [comment/memo vs per-task address vs internal], the **escrow-hold state model** [how a task moves to `funded`; held-until-settlement; its relationship to the internal-balance `Payment` ledger from the wallet-linkage finding], the **Launcher funding flow** on bot+web, **points-vs-crypto** funding, and the **edge cases** [wrong / partial / over / late / double deposit; unfunded-task expiry; refund path; who-pays-gas; on-chain confirmation/finality]; kinds: design doc / decision-set covering nuances + risks; bounds: the inbound funding + hold side, within the settled frame).** count stays 1.

**MultiDepth:**
- *literal-statement:* "Task funding + escrow-hold — the Launcher's budget is held against a specific task. Launch: platform hot-wallet; the TON transfer 'comment' carries the task id so the deposit is matched automatically. Simpler: the operator confirms each deposit by hand. Graduates: when deposit volume outgrows manual/comment matching. Now let's dive deep into this one."
- *purpose-motivation-ambiguities (WHY-axis):* identified-ambiguities-list:
  - `ship-readiness` — funding is the **entry to the entire money loop**; no funded task, no payout; deepening it unblocks the loop.
  - `money-integrity / correctness` — matching a deposit to the **wrong** task, or marking a task `funded` when the funds aren't confirmed-final, **corrupts escrow** → an integrity problem, not just UX.
  - `conversion` — it is the Launcher's **first money action**; friction or confusion here loses Launchers before any task runs.
  - `de-risk-reconciliation-complexity` — deposit-matching is the classic crypto-funding hard problem; the comment-memo sketch hides finality / partial / double / late nuances.

**Considered articulations (Rephrase):**
bounded by deliverable-shape (funding+escrow design), the aggregated ambiguities, the NOT-list, warm substrate:

1. **Design-spec-with-nuances (literal):** specify the funding + escrow-hold concept — the reconciliation mechanism, the hold state model, the Launcher flow on bot+web, points-vs-crypto, and the edge cases — within the settled frame.
2. **Matching-mechanism-decision-first:** decide how a deposit binds to a task — TON transfer-comment/memo vs a unique per-task deposit address vs an internal points-debit vs both — justified on money-integrity, friction, and feasibility; the spec follows.
3. **Money-integrity-first:** treat funding as an integrity problem — no task is `funded` unless the **exact amount is confirmed-final and matched to it**; design against wrong / partial / over / double / late deposits.
4. **Build-decomposition:** decompose into the deposit-watcher/reconciler, the escrow-hold state on `Task`, the funding flow, the points path, and the refund/expiry — with interfaces + dependency order.
5. **Minimal-throwaway:** specify only the leanest form (the operator confirms each deposit by hand, comment-memo as a hint) and name exactly when/why it graduates to an automated watcher / per-task addresses.

---

## Step 3 — Statement-level bundle + self-check

**count:** 1 · **per-item identifiers:** Item A — "Deep-dive task funding + escrow-hold"

**LAYER 1 self-check (single LIGHT pass):**
- Mode 1 (premature split): not fired — count 1.
- Mode 2 (late multi-item): not fired — facets are parts of one concept's spec.
- Mode 3 (MQ extension): not fired — four canonical axes.
- Mode 4 (missing operation): not fired — all fields present.
- Mode 5 / 6 (MQ2 verdict/kinds/stance): not fired — all three present.
- Mode 7 (2-shape violation): not fired — every answer is an identified-ambiguities-list; the framing does NOT pick comment-vs-per-task-address or spec-vs-decision.
- Mode 8 (AMBIGUITY-NATURE conflation): not fired — MQ3 holds WHAT-endpoints (spec/decision/decompose/risk-map), MultiDepth holds WHY-motives (ship/integrity/conversion/de-risk).
- Mode 9 (variant drift): not fired — all five variants keep the funding+escrow design shape, span the ambiguities, respect the NOT-list (none stray into settlement/payout/KYC), stay in substrate.

**Fires: 0.** Friction: low — warm context makes the concept concrete; the live openness is the deliverable-shape and the deposit→task matching-mechanism sub-decision.

---

## Self-Assessment Verdict

**HIGH-PROCEED**

(Itemize count = 1; zero LAYER 1 fires; two open axes preserved — the deep-dive's deliverable-shape and the deposit→task matching-mechanism sub-decision — carried forward, not collapsed.)
