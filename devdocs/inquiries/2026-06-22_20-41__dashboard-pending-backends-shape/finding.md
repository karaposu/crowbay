---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: dashboard pending-backends shape

## Question

The Crowdjump staff dashboard (`fe-admin/`, a vanilla-JS ops console for the founder/operators) has four sidebar sections whose backend does not exist yet, so each renders a "backend pending" placeholder: **Tasks**, **user-detail** (the per-user drill-down), **Disputes**, and **Staff & Roles**. The question: *dive deep into these four pending backends and determine, per backend, its **shape** (the endpoints, the response schema, the service, any new entity) and **what's needed to make it active** (the build steps, dependencies, cost, and when).*

The goal is **determine-the-shape, not build** — turn four placeholders into a buildable plan, consolidating prior designs (the dispute model, the role-authority seam) rather than re-opening them, and being honest about which are cheap-now versus deferred.

## Finding Summary

- **The four backends are not four comparable jobs — they fall into three KINDS, and the KIND predicts the shape and the cost.** A **read-view** (Tasks, user-detail) adds only an endpoint + schema + service, mirroring an already-built pattern. A **new-flow** (Staff & Roles invite/grant) adds a few endpoints on an already-built seam. A **new-entity-plus-action** (Disputes) adds a database table, ledger vocabulary, and a money operation.

- **Cost and timing are two different things that only look like one.** What a backend *costs* to build is set by its KIND. *When* to build it is set by whether there is anything for it to act on yet — its "referent." The read-views are needed now (the founder triages tasks and users daily); Staff & Roles has no referent until the first hire; Disputes has no referent until the first real dispute (and at the current test-currency scale, there are none).

