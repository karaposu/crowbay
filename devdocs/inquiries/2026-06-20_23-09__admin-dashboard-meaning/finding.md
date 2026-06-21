---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Admin Dashboard — the meaning layer

## Update (2026-06-21 — administrative roles + the four decisions resolved)

Two later inquiries changed what this finding commits to, **where it touches the dashboard's logic**. The body below is preserved as the original reasoning; this addendum reconciles it. The **center is unchanged** — the dashboard is still authority-over-the-loop (anti-god-mode), two faces (Worklist + State-of-the-World), authorities as ledger events. What changed: **who** wields the authorities, and that the four "open decisions" now have answers.

**1 — "The operator" splits into three administrative roles + member.** This finding wrote *the operator* as one person holding all four authorities (§4, §6). The roles inquiry (`devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md`) partitions that single flat tier into a **money-sensitivity diamond**, re-homing the authorities:

| authority (this finding) | now owned by | class |
|---|---|---|
| **verify** a proof ("approve jumper work") | **moderator** | WORK |
| **extract** attributes (§4's 4th, non-money act) | **moderator** | WORK (PII-tier still open) |
| approve / flag **task-admission** (new) | **moderator** | WORK |
| **release** payment (the treasury act) | **operator** | MONEY |
| **reverse** / resolve a dispute | **operator** | MONEY |
| **edit / cancel** a task | **operator** | MONEY |
| **see** total platform money; **add** money (faucet) | **admin** | PLATFORM |
| launch / jump (participation, no admin role) | **member** | — |

Dashboard-logic consequence: the Worklist queues are now **role-scoped** — verdict + extraction are the **moderator's**, release + dispute are the **operator's**, the faucet + total-money view are the **admin's**. §4 was right that verify and release are distinct acts; the roles model makes the distinction *structural* (different roles, not just different buttons).

**2 — Maker-checker graduates FORWARD → REALIZED.** §6 listed "release becomes maker-checker" as a *scaled* meaning ("with two people…"). The operator/moderator split now **realizes** it in the model: the role that approves the work (moderator) is structurally not the role that releases the money (operator). At solo scale the founder still holds every role, so this is **principle-now / enforced-at-first-hire** — the partition states the separation; the per-task runtime block (same user can't verify *and* release one task) and a **self-administration ban** (staff may participate but never administer their *own* task/jump) are deferred to the RBAC build.

**3 — The four open decisions (§7) are resolved:**
- **G1 release-wiring → configurable.** A per-task switch (`Task.auto_release`): auto-release on verdict, or hold for a separate operator release. The payment-release queue lists the tasks that aren't auto.
- **G2 dispute → operator-directed transfer.** The operator picks a **loss-bearer ∈ {system, jumper, launcher}** and a **beneficiary ∈ {jumper, launcher}**; resolution is a balanced compensating transfer (a DISPUTE_DEBIT/DISPUTE_CREDIT pair), never an edit — honoring this finding's center.
- **G3 system-wallet → a real account.** A reserved **system User** exists, so "the platform absorbs the loss" (the G2 loss-bearer `system`) is a real ledger position and the State-of-the-World reads against a real account. (G2+G3 resolved together, as §7 required.)
- **E1 lifespan → permanent.** The role model treats admin/operator/moderator as enduring staff roles — the "permanent authority-seat" reading.

**4 — Pointers.** Structural surface (the schema deltas — `auto_release`, the `Dispute` entity, the balanced transfer pair + `Payment.dispute_id`, the reserved system User): `devdocs/inquiries/2026-06-21_02-11__admin-dashboard-structural/finding.md`. Role partition + the two orthogonal axes (stored admin-role ⟂ per-action participation) + the read-tiering still-open (which reads are admin-only): `devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md`.

## Question

Crowdjump is a Telegram marketplace where task-posters ("Launchers") pay verified humans ("Jumpers") in crypto/points for digital tasks, proven by a screen-recording. Until the marketplace is big enough to justify automation (the user puts the line at ~250 tasks), a human does several jobs by hand: approving task proof-videos, extracting info from identity/attribute proof-videos, approving payments, and giving money back when there's a dispute — plus seeing the users (how much each made, how many tasks they did), open disputes, how busy the system is, and how much the system's wallet(s) hold.

The user asked for **"admin dashboard logic to enable visibility of all these things"** and, explicitly, to **"dive deep into this meaning layer only — how it should be."** So this inquiry answers ONE question: *at the meaning layer (not schema, not screens, not build steps), what IS the Crowdjump admin dashboard and what is it FOR?* The goal is a stable conceptual model — an essence, the operator's role, the taxonomy of what the operator sees and does, and a position on whether it all coheres into one thing — that a later structural-design inquiry can build on.

## Finding Summary

- **The dashboard is the Operator's Seat** — the single place one human performs the jobs the marketplace will later automate, and watches the money it moves. It is one coherent role, not a grab-bag of admin screens: every item the user listed is either *a decision the system parks for the human* or *oversight of the money the human guards*.

- **The deepest meaning of the operator:** the human is the *current performer of a role the automation will inherit*. Approving a proof video is the verdict an AI will later make; extracting attributes is what OCR/face-matching will later do; the dashboard is the manual stand-in for an automation backlog. This is why it doesn't simply get thrown away at 250 (see lifespan).

- **One inviolable principle (the model's center):** the dashboard is an **authority OVER the money loop, never a god-mode override OF it.** Crowdjump just built a settlement engine with hard guarantees (each jump settles exactly once; money is conserved; the ledger is append-only and never edited). Every operator money-action must be a *new, conservation-preserving event* routed through that ledger — never a row edit. "Give back the money" means *add a reversing entry*, not erase history. This principle protects the just-built code, not the founder's trustworthiness.

- **The dashboard has two faces NOW** (solo founder, internal "points" test currency):
  - a **Worklist** — the queue of decisions waiting for the human (proofs to verify, attribute-proofs to extract, payments to release, disputes to resolve); and
  - a **State-of-the-World** — oversight of the system's money and activity (who earned what, how busy it is, what the system's money-positions hold).

- **The operator wields three money authorities** — **verify** (rule a proof), **release** (pay out — a *treasury* act, meaningfully distinct from verifying the work), and **reverse** (resolve a dispute by adding a compensating entry). Plus a **fourth, non-money act** — **attribute-extraction** — which captures identity data, not money, and so sits *outside* the money invariant.

- **Lifespan is not "scaffold vs permanent" — it's both, split cleanly.** The Worklist *shrinks* as automation ships per decision-type (this is what "~250" really retires — the manual *basis* of each decision). The oversight and the authority-seat are *permanent*. The seat degrades gracefully: human-does-everything → human-reviews-exceptions → human-watches-dashboards-and-holds-the-veto. It never fully closes.

- **Four genuine decisions are deliberately left to the user** (the loop refused to invent them): how payment-release is wired; who absorbs a dispute loss and how disputes flow; whether a "system wallet" is a real account or just a named total; and whether the seat is truly permanent. These are explained below as the open decisions.

- **What to build first needs none of those decisions:** the read-only State-of-the-World and the Worklist for the *already-built* operator actions are buildable immediately.

## Finding

The user is standing up a money marketplace and, sensibly, doesn't want to automate trust before there's enough volume to learn from. So a human runs the loop by hand for a while. The question is what the tool that human sits at *is* — because naming it wrong (a pile of CRUD screens) leads to a sprawling, unsafe admin panel, while naming it right gives the later design a spine. The model below is that spine.

### 1. The essence: the Operator's Seat

The dashboard is **the seat of one role** — the human who is the marketplace's trust-and-settlement engine while that engine isn't yet software. Every capability the user named is a facet of that one role:

- approving proof videos, extracting attributes, approving payments, resolving disputes → these are *decisions the system parks for the human*;
- seeing users/earnings/task-counts, busyness, wallet holdings → these are *the human's oversight of the money loop they guard*.

The test that proves it's one role and not a bag: there is a clean rule for what belongs on the dashboard and what doesn't — *an item belongs if and only if it's a trust, settlement, or verification decision (or the oversight of one) that the human owns during the manual phase.* A bag-of-screens has no such membership rule. Marketing analytics, for instance, is excluded by it. (Four ways of emphasizing the same role — a control-room "where I act," a trust-and-safety console "where I protect," an observability surface "where I see," a money-authority "where I settle" — are not four rival definitions; they're four angles on the one seat.)

The *deepest* version of this: the operator is **impl #1 of a role the automation will re-implement.** Approving a proof is the verdict an AI criterion will later render; extracting attributes is what an OCR/face pipeline will later do. The dashboard is, quite literally, the manual implementation of the automation backlog. (This is a meaning, not yet an architecture — the later structural inquiry decides how literally to take "interface.")

### 2. The center: authority over the loop, never god-mode

This is the load-bearing constraint, and it's grounded in code that exists *today*. Crowdjump's settlement engine guarantees: each jump settles exactly once (a database unique-key enforces it); money is conserved (the sum released never exceeds the amount held); and balances are *derived* from an append-only ledger of payment rows that is never edited in place.

A dashboard that "approves payments" or "gives money back" by reaching in and editing the ledger would silently destroy those guarantees — regardless of how trusted the operator is. So the meaning of every operator money-action is fixed: **it is a new event appended to the same ledger, preserving conservation.** Concretely, "give the Launcher their money back on a dispute" cannot mean *un-pay the Jumper by deleting a row*; it can only mean *add a compensating reversal entry.* The dashboard's entire money-power is emitting valid events — exactly the power the future automation will have. (Note this is about protecting the ledger's correctness, which is real now — not about distrusting the founder, which is a future concern; see the audit trail under "forward.")

