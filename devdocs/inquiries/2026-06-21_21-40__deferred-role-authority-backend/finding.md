---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: the deferred role-authority backend (User.role + the registry + the enforcement swap)

## Question

Crowdjump is a Telegram marketplace where staff oversee a money loop through a separate web dashboard. Today, "who is staff" is a single flat list of user IDs in config (`OPERATOR_USER_IDS`) — there are no roles. Earlier work built a **capability layer** (a `/auth/me` endpoint that hands the UI a set of capabilities like `release_payment`; a function `capabilities_for(user)` that computes that set; and a deliberate note that this function is the one place to swap later). That work explicitly **deferred** the real role system to "the first staff hire."

This inquiry opens that deferred work (route R4 from the dashboard-UI design) and asks: **what should the role-authority backend be?** — the role schema (`User.role`), the role→capability registry, the enforcement mechanism (`require_role` / `require_capability`), and the migration off the flat list. The goal is to fix the **design** so the eventual build (at first hire) is correct; the build itself stays deferred.

## Finding Summary

- **The whole thing is not "add RBAC" — it is "re-source one function."** The earlier capability layer left a seam: `capabilities_for(user)`. Today that function returns "everything" for anyone on the flat operator list. The role system is, at its core, that one function reading a **role column + a small lookup table** instead of the flat list. Everything else follows.

- **The swap is astonishingly contained — verified against the code.** `capabilities_for` has **exactly one caller**: the `/auth/me` endpoint. So swapping it makes the dashboard's `/me` and the entire UI role-correct, and touches **nothing else** on the read side.

- **A coupling the design process initially got wrong — and the code corrected.** An intermediate step claimed "swapping the function would lock out the money-path gates (verify, release, faucet) because they call it." The code says otherwise: those five gates read the flat list **directly** — they don't call the swapped function at all. So the swap **cannot** affect them. This correction makes the whole plan safer and simpler than first thought.