- **Build the two read-views now.** `GET /admin/tasks` + `/admin/tasks/{id}` and `GET /admin/users/{id}` mirror the existing `list_users` service almost line-for-line. They de-placeholder three dashboard sections (Tasks, user-detail, and — as a bonus — showing each user's staff role), have a live referent, and carry no new state. This is the headline now-work.

- **The single genuinely-hard piece is one money operation, and even it is well-precedented.** Across all four backends, the only artifact that is not a read-view or a near-copy of existing code is the "reverse a paid-out dispute" ledger event. And even that rides an existing balanced-pair template (the commission-credit pattern) plus a platform account already in the schema. So the deferred work is mostly near-copies plus one isolated, well-precedented nucleus — not a wall of new systems.

- **The Disputes backend has a cheap first increment that ships without any money mechanics.** A `Dispute` table + a "record a claim" action + a worklist lane is a pure **claim-ledger** — the operator logs and views disputes; the money is handled by hand. This de-placeholders the Disputes tab at near-read-view cost, deferring the expensive resolve logic.

- **Staff & Roles is a bolt-on at the first hire.** The invite reuses the existing email-token machinery; accept-invite mirrors the existing password-reset; role-grant writes a column that is already built and already wired into the permission system. One event (the first hire) activates the whole cluster with no dashboard rework.

- **The deliverable is four trigger-keyed build-cards** — each naming the backend's KIND, its shape, what it reuses versus adds, the event that activates it, and how to verify it's done. The cards are in the Finding below.

## Finding

### Why this question exists

The dashboard's design and its read-spine are already built: the founder logs in, sees a Board (system overview) and an Inbox (the verdict / extraction / release worklists), and acts on items. Four sidebar sections, though, point at backends that were never written, so they show placeholders. Rather than build them blindly, this inquiry pins down each one's exact shape and the work to activate it — so building later is unblocked, and so the cheap, useful ones can be told apart from the expensive, premature ones.

The key realization that organizes everything below: **the four are not equal.** Reading them as "four endpoints to build" hides that two are trivial mirrors of existing code, one is a few near-copies on a ready seam, and only one touches genuinely-new money mechanics. The structure that makes this legible is two axes.

### The two axes (the spine)

**Axis 1 — cost follows KIND.** Every backend is one of three kinds, and the kind tells you what it costs:

- **read-view** (cheapest) — a read-only list/detail endpoint over data that already exists. It mirrors the built `list_users` service (the existing `GET /admin/users` list), which returns a page of rows plus a total count, with per-row aggregates computed by sub-queries. Building one means "write the analog of a function that already exists." *Tasks* and *user-detail* are read-views.

- **new-flow** (moderate) — a few new endpoints that ride machinery that is already built. *Staff & Roles* is a new-flow: an invite + accept-invite + role-grant sequence over the existing auth-token system and the already-built `User.role` column.

- **new-entity-plus-action** (most expensive) — a new database table, new ledger vocabulary, and a money operation. *Disputes* is the only one.

**Axis 2 — timing follows the referent, not the cost.** When to build a backend is set by whether something exists for it to act on — not by how cheap it is. This matters because the two axes can disagree: the Disputes *worklist lane* is a cheap read-view, yet it is timed late (it reads a table that does not exist until disputes are real). If timing tracked cost, you would build the lane now; you cannot (no table) and should not (no disputes). So:

- **NOW** — the read-views. The founder triages tasks and users every day; the referent is live.
- **FIRST HIRE** — Staff & Roles. There is no second person to invite or assign a role to until then.
- **FIRST REAL DISPUTE** — the Disputes resolve mechanics. At the current scale (the platform runs on throwaway test "points," not real crypto), no one is contesting verdicts.

The rest of this finding is the four build-cards, ordered by timing.

---

### Build-Card 1 — Tasks (read-view · NOW)

- **KIND:** read-view (cheapest).
- **Shape:**
  - `GET /admin/tasks` → a page of `TaskRow` + total count. `TaskRow` = id, description, status, total budget, per-jumper earn, slots-filled (a `COUNT(jumps)` sub-query), category, created-at, owner. Operator-gated.
  - `GET /admin/tasks/{id}` → `TaskDetail` = the task's full fields + its jumps (each with status and jumper) + its settlements (the payout/refund rows).
- **Reuses → adds:** REUSES the `list_users` pattern (page+total+sub-query-aggregates) and the existing `Task` / `Jump` / `Settlement` tables → ADDS only the two endpoints + their schemas + the service (a near-copy of `list_users`).
- **Activation trigger:** NOW (live referent: daily task triage). No dependencies.
- **Verify:** both endpoints return the page/detail shape; operator-gated; the detail joins jumps + settlements correctly. Note: the `Settlement` table is thin (it records outcome + jump + timestamp, not amounts — amounts live in the payment ledger), so "settlements" shows outcome and timing; full amounts need a payment-ledger join (a build-time grain choice). Do **not** wire the UI to the vestigial `disputed` task-status — the real Dispute table (Card 3) supersedes it.

### Build-Card 2 — user-detail (read-view · NOW)

- **KIND:** read-view (cheapest).
- **Shape:** `GET /admin/users/{id}` → `UserDetail` = the existing `UserRow` fields (balance, earned, tasks-done, tasks-launched) + the user's **role** + their jumps + their payments/balances + their verifications. The list endpoint `GET /admin/users` already exists; only this per-user drill-down is missing.
- **Reuses → adds:** REUSES the same per-user aggregates `list_users` already computes, for one user → ADDS the detail endpoint + schema, and a `role` field on the user rows (this is the "show who is what staff" piece — see the role display-versus-grant split below).
- **Activation trigger:** NOW. No dependencies.
- **Verify:** returns the user + their child collections; operator-gated; the **verifications block is metadata-only** — it shows verification names and the queryable attributes, never the encrypted KYC bytes (mirroring the existing proof-row precedent, which serves metadata only). The `role` field must render gracefully for non-staff users, whose role is null → show "—".

> **The role display-versus-grant split.** "Staff & Roles" is not one piece. *Showing* who holds which role is a read — a `role` field on the user rows, shipped here in Card 2, NOW. *Granting* a role is a write — deferred to Card 4. They cut cleanly at the `User.role` column (this card reads it; Card 4 writes it). So a fragment of staff-management ships immediately with the read-views, and only the invite/grant flow waits for the first hire.

### Build-Card 3 — Disputes (new-entity-plus-action · staged)

This is the only expensive backend, and it decomposes into a cheap first increment plus deferred resolve mechanics.

- **KIND:** new-entity-plus-action.

- **Increment 3a — the claim-ledger (cheapest dispute increment; shippable independently):**
  - **Shape:** a `Dispute` table (dispute-id, jump-id, opener, claim, regime, outcome, status, created-at) + a "record a claim" create action + `GET /admin/worklist/disputes` (the lane, a read-view over the new table).
  - **What it does:** the operator records a dispute and sees the lane. **No money mechanics at all.**
  - **Money-safety is asymmetric — this is the load-bearing correctness note.** The settlement engine enforces that each jump settles exactly once (a paid-out OR refunded, never both, never twice — guarded by a unique constraint on the jump). So for a dispute on a jump whose money is **still held**, the founder resolves it by hand through the existing release/refund paths (those paths are still open). For a dispute on a jump that was **already paid out**, there is no manual clawback — the settlement is spent. At the current test-points scale this is fine: the founder records the claim and the platform **absorbs** the loss (the schema already has a reserved "system" account whose documented role is "the counterparty for platform-absorbed dispute losses"). The claim-ledger writes no payment rows, so it never violates the ledger's invariants. The asymmetry is the reason the expensive resolve logic can wait.

- **Increment 3b — DEFLECT-resolve (deferred; cheap):** resolve a still-held dispute in-app by re-ruling through the existing release/refund code. Reuses built code; lands opportunistically.

- **Increment 3c — REVERSE-resolve (deferred; the one genuinely-hard piece):** reverse a paid-out dispute by firing a compensating, dispute-keyed counter-event on the existing double-entry ledger. **This is the single artifact in the whole inquiry that is genuinely new** — but even it is well-precedented: it copies the existing balanced commission pair (a −1 charge to one party + a +1 credit to the system account) and uses the already-existing system account as the counterparty. It also adds a `resolve_dispute` permission (the permission enum has no such value yet) and new `DISPUTE_*` ledger-type values (to be enumerated at build time).

- **Reuses → adds:** REUSES the worklist read pattern (3a), the built release/refund paths (3b), and the ledger's balanced-pair template + system account (3c) → ADDS the `Dispute` table, the `DISPUTE_*` ledger types, and the `resolve_dispute` permission.
- **Activation trigger:** 3a can land opportunistically; 3b/3c at the first real dispute (and 3c specifically at real-money scale, where absorbing a loss stops being acceptable). The resolve action decides DEFLECT-versus-REVERSE at run time by reading the jump's money-state (held versus paid).
- **Verify:** the table's regime/outcome fields realize the prior dispute design (held→deflect / paid→reverse; the three outcomes reject / system-absorbs / claw-back-capped); REVERSE rides the existing ledger, not a parallel one; the resolve action is permission-gated.

### Build-Card 4 — Staff & Roles (new-flow · FIRST HIRE)

- **KIND:** new-flow (moderate).
- **Shape:**
  - `POST /admin/invite {email, role}` — creates a shell user (role set, no password yet) and emails an invite token.
  - `POST /auth/accept-invite {token, password}` — the invitee sets their password; the role is already on their row.
  - `POST /admin/users/{id}/role` — an admin grants/changes a role (writes the built `User.role`).
  - **the MIGRATE** — switch the per-action permission checks from the hard-coded operator-id list to capability checks (the deferred phase-2 of the role-authority work).
- **Reuses → adds:** REUSES the existing auth-token machinery (the token-purpose enum + the token-to-user resolver + the password-reset endpoint, which accept-invite mirrors), the existing emailer, and the already-built `User.role` column wired into the permission system → ADDS the three endpoints + a new invite token-purpose + the MIGRATE.
- **Why its own endpoint, not an overload of register:** the invite is its **own** endpoint that *reuses* the token machinery — it does **not** overload the member `register()` function. The reason is that `register()` assigns no role and sends a member email-verification an invite should not trigger (the invite sends an invite instead); a staff invite needs role-assignment + the invite token-purpose + the invite email template. (It is *not* because of a wallet side-effect — member balances are computed from the ledger, so creating a user seeds no wallet.)
- **Activation trigger:** the first hire — one event flips the whole cluster on. The dashboard already gates its UI on capabilities that re-source from `User.role`, so activating this needs zero UI rework (a true bolt-on). The named dependency is the role-authority MIGRATE.
- **Verify:** an invited user activates via the reused token path with their role assigned; a granted role changes that user's capabilities with no UI change; the per-action gates read capability, not the operator-id list.

### The headline

After the read-views and the near-copies and the claim-ledger are accounted for, exactly **one** genuinely-new, genuinely-hard artifact remains — the reverse-a-paid-dispute ledger event — and it is the most-deferred item (no referent until real money). So "what's needed to make these four active" is not "build four backends." It is: **build one read-view pattern now (it covers three sections), keep three near-copies plus a claim-ledger as trigger-keyed cards, and isolate the one real money event for last — when there is finally a dispute to exercise it.**

## Inherited Commitments Re-test

This inquiry consolidates prior designs (a Synthesis Trigger was declared). Each inherited commitment was re-tested against the live code, not absorbed.

- **Commitment:** the dispute model routes by money-state into DEFLECT (held → re-rule) versus REVERSE (paid → a compensating counter-event), with a three-outcome fault model (reject / system-absorbs / claw-back-capped).
  - **Source:** `devdocs/inquiries/2026-06-21_16-01__dispute-model-meaning/finding.md`.
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised. The routing is not only valid, it is **code-enforced**: the settlement engine's unique-per-jump constraint *is* the held-versus-paid boundary (a held jump has no settlement row, so release/refund is open = DEFLECT; a paid jump has one, so re-settlement is blocked = REVERSE needs the counter-event). The frame revision: the prior treated the regime as a design choice; it is actually forced by the ledger's exactly-once invariant.
  - **Evidence:** `services/settlement.py` enforces exactly-once per jump (a unique constraint on `jump_id`); `Settlement(jump_id UNIQUE, outcome ["payout"|"refund"])`.

- **Commitment:** the REVERSE mechanics are a dispute-keyed balanced pair on the existing double-entry ledger, using a reserved system user as counterparty.
  - **Source:** `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md`.
  - **Re-test status:** RE-TESTED — commitment confirmed (strengthened). The mechanic has an exact in-code template: the `COMMISSION` (−1 to the jumper) + `COMMISSION_CREDIT` (+1 to the system) balanced pair. The system user already exists and its code comment names the use case: "the counterparty for platform-absorbed dispute losses."
  - **Evidence:** the `PaymentType` enum (`COMMISSION` / `COMMISSION_CREDIT`); `user.py` (the reserved system account, comment naming dispute-absorption). Caveat: the `DISPUTE_*` ledger-type values are not yet in the enum — a build-time add, correctly deferred.

- **Commitment:** the staff invite/grant rides the built role-authority seam (`User.role` + the capability re-sourcing), and the per-action gating MIGRATE is the deferred phase-2.
  - **Source:** `devdocs/inquiries/2026-06-21_21-40__deferred-role-authority-backend/finding.md`.
  - **Re-test status:** RE-TESTED — commitment confirmed. accept-invite assigns the built `User.role`; role-grant writes it; the capability resolver already re-sources from it; the invite reuses the confirmed token machinery (`TokenPurpose` + the token-to-user resolver + the password-reset precedent).
  - **Evidence:** `auth_service` (the token machinery + `reset_password`); the built `User.role` enum + the capability re-sourcing.

- **Commitment:** the read-views mirror the built `/admin` read pattern (page+total + sub-query aggregates + a row schema + operator-gating).
  - **Source:** the built `/admin` surface — `src/services/admin.py`, `src/routers/admin.py`, `src/schemas/admin.py`.
  - **Re-test status:** RE-TESTED — commitment confirmed. `list_users` returns `(rows, total)` with per-row sub-query aggregates; the worklist services share the shape; `UserRow` is the row-schema precedent. `TaskRow` / `TaskDetail` / `UserDetail` mirror it exactly.
  - **Evidence:** `services/admin.py` (`list_users` signature + aggregates); `schemas/admin.py` (`UserRow`).

## Next Actions

### MUST

- **What:** Build the two read-view backends — `GET /admin/tasks` + `/admin/tasks/{id}` and `GET /admin/users/{id}` — mirroring `list_users`, with the `role` field on the user rows.
  - **Who:** backend (the `/admin` service + router + schemas).
  - **Gate:** NOW (no dependency; live referent).
  - **Why:** de-placeholders three dashboard sections at near-zero cost; gives the founder browser-based task/user triage.

- **What:** Wire each built endpoint's `fe-admin/` placeholder to a live pane (the thin frontend tail).
  - **Who:** `fe-admin/` (the dashboard client).
  - **Gate:** per backend, once its endpoint lands.
  - **Why:** an endpoint is not "active" in the dashboard until its pane renders real data.

### COULD

- **What:** Build the Disputes claim-ledger increment (the `Dispute` table + a record-claim action + the worklist lane), with **no** resolve mechanics.
  - **Who:** backend.
  - **Gate:** opportunistic — whenever a record of disputes is wanted.
  - **Why:** de-placeholders the Disputes tab at near-read-view cost; the money is handled by hand (held → manual release/refund; paid → record-and-absorb), safe at test-points scale.

- **What:** Name "the admin read-view pattern" in the codebase so the read-views are visibly the same shape.
  - **Who:** backend (a doc-comment or a thin shared helper).
  - **Gate:** when building the read-views.
  - **Why:** legibility at zero abstraction cost. Do NOT build a generic list-factory at three-to-four instances — copy-pastes beat a premature framework; the factory is a graduation only if the admin list count grows past roughly five.

### DEFERRED

- **What:** Staff & Roles (invite + accept-invite + role-grant + the MIGRATE).
  - **Gate:** the first staff hire.
  - **Why (if revived):** real multi-staff operation; a bolt-on on the built role seam with zero UI rework.

- **What:** Disputes resolve mechanics — DEFLECT-resolve (cheap, reuses built code) then REVERSE-resolve (the one new money event + the `DISPUTE_*` types + the `resolve_dispute` permission).
  - **Gate:** the first real dispute for DEFLECT; real-money scale for REVERSE (where absorbing a loss stops being acceptable).
  - **Why (if revived):** automated in-app dispute resolution; the hard part, but well-precedented (the balanced-pair template + the system account already exist).

## Reasoning

The map survived adversarial critique with four claims confirmed and two refined; no claim was killed.

**The cost-versus-timing two-axis spine SURVIVED** against the objection that it over-engineers a simple "build cheap stuff now, defer the rest." The decisive evidence is an internal counter-example: the Disputes worklist lane is a cheap read-view yet must be timed late (it reads a table that does not exist), so a one-axis cost-equals-timing model gives the wrong order. The second axis (referent-existence) is the minimum needed to not mis-order. It is presented plainly here rather than as heavy theory.

**The "one genuinely-hard piece" assembly claim SURVIVED, sharpened.** The objection — that calling the reverse-dispute event "the one hard thing" might under-rate the others or over-rate it — actually strengthened the claim: the reverse event is the one new money mechanic AND it rides an existing balanced-pair template plus an already-schema'd system account, so it is the hard part but not from-scratch. The honest caveat: "near-copy" is not zero-effort — the near-copies still need wiring, tests, and the frontend tails.

**The claim-ledger-first move was REFINED** (this was the sharpest claim and carried a re-test flag). The objection landed a real correction: "handle the money by hand" is not uniform. The settlement engine's exactly-once constraint means a *held* dispute can be released/refunded manually, but a *paid* dispute cannot be re-settled — there is no manual clawback. The refinement: state the money-safety as asymmetric (held → manual path; paid → record-and-absorb until the reverse mechanics exist), which is safe at test-points scale because the loss is absorbable and the absorb-counterparty already exists. The claim-ledger writes no payment rows, so it never violates the ledger invariants.

**The invite side-effect caution was REFINED.** The original justification — "don't overload register, it seeds a wallet a staff shell mustn't inherit" — is wrong: balances are computed from the ledger, so creating a user seeds no wallet. The own-endpoint conclusion still holds, for the correct reasons: register assigns no role and sends a member email-verification an invite should not trigger.

**The read-view dominance and the right-sizedness of the inquiry both SURVIVED.** The read-view pattern genuinely covers most of the surface (three sections now via Tasks + user-detail + role-display, plus the dispute lane later on the same pattern). And the seven-discipline depth was justified by load-bearing structure a one-paragraph answer would have missed — most importantly the held-versus-paid money-safety asymmetry, which prevents a money-stuck misconception, and the display-versus-grant split, which lets a staff-management fragment ship immediately.

**Rejected alternatives (from the innovation pass):** *Build all four now* was rejected — Staff & Roles and Disputes have no referent at the current scale, so building the reverse money-code now means maintaining untested ledger logic through schema churn before first use. *Don't build the read-views (the Board + Inbox is enough)* was rejected — the founder triages daily, the read-views are cheap, and they have a live referent. *Instrument the triggers (a self-serve "request access" / "dispute this" UI)* was rejected as over-engineering for a solo founder who knows when they hire and when someone complains.

## Open Questions

### Blocked
- The exact `DISPUTE_*` ledger-type values cannot be enumerated until the reverse-resolve increment is built (deferred to real-money scale).

### Refinement Triggers
- **Dispute claim-intake** (operator-files-on-behalf versus a member-initiated "dispute this" endpoint) re-opens at real-money scale, where founder-mediated intake stops scaling. Held operator-only at launch.
- **The read-view list-factory** re-opens when the admin read-view count grows past roughly five endpoints; until then, copy-paste is the cheaper-correct choice.
- **The claim-ledger's record-and-absorb policy for paid disputes** re-opens at real-money scale, where absorbing a loss is no longer acceptable and the reverse-resolve mechanics become required.

### Monitoring
- The exact schema field grain for `TaskDetail` / `UserDetail` / `Dispute` is left to build-time; settle each when its endpoint is written.
- Whether the two read-views ship as one batch or Tasks-then-user-detail is immaterial (both are now-stage, parallel, no dependency).

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
u said
and should I build the placeholder backends (e.g. a simple /admin/tasks list) as I go, or leave those as placeholders
  until you say?


i think lets dive deep into these backends and determine their shape and what needs to done to make them active,
```

</details>