### 3. The two faces (what the operator perceives), NOW

**The Worklist** is the operator's inbox: queues of decisions the system has parked. Each entry is one parked decision — a proof awaiting a verdict, an attribute-proof awaiting extraction, a payment awaiting release, a dispute awaiting resolution. Because each entry is a job the automation will later own, the Worklist doubles as the *record of what to automate* — operating it by hand is how the requirements for the eventual automation get written.

**The State-of-the-World** is the operator's situation board: standing projections over the ledger — who the users are and what they've earned and done, how busy the system is, and the system's money-positions. Crucially, none of this is new stored data; it is all *derived* from the existing payment rows. Its real question is **solvency** — not "what are the balances" but "can the platform cover what it owes?" — which is why the money-positions matter.

### 4. The authorities (what the operator may do)

Three of them move money and therefore route through the ledger under the god-mode constraint:

- **Verify** — rule a submitted proof. (This already exists in code, as the operator verdict that triggers settlement.)
- **Release** — pay the money out. This is a *distinct* authority from verify: confirming the work was done ("is this proof good?") is a different judgment from releasing the funds ("pay now?"). The user listing "approve payments" *separately* from "approve proof videos" is the evidence they mean two distinct acts — a control over *when* money leaves the system (a treasury authority).
- **Reverse** — resolve a dispute by adding a compensating entry that makes the wronged party whole, never by editing history.