- **The schema is one nullable enum, not a permissions framework.** `User.role` ∈ {admin, operator, moderator}, or `None` for a non-staff user (members are Telegram users, never staff). One role per person. The `is_system` flag (the platform's own reserved account) stays separate — it is not a staff role.

- **The registry is a small in-code table — the sister of one that already exists.** A `ROLE_CAPABILITIES` dictionary maps each role to its capabilities (admin gets all; operator gets the money capabilities; moderator gets the work capabilities). It is the mirror image of the already-built action→capability map, and composing the two gives the full "role → capabilities → actions" chain.

- **Gates check a capability, not a role.** A new `require_capability(user, cap)` becomes the gate. This matters because a role's capabilities can be re-assigned, but an action always needs the same capability — so gating on the capability means re-tuning a role never touches a gate.

- **The rollout is the classic expand/contract migration — every step reversible.** EXPAND (add the column + table + swap the function; the money-path gates are untouched) → MIGRATE (move each gate to `require_capability`, one at a time) → CONTRACT (keep the flat list as a permanent emergency "break-glass" admin path). No big-bang; nothing on the money path changes until its own small, tested step.

- **The flat list becomes a feature, not debt.** Because the money-path gates already read `OPERATOR_USER_IDS`, keeping it as a permanent break-glass means the founder retains access **even if the role data is ever wrong or empty** — a real safety property for a money tool.

- **The build stays deferred to the first hire; this finding fixes the design.** At solo scale, with one founder holding every role, the role system scopes nothing. It earns its existence only when there's a second person to scope down.

## Finding

A short orientation first. Crowdjump's staff do money-sensitive work — ruling on proof recordings, releasing payments, adding funds. Today any "operator" (anyone whose user ID is in a config list) can do all of it. That's fine for a solo founder, but the moment there's a hire — say a moderator who should rule on proofs but must **not** touch payments — the flat list can't express it. The "roles diamond" (a prior decision) named the four roles: **admin** (platform/money-supply), **operator** (money decisions), **moderator** (the work), and **member** (the Telegram users — not staff). This inquiry designs the backend that makes those roles real.

### 1. The core reframe — it's a one-function swap, not a permissions system

The earlier capability work (the dashboard's `/auth/me` keystone) deliberately routed *all* capability resolution through a single function, `capabilities_for(user)`, and left a comment that this function is the one place to change when roles arrive. Today it says, in effect, "if you're on the operator list, you can do everything."

So the role system's heart is tiny: **`capabilities_for` reads `user.role` and looks up a table, instead of checking the flat list.** That one change makes the dashboard role-aware. There is no permissions framework to build — there's a column, a small dictionary, and a one-function edit.

This isn't hand-waving. It was **verified against the code**: `capabilities_for` has exactly one caller — the `/auth/me` endpoint (`src/routers/auth.py:75`). So the swap's entire blast radius is `/me` and the UI that reads it. Nothing else on the read side is affected.

### 2. The coupling correction (the most important thing this inquiry found)

During the design, an intermediate step asserted a scary-sounding coupling: *"if you swap `capabilities_for` without first preserving backward-compatibility, you'll lock out the money-path gates — the ones guarding verify, release, and faucet — because they call it."* If true, the swap would be dangerous.

It is **not true**, and the code proves it. The five money-path gates — in `verdict.py`, `wallet.py`, `verification.py`, `clarifier_drafts.py`, and the tasks router — each read the flat list **directly** (`if operator.id not in settings.OPERATOR_USER_IDS`). They do **not** call `capabilities_for`, and they do **not** call the `is_operator` predicate. So swapping `capabilities_for` **cannot** affect them. They keep working, untouched, reading the same config list they always have.

The corrected picture:

- **The swap touches only `/me`.** The money-path gates are already decoupled from it.
- **The one place that *does* need care** is a different, smaller gate: `admin.require_operator`, which guards the read-only `/admin` pages and *does* go through the `is_operator` predicate. If that predicate were rewritten to drop the flat-list check *before* the migration assigns roles, the founder would briefly lose the admin pages (nobody has a role yet). The fix is trivial: keep the flat-list as a fallback inside the predicate.
- **The money-path gates move later, individually** — in Phase 2, each on its own small step.

This correction is the single most valuable output of the inquiry, because a naive build would have inherited the wrong coupling and either left the money-path gates stranded on the flat list forever, or broken them trying to "fix" a problem that doesn't exist.

### 3. The schema — one nullable enum

`User.role` is a single enum column: `admin`, `operator`, or `moderator`, or `None` for a user who isn't staff (a member who happens to have a web account). **One role per person.** No held set of multiple roles, no generic role/permission tables — those would be over-engineering for four roles at solo scale, and the only "two-hat" case that matters (someone who needs everything) is just *admin*, whose capability set is the union of all.

The existing `is_system` flag — the platform's own reserved account that holds the commission reserve — stays **orthogonal**: it's a flag, not a staff role. A member's role is simply `None`; members live in Telegram and never hold a dashboard role.

### 4. The registry — a small in-code table, the sister of one that exists

A dictionary, `ROLE_CAPABILITIES`, maps each role to the capabilities it grants:

- **admin** → all capabilities;
- **operator** → the money capabilities (`release_payment`, plus the baseline `view_dashboard`);
- **moderator** → the work capabilities (`verify_proof`, `extract_attribute`, plus `view_dashboard`).

This lives in code, beside the already-built `ACTION_CAPABILITY` map (which says which capability each action needs). The two are mirror images, and composing them gives the full authority chain: **role → capabilities → actions.** Keeping the registry in code (not a database table an admin edits live) is the safer choice for a money tool — it's version-controlled, reviewable, and can't be misconfigured at runtime.

Two invariants guard it, mirroring a test the action-map already has: **(hard)** admin's capabilities must equal the union of all capabilities — admin can never silently lose one; **(soft)** every capability should be granted by at least one role — with a documented exception for a "forward" capability defined before any role is assigned it.

### 5. Gating on the capability, not the role

The new gate is `require_capability(user, cap)` — it allows the action if the capability is in the user's set. Gating on the **capability** rather than the **role** is deliberate: a role's capabilities can be re-tuned (edit the registry), but an action always needs the same capability (a release always needs `release_payment`). So re-tuning a role **never** touches a gate — the gate names the stable capability, and the registry change flows through automatically. This is also why it composes cleanly with the already-built action→capability map.

### 6. The rollout — expand / contract, every step reversible

The transition is the textbook **expand/contract** (a.k.a. parallel-change) migration pattern, which guarantees every intermediate state is deployable and reversible:

- **EXPAND** — add the `User.role` column, the `ROLE_CAPABILITIES` table, and swap `capabilities_for` to read the role; keep `is_operator`'s flat-list fallback; backfill every current operator to `role=admin`. After this, `/me` and the UI are role-correct, the money-path gates are untouched, and nobody is locked out.
- **MIGRATE** — move each money-path gate (and `admin.require_operator`) from the flat-list check to `require_capability`, one action at a time, each with its own test, reusing the action→capability map to name the right capability.
- **CONTRACT** — do *not* delete the flat list; **narrow it to a permanent break-glass** (it grants admin only when a user has no role set, and never overrides a role that *is* set).

### 7. The break-glass — the flat list as a permanent safety feature

Because the money-path gates already read the flat list, keeping `OPERATOR_USER_IDS` as a permanent config-level "break-glass" admin means the founder retains money-path access **even if the role data is ever wrong, empty, or corrupted**. That's a genuine safety property a money tool wants — not transitional debt. The one rule that must hold: break-glass is **additive for a user with no role**, and must **never override a role that is set** (otherwise a deliberately de-roled ex-admin could keep access through the config list — a security hole).

## Inherited Commitments Re-test

This inquiry declared a Synthesis Trigger — it builds out a seam several prior outputs designed, and must re-test each.

- **Commitment:** The roles "diamond" — admin (platform) / operator (money) / moderator (work) / member (Telegram, not staff), with role-scoped capabilities.
  - **Source:** `devdocs/inquiries/2026-06-21_10-40__administrative-roles/finding.md`
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** `User.role`'s enum is exactly the diamond's three staff roles; `None` = member. The registry's role→capability assignments are the diamond's domains made concrete (admin=platform/all, operator=money, moderator=work). Confirming the schema and registry *is* confirming the diamond.

- **Commitment:** The gate-capability surface, the role-gate seam, and an action→role registry (called "M1") as the single source the gate reads.
  - **Source:** `devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md`
  - **Re-test status:** RE-TESTED — commitment confirmed but frame revised.
  - **Evidence:** This inquiry *is* that seam's build-out. But the registry M1 is more precisely realized as a **composition of two maps** (the built action→capability map and the new role→capability map) through the capability as a middle term — not a single action→role table. That refinement should propagate back to the structural-surface finding (logged as a COULD below). Separately, an intermediate coupling claim *attributed to that design lineage* ("the inline gates call the predicate") was tested against the code and found **false** — corrected in §2; this strengthens, not weakens, the inherited seam.

- **Commitment:** R4 is "the backend enforcement moving from the flat `OPERATOR_USER_IDS` gates to `require(<capability>)`, and `capabilities_for` re-sourcing from `User.role` + a registry — a source-swap, not a rewrite."
  - **Source:** `devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/finding.md` + its `capability-gating-model.md`
  - **Re-test status:** RE-TESTED — commitment confirmed.
  - **Evidence:** The design is exactly that source-swap: `capabilities_for` re-sources from the role + registry (EXPAND), the gates move to `require_capability` (MIGRATE), and the `/auth/me` contract is unchanged. The "not a rewrite" promise held — verified by the one-caller blast radius (§2).

- **Commitment:** The built capability layer (`capabilities_for`, `ACTION_CAPABILITY`, `is_operator`, `/auth/me`) — the source-swap must not break it.
  - **Source:** the codebase (`src/services/capabilities.py`, `src/routers/auth.py`).
  - **Re-test status:** RE-TESTED — commitment confirmed, with a coupling assumption corrected.
  - **Evidence:** The `/me` contract and the `Capability` vocabulary are untouched by the swap (verified: one caller). The grep also *corrected* a model assumption — the money-path gates don't call `capabilities_for` or `is_operator`; they read the flat list directly — which is the §2 correction.

## Next Actions

### COULD

- **What:** Propagate the registry refinement back into the structural-surface finding — record that its action→role registry (M1) is realized as the composition of the built action→capability map and the new role→capability map, with the capability as the middle term.
  - **Who:** a short documentation reconciliation pass.
  - **Gate:** when next editing that finding, or before the role-authority backend is built (observable).
  - **Why:** keeps the two findings aligned so the build sees one coherent registry story (two normalized maps, not one table).

### DEFERRED

- **What:** Build EXPAND (Phase 1) — add the `User.role` column + migration, the `ROLE_CAPABILITIES` table, swap `capabilities_for` to read the role, keep `is_operator`'s flat-list fallback, and backfill operators to `role=admin`. **Build it following the corrected coupling (§2): the swap touches only `/me`; do not touch the money-path gates; keep the fallback.**
  - **Gate:** the first staff hire / when role separation is actually needed (condition-bound).
  - **Why (if revived):** makes the dashboard role-correct in one contained, reversible step; this finding fixes the design so the build is right the first time.

- **What:** Build MIGRATE (Phase 2) — add `require_capability` and move each money-path gate (and `admin.require_operator`) to it, one action at a time, each with its test.
  - **Gate:** after EXPAND ships (condition-bound).
  - **Why (if revived):** makes least-privilege actually bite (a moderator's release call is refused).

- **What:** Build CONTRACT — keep `OPERATOR_USER_IDS` as a permanent break-glass (additive for `role=None`, never overrides a set role).
  - **Gate:** after MIGRATE (condition-bound).
  - **Why (if revived):** preserves the founder's emergency money-path access even if role data is bad.

- **What:** Consider a "≥1 admin always exists" invariant as an alternative to the config break-glass.
  - **Gate:** when the config break-glass feels primitive / a second admin exists (observable).
  - **Why (if revived):** the pure-role-model safety guarantee; unnecessary while the config list suffices.

## Reasoning

The design survived testing; every load-bearing claim held, and the critique delivered one decisive correction. The full field:

**Survived cleanly:**

- **The single-swap-point** (re-source one function) — *strengthened* by the code: `capabilities_for` has exactly one caller (`/me`), so the swap is even more contained than claimed.
- **The capability as the middle term** (gate on capability, compose role→cap→action) — survived; it reuses the already-built action→capability map, so half the indirection exists already, and re-tuning a role never touches a gate.
- **The expand/contract rollout** — survived; the alternative (big-bang) was rejected because it couples the swap to the gate rewrite, risking a money-path bug with no per-step rollback.
- **The permanent break-glass** — survived and *strengthened*: because the money-path gates already read the flat list, keeping it is a real safety property, not debt.
- **The totality invariants** (admin = union of all capabilities, hard; no orphan capability, soft) — survived, mirroring an exhaustiveness test the action map already has.
- **Right-sizing** — survived: a single nullable enum + an in-code table for four roles; generic RBAC, a database permission table, and multi-role sets were all rejected as over-engineering with no present need.

**The one correction (a REFINE, not a KILL):** an intermediate step claimed swapping the function would lock out the money-path gates "because they call it." Grepping the code disproved it — those gates read the flat list directly. The corrected model is safer (the swap touches only `/me`) and locates the *real*, narrow risk precisely (only the `/admin`-reads gate, fixed by keeping the fallback). The archived decomposition document contains the original (wrong) coupling; this finding supersedes it.

**Rejected during innovation:** gating on the role instead of the capability (role-churn would break role-gates); a generic RBAC framework / DB permission table / multi-role sets (over-engineering); building it now rather than at first hire (it scopes nothing at solo scale).

## Open Questions

### Blocked

- The entire build (EXPAND → MIGRATE → CONTRACT) is blocked until the first staff hire — there's no role to scope while the founder holds all of them.

### Refinement Triggers

- **Multi-role** — if a real staffer ever needs a partial-overlap of two roles that isn't just "admin," revisit the single-enum schema (a held set of roles).
- **DB-backed registry** — if role→capability assignments ever need to change at runtime without a deploy, graduate the in-code table to a database table.
- **The `resolve_clarifier_draft` capability's home** — whether resolving a held task draft is an operator (edit-task) or moderator (task-admission) capability; lean operator, decide at build.
- **`view_dashboard` as a baseline** — whether every staff role holds the "see the console" capability; lean yes.
- **never-zero-admins** — if the config break-glass feels primitive, replace it with an invariant guaranteeing at least one admin always exists.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
the deferred role-authority backend (User.role + require_role + registry)    project    teleological    INVESTIGATE-FRONTIER    MED lets do this one
```

</details>
