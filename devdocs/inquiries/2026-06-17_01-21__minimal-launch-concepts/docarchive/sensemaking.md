# Sensemaking — Minimal Launch Concepts

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/_branch.md` (with `surfacing.md` as the surfaced candidate set — 36 concepts across 12 lifecycle regions).

---

## SV1 — Baseline Understanding

The user wants a list of ~10 things to build for a minimal Crowdjump launch. Two are pinned: verification done by humans (manually reviewing recordings + task data), and payments via USDT + TON (leaning TON). Everything else should be offered in a smaller/simpler-scope form. Initial read: a build-backlog / prioritization request for the launch MVP.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- **C1** — Verification MUST be manual/human at launch; the AI screen-recording pipeline is out.
- **C2** — Payments MUST be USDT + TON only (lean TON); no fiat, no general multi-coin.
- **C3** — Each non-pinned concept is delivered WITH a smaller/simpler-scope alternative.
- **C4** — ~10 concepts (soft target; "list them").
- **C5** (project state) — backbone, matching, notifications, phone-verify, clarifier are DONE; payments/escrow and verification are the unbuilt gaps; the proof recording is currently NOT stored.

**Key Insights**
- **KI1** — The two pins are both **complexity-deferral moves**: they replace the two hardest, riskiest subsystems (AI verification, automated/contract escrow) with cheap human/lean equivalents. The whole request is "the smallest thing that closes the loop end-to-end."
- **KI2** — "Manual verification" is **not one concept** — it forces a cluster: store the recording + give a reviewer access + approve/reject + tie outcome to money. The user named the access piece explicitly.
- **KI3** — The **custody fork** is the real scope decision: custodial (platform holds a hot wallet, operator releases — simple, but holds user funds) vs non-custodial (TON contract escrow — trustless but weeks of audited contract work).
- **KI4** — Minimal launch is the **thinnest end-to-end path**: fund → perform+record → store-proof → manually-review → settle (pay/refund). Anything off that path is deferrable. This is the selection rule that compresses 36 candidates → ~10.
- **KI5** — "Manual everything" makes the **operator/admin console a first-class launch concept** — one place a human funds-confirms, reviews, approves payouts, and refunds.
- **KI6** — A real-money launch on a custodial wallet is a **trust/liability/regulatory surface**, not just a build task — it forces, at minimum, a platform ToS, an identity floor, and operator payout-approval. How much is mandatory depends on the launch-stance.

**Structural Points**
- **SP1** — Loop stages: post(✓) → fund → match(✓) → perform+record → submit/store-proof → review(manual) → settle → notify(✓). Unbuilt: **fund, store-proof, review, settle**.
- **SP2** — Three clusters of unbuilt work: **Money** (wallet-link, fund/escrow, payout, fee, refund) · **Proof+Review** (store, access/console, outcome→settle, completion-states) · **Trust/Ops/Legal** (operator role+console, identity floor, platform ToS, money-notifs).
- **SP3** — The "~10" emerges by naming each cluster's must-haves at lifecycle granularity (funding = one concept; manual-review = ~2; etc.).

**Foundational Principles**
- **FP1** (house style) — plain-function services, thin routers, mock-first, keyless CI, no dev backdoors, secrets only via Settings; every new concept inherits this.
- **FP2** — "minimal launch" = thinnest end-to-end loop that can take real money and pay it out, humans in the verification/settlement seat.
- **FP3** (the user's lean-alternative ask) — prefer the operator-in-the-loop / config / manual form over the automated form, per concept.

**Meaning-Nodes**
- **MN1** "minimal launch" = thinnest viable end-to-end marketplace loop · **MN2** "manual validation" = humans-in-the-loop verification + settlement (the operator console) · **MN3** "simple crypto rail" = custodial USDT/TON, operator-released payouts · **MN4** "the lean alternative" = each concept's smaller-scope form.

*Meta-Inspection after SV2 — H4 (concept names): "custody fork," "loop-closing," "operator console" map to real project gaps (Payment table exists but no escrow; OPERATOR_USER_IDS exists; proof unstored) — grounded, not loop-coined. H5 (motivating examples): the two pins are examples of the broader "defer hard subsystems to lean forms" pattern; the answer must address the pattern for ALL ~10 concepts, not just the two pinned — noted.*

### SV2 — Anchor-Informed Understanding
The request is not "list 10 features." It is "name the thinnest end-to-end money-handling + manual-verification loop Crowdjump needs to go live, each piece in its leanest operator-in-the-loop form." The two pins are instances of one principle (defer AI verification + contract escrow to human/lean equivalents). The 36 candidates compress around the loop-closing path plus the operator console.

---

## Phase 2 — Perspective Checking

- **Technical/Logical** — The unbuilt path is fund → store-proof → manual-review → settle. Simplest custodial design: platform TON + USDT wallets; Launcher sends funds tagged to a task; a watcher (or operator) marks it funded; on approval the operator triggers a payout to the Jumper's address minus commission; on rejection, refund. **New anchor: deposit→task reconciliation** — how do you know which on-chain deposit funds which task? Simplest = native transfer comment (TON has memos) or a unique per-task deposit address. USDT-on-TRON has no memo → needs per-task addresses. *Sharpens KI3: TON is structurally simpler to reconcile.*
- **Human/User** — Launchers must trust the platform with money before any reputation exists; Jumpers must trust they'll be paid; manual review adds payout latency. **New anchors: payout-latency/SLA + "pending review" UX**, and **TON's Telegram-native wallet (TON Connect / @wallet) is a launch accelerant** for the link step.
- **Strategic/Long-term** — Custodial+manual is a launch accelerant and a scaling dead-end (one operator can't watch 1000 recordings; holding funds invites regulators). **New anchor: the lean forms are deliberate scaffold with named graduation triggers** (manual→AI when volume; custodial→contract when liability) — matches the project's existing "operator gate graduates when holds get traffic" pattern.
- **Risk/Failure** — The dominant risk is **holding user money manually**: key compromise, a bad/colluding operator payout, irreversibility of crypto sends, and **custodial money-transmission regulatory exposure**. Manual-review risk: operator error/collusion. **New anchor: custodial real-money launch is a liability/regulatory surface** → either accept it with tight operator+ToS+identity controls, or dodge it (closed-beta / smaller caps / even a play-money pilot). This is where the **launch-stance axis** becomes load-bearing.
- **Resource/Feasibility** — Solo/small build: custodial+manual ships in days; contract escrow is weeks. Confirms FP2/FP3.
- **Ethical/Systemic** — Paying for engagement-type tasks already carries ToS exposure (the clarifier's ToS matrix); real money amplifies it. **New anchor: manual review doubles as the ToS/safety gate** — the human reviewer catches policy violations the clarifier missed (an ethical plus of going manual).
- **Definitional/Internal Consistency** — **Tension: "real-money" + "minimal/maximally-simple" are in conflict.** You can be minimal OR safely handle strangers' money, not maximally both. Surfaced for collapse (Ambiguity 1).
- **Definitional/Frame-exit Completeness** — Gating predicate: does the inquiry inherit multi-value terms used across ≥2 distinct propositions in its OWN committed structures (multi-row tables/ladders)? `_branch.md` is a planning question, not a taxonomy; "concept" is used uniformly. **Gating does NOT fire** (negative case). The one genuinely multi-valued term — "launch" (real-money vs closed-beta) — is handled as Ambiguity 1, not as a frame-exit taxonomy issue.
- **Phase/Calibration-State** (required — the inquiry's lean forms are phase-dependent) — Do these rules depend on calibration the project has? The lean/manual/custodial forms are correct for the **pre-scale launch phase**; they are wrong for scale. Early-stage default: ship the lean forms, each carrying a graduation trigger. **New anchor: every lean concept = {launch form, graduation trigger}** — matching the project's existing async-seam / numeric-knob "graduate on evidence" pattern.

*Meta-Inspection after SV3 — H1 (candidate set): the money-in candidates converge into one "funding" concept (convergence-recognition) — handled in collapse. H2 (frame): in = unbuilt loop + lean ops; out = already-built (substrate) + deferred (AI/dispute/KYC). H3 (question framing): "10" is a soft target — don't pad. H7 (phase): handled via graduation triggers.*

### SV3 — Multi-Perspective Understanding
The request resolves to: **name the thinnest end-to-end loop (fund → store-proof → manual-review → settle) plus the operator/trust/legal minimum that real money forces — each concept in launch-form with a graduation trigger.** Two load-bearing decisions emerge: the **custody fork** (custodial+manual is the lean choice) and the **launch-stance** (real-money-public demands ToS+identity+payout-approval; closed/capped beta can drop them). **TON beats USDT on launch-simplicity** (Telegram-native wallet UX + native memo for deposit reconciliation). The lean forms are scaffold, not the end state.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 — "minimal launch" = real-money-public vs controlled/closed?
**Strongest counter-interpretation:** the user means a full public real-money launch (USDT/TON transfer to real strangers).
**Why the counter fails (structural):** a single operator manually reviewing recordings and manually releasing custodial funds **does not scale past a small, controllable user set**, and holding strangers' funds custodially is a regulated activity. The combination the user asked for (manual validation + maximally simple scope + custodial-implied rail) is only internally coherent for a **controlled** launch — real value, but a capped/invite audience one operator can handle and a bounded liability. The counter (unrestricted public) requires rigor (KYC, audited escrow, formal disputes) the user explicitly excluded.
**Confidence:** LOW-MED (elegant; the user didn't say "closed-beta," and might accept a heavier real-money-minimal). → **Do not lock.** Present the controlled-launch baseline as recommended AND flag the mandatory additions for truly-public money.
**Resolution:** size the 10 concepts for a **controlled real-money launch** (real value, capped/invite audience, one operator); public-scale rigor deferred with triggers.
**Now fixed:** ToS + identity-floor + payout-approval are mandatory at *any* real money (light at controlled scale). **No longer allowed:** pretending 10 lean concepts = a safe unrestricted public money launch. **Depends:** whether those trust concepts are "light" vs "heavy." **Model change:** "minimal launch" gains a stance qualifier.

### Ambiguity 2 — custody fork: custodial+manual vs non-custodial contract escrow?
**Strongest counter-interpretation:** non-custodial TON smart-contract escrow is more correct (trustless, no liability) and TON makes it feasible.
**Why the counter fails (structural):** **manual verification ⇒ a trusted human release-signer.** A contract escrow still needs an oracle/arbiter to tell it "approved" — that arbiter is the operator. So the contract does NOT remove custody-of-trust; it adds weeks of audited FunC/Solidity on top of a trust relationship you still have. For a manual-verification launch, the operator is the release authority either way; **custodial + operator-release is strictly simpler and ships in days.**
**Confidence:** HIGH (structural: manual verify → trusted signer → custody-of-trust unavoidable at launch → the contract adds cost without removing the trust).
**Resolution:** launch = **custodial hot-wallet + operator-triggered release** (TON + USDT). Contract escrow deferred (trigger: liability/volume or an explicit trustlessness requirement).
**Now fixed:** payout/refund are operator actions; the admin console needs release/refund controls; key-security + payout-approval become mandatory. **No longer allowed:** blocking launch on contract escrow.

### Ambiguity 3 — "validation can be human made": zero tooling, or human-judgment-with-access?
**Strongest counter-interpretation:** they want zero tooling — an operator just watches via Telegram.
**Why the counter fails (structural):** the user's own sentence — "we would need a way to access video recordings and task data" — means manual review REQUIRES (a) the recording is stored and (b) a surface showing it + the task's expected outcome (the clarifier's normalized slots) + approve/reject. Without storage + access, manual review is **impossible**. The judgment is human; the *substrate* is not free.
**Confidence:** HIGH. **Resolution:** "manual verification" = {store-proof, operator-access console showing proof + clarifier's expected outcome, approve/reject, outcome→settle}. **No longer allowed:** counting manual verification as one trivial concept — it's a small cluster. **Depends:** proof-storage and the console are launch concepts in their own right.

### Ambiguity 4 — the "~10" granularity: how to compress 36 → ~10?
**Strongest counter-interpretation:** list all ~19 core candidates (more complete).
**Why the counter fails (structural):** the deliverable shape is "list ~10 and list them" — a decision scaffold, not an inventory. The loop-closing principle (KI4) gives non-arbitrary boundaries: cluster by lifecycle stage (funding = wallet+fund+escrow+reconcile as ONE; settlement = payout+fee+refund as ONE; manual-verify = store+console+outcome as ~2).
**Confidence:** HIGH. **Resolution:** ~10 lifecycle-grouped concepts, each a coherent bundle with {launch form · lean alternative · graduation trigger}. **No longer allowed:** a flat 36-item dump or padding to exactly 10.

### Ambiguity 5 (load-bearing concept test) — "the lean alternative": project ask or loop default?
The user explicitly wrote "try to come up with alternatives with smaller simpler scopes" — **user-language-aligned**, not a loop neologism. **Confidence:** HIGH. **Resolution:** each concept entry carries BOTH a reasonable launch form AND an even-leaner fallback.

### Ambiguity 6 — TON vs USDT ("maybe toncoin is better")?
**Strongest counter-interpretation:** support both equally from day one (USDT is what people hold as stable value).
**Why lean-to-TON-first (structural):** the app IS a Telegram bot → TON gives in-app wallet linkage (TON Connect/@wallet) and **native transfer comments for deposit→task reconciliation**; USDT-on-TRON has no memo (needs per-task deposit addresses) and ERC20 fees are high. So **TON-first** is the simpler launch scope. BUT USDT is the stable store of value users actually want → it's a real fast-follow, not droppable. **Elegant third option flagged for innovation: USDT-on-TON (jUSDT / native USDT-on-TON)** — stablecoin value WITH TON's memo+UX.
**Confidence:** MED-HIGH. **Resolution:** rail = **TON-first** at launch; USDT (ideally USDT-on-TON) as the named fast-follow; the whole-payment lean alternative = "TON only at launch."

### SV4 — Clarified Understanding
The answer is **~10 lifecycle-grouped concepts forming the thinnest real-money loop**, sized for a **controlled real-money launch** (real value, capped/invite audience, one operator), built **custodial + operator-released** on a **TON-first** rail, with **manual verification = store-proof + operator console + approve→settle**, each concept carrying {launch form · even-leaner alternative · graduation trigger}. Resolved: custody → custodial; launch-stance → controlled; granularity → ~10 grouped; rail → TON-first + USDT fast-follow. Still open: closed-beta-vs-capped-public, rail nuance, real-vs-play-money.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed:** verification = manual (store + console + approve→settle) · custody = custodial hot-wallet, operator-released · rail = TON-first, USDT (ideally USDT-on-TON) fast-follow · stance = controlled real-money (invite/capped), one operator · granularity = ~10 lifecycle-grouped concepts, each {launch form · lean alt · graduation trigger} · already-built components = substrate the new concepts attach to, not re-listed.

**Eliminated for launch:** contract escrow · AI verification · full KYC · formal dispute system · multi-chain/fiat · exhaustive 36-item list · padding to exactly 10.

**Viable remaining freedom:** the exact concept boundaries (decomposition) and two presented user decisions — launch-stance (closed-beta vs capped-public) and rail nuance (TON-only vs +USDT vs USDT-on-TON) — neither a blocker.

### SV5 — Constrained Understanding
The solution space is now: "~10 lifecycle-grouped, {launch-form + lean-alt + graduation-trigger} concepts on the **custodial / TON-first / manual-verify / controlled-launch** baseline." The only open decisions are launch-stance and rail nuance — both presented, not blocking.

---

## Phase 5 — Conceptual Stabilization

**Accommodation check:** perspectives converged rather than thrashed — the custody fork resolved cleanly on structural grounds, the launch-stance is a presented axis (not a forced patch), TON-first is structurally justified. The model settled; no re-extraction needed.

### SV6 — Stabilized Model

**Minimal launch = the thinnest end-to-end real-money loop Crowdjump can run with humans in the verification and settlement seat.** The build reduces to closing four unbuilt stages — **fund → store-proof → manually-review → settle** — plus the **operator/trust/legal minimum that handling real money forces**, on a **custodial, operator-released, TON-first** rail, sized for a **controlled (invite/capped) real-money launch**. The 36 surfaced candidates compress to ~10 lifecycle-grouped concepts, each delivered as **{launch form · even-simpler alternative · graduation trigger}** — because the user's two pins (manual verification, simple crypto) are instances of one governing principle: **defer the two hardest automated subsystems (AI verification, contract escrow) to lean human/custodial forms, and let them graduate on evidence.**

**The ~10, clustered (boundaries finalized in decomposition/innovation):**
- **Money:** (1) wallet linkage · (2) task funding + escrow-hold · (3) payout + fee · (4) refund — custodial, operator-released, TON-first.
- **Proof+Review:** (5) proof storage · (6) operator review console (proof + clarifier's expected outcome + approve/reject) · (7) verification-outcome → settlement + task-completion states.
- **Trust/Ops/Legal:** (8) operator role + admin surface · (9) identity floor + payout-approval · (10) platform ToS + money-notifications.

**How SV6 differs from SV1:** SV1 read "list 10 launch features." SV6 reframes it as **"name the thinnest real-money loop + its human-in-the-loop ops minimum, each piece in lean scaffold form"** — with two load-bearing decisions surfaced and one resolved structurally (custody → custodial) and one presented (launch-stance → controlled), TON-first justified on reconciliation+UX grounds, the 36 candidates compressed by the loop-closing principle, and every concept carrying a graduation trigger so the lean forms are honest scaffold rather than pretended end-states.

**Open (flagged, not resolved):**
- **launch-stance** — closed/invite beta vs capped-public real money (changes how heavy ToS/identity/payout-approval must be).
- **rail nuance** — TON-only vs TON+USDT vs USDT-on-TON.
- **real-vs-play money** — the most conservative option (a closed pilot with nominal/play value first) was raised by the risk perspective and is NOT dismissed.

---

## Telemetry

- **SV delta (SV1→SV6):** large — "list 10 features" → "thinnest real-money loop + human-in-the-loop ops minimum, lean scaffold with graduation triggers."
- **Perspective saturation:** the Risk, Technical, and Phase perspectives produced the biggest new anchors (custody fork, deposit reconciliation, graduation triggers); Resource/Ethical/Human largely confirmed + sharpened. Approaching saturation.
- **Ambiguity resolution ratio:** 6 collapsed (2 HIGH, 1 MED-HIGH, 1 HIGH, 1 HIGH, 1 LOW-MED-held-open); 3 flagged OPEN (launch-stance, rail nuance, real-vs-play money).
- **Anchor diversity:** all five types (constraints/insights/structural/principles/meaning-nodes) across six perspectives.
- **Failure modes watched:** Status-quo (n/a — nothing established being defended) · Premature-stabilization (custody fork tested with a real structural counter, not clicked) · Anchor-dominance (checked — custody fork is load-bearing but loop-closing principle + launch-stance are independent pillars; removing custody fork doesn't collapse the loop-grouping or the stance axis) · Perspective-blindness (the uncomfortable Risk perspective was the most generative) · Clean-resolution (Ambiguity 1 kept LOW-MED, not forced) · Self-reference (n/a — evaluating a product, not a discipline).
- **Verdict: PROCEED** to Decomposition (the ~10 concept boundaries + each concept's {launch form · lean alt · graduation trigger} are the decomposition's job).