And one that does **not** move money, and so sits outside the money invariant:

- **Extract attributes** — type in the identity facts read from an identity proof-video. This is a data-capture authority (it writes verification data, not ledger rows). The model flags it explicitly so the later design doesn't accidentally force it into the money frame — it shares the Worklist with the money authorities but is a different *kind* of act.

### 5. Lifespan: the seat degrades, it doesn't die

"Until ~250 tasks" describes when the *manual basis* of decisions retires (when an AI can render the proof verdict, the human stops eyeballing every video), **not** when the dashboard closes. The authority-seat and the oversight are permanent — a money marketplace always wants a human able to see whether it's solvent and to hold a veto, and that need grows when the currency is real. So the dashboard degrades gracefully along one path: *human does every decision → human reviews only the exceptions the automation flags → human watches the dashboards and holds the veto.* Automation-coverage grows; the seat endures.

### 6. The "forward" half (what graduates at scale / real money / a second operator)

Three meanings are real but **not yet primary** for a solo founder on test currency — they become primary later, and the model names them so the design leaves room (a seam), not so they get built now:

- **The audit trail becomes a co-equal third face.** The operator is the most powerful actor in the system, so at scale (real money, regulators, or a *second* operator who isn't the owner) the operator's own actions need to be visible and accountable. This is grounded — the code already records an audit event on each operator action — so today it's the founder's own evidence-and-undo log (and the evidence substrate a dispute needs); it *graduates* to a full accountability face when there's more than one operator or real money on the line.
- **Release becomes maker-checker.** With two people, "the person who confirms the work" and "the person who releases the funds" should be different people — a standard fraud control (separation of duties). With one founder, the meaning is just "verify and release are two authorities"; the two-person form is the scaled version. **[Update: now *realized* in the model — the operator/moderator role split makes "confirms the work" (moderator) and "releases the funds" (operator) structurally different roles. See the Update at top.]**
- **The human becomes an exception-reviewer** rather than the doer of every decision (the lifespan endpoint above).

### 7. The four open decisions (left to the user, by design)

**[Update (2026-06-21): all four are now resolved — G1 configurable · G2 operator-directed transfer · G3 real system account · E1 permanent. The historical reasoning below is preserved; see the Update at top.]**

The loop deliberately did not invent answers to these — they are real choices, and three of them are coupled:

1. **Release wiring (G1).** Does ruling a proof "verified" *automatically* release the payment, or is releasing a *separate* button the operator presses? The meaning (release is its own authority) is settled; the wiring is a real engine-behavior choice. (This aligns with an earlier project decision to *not* auto-release at launch — to require explicit approval.)
2. **Dispute resolution (G2).** When the operator gives money back, *who absorbs the loss* — the Jumper (claw it back from their balance, which goes negative/into debt if they already withdrew) or the platform (it eats the loss)? And what is a dispute's lifecycle (who can open one, in what window, against held vs already-paid money)?
3. **System wallet (G3).** Is a "system wallet" just a *named total* derived from the ledger (escrow pool / revenue / float — fine for the test phase), or a *real account entity* (needed if the platform absorbs disputes, and when real crypto arrives)? **G2 and G3 are coupled:** "the platform absorbs disputes" only works if a real platform account exists. So they should be decided together, the account question first.
4. **Lifespan intent (E1).** The model resolves this toward "permanent authority-seat"; the user should confirm that, versus intending a strictly throwaway ≤250 tool.

## Next Actions

These come from the inquiry's onward route-map (`routelister.md`, kept in this folder). The meaning is fixed; these are what to do with it.

### MUST
- **What:** Build the read-only **State-of-the-World** (users + earnings + task-counts, busyness, money-positions) as derived views over the existing ledger.
  **Who:** a backend build task (a future structural/implementation inquiry).
  **Gate:** ready now — observable: it has zero dependencies on the four open decisions.
  **Why:** it's the largest chunk of the user's "visibility" ask and is unblocked (pure reads); it's the literal answer to "what to build first."
- **What:** Build the **Worklist for the already-built authorities** — the proof-verdict queue and the attribute-extraction queue.
  **Who:** a backend build task.
  **Gate:** ready now — observable: the verdict and attribute-extraction actions already exist in code, just without a queue/console.
  **Why:** it surfaces the manual jobs the user named as "extremely important," at near-zero cost (the actions exist headless).
- **What:** Resolve the **release-wiring decision (G1)** — auto-release on verdict, or a separate release gate.
  **Who:** the user (a product/engine-behavior decision).
  **Gate:** condition-bound — before the payment-release part of the Worklist is built.
  **Why:** it's small, it unblocks the payment queue, and it sets how hard disputes are (held money is easy to reverse; already-paid money is the hard case).

### COULD
- **What:** Open the **structural-layer inquiry** — what the dashboard exposes (schema / views / the seat's surface), carrying the NOW/FORWARD split in.
  **Who:** a `/traverse`-style design inquiry (the next layer in the planned Meaning → Structural → Process sequence).
  **Gate:** condition-bound — after the user confirms the meaning model (see the lifespan/E1 confirmation).
  **Why:** turns this meaning into a buildable surface.
- **What:** Sharpen the taxonomy so **attribute-extraction is treated as a 4th, non-money act**, not folded into the money authorities.
  **Who:** the structural-layer inquiry.
  **Gate:** observable — when the structural model is drafted.
  **Why:** prevents the design from mis-modeling identity-data capture as a money action.
  **Depends-on:** MUST item "build the Worklist" only loosely; this is a modeling note for the structural layer. Not gated.

### DEFERRED
- **What:** Develop the **dispute model (G2)** and the **system-wallet model (G3)** together (lifecycle + loss-bearer + whether a real platform account exists).
  **Gate:** revival — when real money (crypto) is near, or when the first dispute is imminent; on the test-currency solo phase there are no disputes yet.
  **Why (if revived):** it's the biggest new concept and it's where the money invariant gets its hardest test (reversing already-paid money).
- **What:** Build the **operator-accountability (audit) face** and **maker-checker** release.
  **Gate:** revival — when a second operator (a non-owner hire) joins, or real money + external scrutiny arrive.
  **Why (if revived):** the operator is the most powerful actor; at that point making them accountable stops being optional.

## Reasoning

The model is the surviving answer after the inquiry's critique tested it against the user's actual situation (a solo founder, on test currency, with no disputes yet) and the real code state.

**What survived cleanly.** The single-role essence (Operator's Seat) survived the strongest objection — "it's really just a bag of admin screens; the unification is gold-plating." It survived because the unification *earns its place*: it supplies the membership rule that explains why these items cohere and others don't, and it explains the lifespan and the safety constraint. A bag-model explains none of that. The god-mode constraint survived the objection "you're defending against operator-fraud that doesn't exist for a solo founder" — because its real job is protecting the just-built ledger guarantees (which exist now), not policing the founder (which is a future concern). And the meaning "give-back-money = a compensating entry, never an edit" survived as the only form that doesn't corrupt the append-only ledger.

**What was refined (not killed).** Three ideas were correct but were stated *ahead of their time* and got right-sized into a NOW/FORWARD split:
- The sharpest framing of the essence ("the human is impl #1 of a swappable decision-emitter interface") is the right deep insight but leans into architecture language that's a notch past the "meaning only" the user scoped; the finding keeps the insight ("the seat the automation grows into") and softens the vocabulary.
- The audit trail was proposed as a co-equal third face; for a solo founder who is the only operator, that's premature, so it was demoted to "present as the founder's own evidence/undo log; graduates to a full accountability face with a second operator or real money."
- "Maker-checker / separation of duties" needs two people; with one founder it was reframed to its solo-scale meaning ("verify and release are two distinct authorities").

**What was deliberately not decided.** The reserve-wallet idea (fund a platform reserve from a slice of commission to absorb disputes) is an elegant way to resolve the coupled dispute/wallet decisions in one move — but it's a financial-architecture *choice*, so the loop presents it as *one option* and keeps the decision open. The same discipline applied to all four open decisions: the inquiry's job at the meaning layer was to make the choices *clear and their couplings visible*, not to make them.

**Nothing was killed outright** — the candidate model had no fatal flaw; its only systematic issue was presenting scaled-up meanings as present ones, which the NOW/FORWARD split fixes.

## Open Questions

**[Update (2026-06-21): the Blocked and Refinement-Trigger items below are now resolved — G2/G3 were decided on points with a real system account; G1 is configurable; E1 is confirmed permanent. Preserved as the historical state at conclusion; see the Update at top. The one item that remains genuinely open is the role model's read-tiering / KYC-extract-PII-tier, tracked in the roles finding.]**

### Blocked
- The **dispute model and system-wallet model** (the coupled G2/G3 decisions) cannot be meaningfully finalized until it's clear whether real money is in play — on test currency there are no disputes to design against. Decide the platform-account question (G3) first; it gates the dispute loss-bearer options (G2).

### Refinement Triggers
- **Release wiring (G1)** re-opens the moment the payment-release Worklist is built — that's when "auto-release vs separate gate" must be answered.
- **The audit-trail-as-co-equal-face** and **maker-checker** re-open when a *second operator* (a non-owner) joins or when the currency becomes real — at that point the operator-accountability face stops being optional.
- **Lifespan intent (E1):** the model assumes a permanent authority-seat; if the user confirms they want a strictly disposable ≤250 tool instead, the lifespan half of the model re-opens.

### Research Frontiers
- Using the accumulated Worklist decisions as the **training corpus for the eventual automation** (the AI criterion that replaces the human verdict) — a real possibility the model surfaces, but one that needs its own investigation well beyond this inquiry.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
there are things we do manually till we reach to 250 tasks
approving task proof videos
extracting info from attribute proof videos. 

and these are extremely important concepts for this bot to work. 

and also I would like to be manually approve payments, see the users and how much they made, how many tasks they done. Also opened disputes
also when there is dispute, i would like to be able to give back the money as well. 

also how busy the system is, how much coins/points system wallet have (probably we will have multiple wallets)

So we need a admin dashboard logic to enable visibility of all these things.  And it is extremely importnat.

lets dive deep into this meaning layer only, how it should be
```

</details>
