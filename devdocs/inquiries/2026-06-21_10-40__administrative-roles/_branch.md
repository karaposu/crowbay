# Branch: Administrative member roles

## Source Input

```text
in devdocs/inquiries/2026-06-21_02-11__admin-dashboard-structural/finding.md we had a better understanding of admin dashboard , but i guess we did not discuss the adminastrative member roles, i think we should have admins, operators , moderators

admin is someone who can see the total money in paltform. add money to it. have full access to anything including db
operator is someone who can approve releases of money, edit tasks (yes dashboard should allow this too)
and moderator is some one who cna flag tasks for further check. approve tasks , approve jumper work etc


and before moving on we should make this clear. 

and other than that we have usual members who can be launcher or jumper thats all
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-21_10-40__administrative-roles/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` (the administrative role model)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Literal statement (I1):** The structural finding understood the admin dashboard, but the *administrative member roles* weren't discussed. There should be admins, operators, moderators. An **admin** sees the total platform money, adds money to it, has full access including the DB. An **operator** approves releases of money and edits tasks (the dashboard should allow editing tasks). A **moderator** flags tasks for further check, approves tasks, approves jumper work. Make this clear before moving on. Other than these, **usual members** are launcher or jumper — that's all.

**What KIND of ask this carries (MQ1, preserved as ambiguities):**
- `define-the-role-model` (essence + permission-boundary of each role) ·
- `resolve-the-overlaps-and-gaps` (moderator "approve jumper work" vs the existing proof-verdict authority; "approve tasks" vs the launch flow; admin "full DB access" as a role vs a superuser) ·
- `map-roles-to-existing-code` (`OPERATOR_USER_IDS` / `require_operator` / the dashboard authorities) ·
- `establish-the-hierarchy` (strict ladder vs overlapping permission-sets) ·
- `the-member-question` (a role, or the default non-administrative state).

**What action-endpoint is sought (MQ3, WHAT-axis, preserved as ambiguities):**
- `clarify-the-role-model` (before building) · `design-an-RBAC-system` · `partition-the-authorities` (a who-can-do-what matrix) · `distinguish-admin-roles-from-participation-roles`.

**MQA joint axes (load-bearing):**
- **A — authority partition over a trust hierarchy:** who (which role) may invoke what (which authority), ordered by privilege.
- **B — two orthogonal axes:** administrative-access (admin/operator/moderator) is distinct from marketplace-participation (launcher/jumper); one user may be both.

## Goal

**Deliverable shape (Deconstruct):** a role MODEL — the definitions + permission-boundaries of admin/operator/moderator/member, the trust hierarchy, the role→authority partition, and the admin-vs-participation axis distinction (with the given definitions' overlaps/gaps resolved). Kinds: role essences · permission boundaries · a who-can-do-what mapping · the relationship to `OPERATOR_USER_IDS` + the maker-checker seam. **Bounds: the administrative role model; clarify-first; excludes launcher/jumper-as-admin; excludes re-inventing the given roles.**

**Motivations a good answer might serve (MultiDepth WHY-axis, preserved as ambiguities):**
- `authorization-foundation` — a clear who-may-do-what before building the dashboard actions.
- `delegation / team-enablement` — trusted-but-limited helpers without full access (trust-stratification).
- `risk / least-privilege` — bound the blast radius (full-DB admin is dangerous; operator/moderator scoped).
- `fill-the-maker-checker-seam` — the separation-of-duties the structural inquiry deferred.

**Context the answer needs (MQ2, preserved as ambiguities):**
- **verdict:** the EXISTING code — `OPERATOR_USER_IDS` (a flat config id-list, today's only admin concept) + `require_operator` + the structural finding's **maker-checker seam** (`require_operator(op, action)` — the roles fill it) + the authorities (verify/release/reverse/extract/read/faucet/edit-task) the roles partition.
- **kinds:** role artifacts (essence + boundary + role→authority map + hierarchy) + the launcher/jumper-as-action-not-role distinction.
- **stance:** which LAYER (meaning = definitions/boundaries/hierarchy/two-axes vs structural = `Role` enum / `user.role` / `require_role`); solo-founder-now (the founder is all roles) vs team-later (the delegation/maker-checker payoff).

**Negative spec — what would explicitly FAIL the ask (MQ4 exclusions):**
- Treating **launcher/jumper as administrative roles** ("usual members ... thats all" — they're the participation axis).
- Possibly the **full RBAC build** ("make this clear" first — clarify before building).
- **Re-inventing the roles** (the user gave the definitions; clarify/refine, don't replace).

## Considered Articulations

**Item I1 — the administrative role model:**
1. **Define the role MODEL (meaning)** — essence + permission-boundary of each role (admin = full access / money-visibility / funding; operator = release-approval + task-editing; moderator = task-flagging/approval + work-approval; member = launcher/jumper), the trust hierarchy, the role-vs-participation axis distinction — overlaps/gaps resolved.
2. **Design the RBAC STRUCTURE** — a `Role` on the User + a permission set per role + a `require_role(action)` gate replacing the flat `OPERATOR_USER_IDS`.
3. **Partition the AUTHORITIES across roles** — map each authority (read / add-money / approve-release / edit-task / flag-task / approve-task / verify-work / extract-attributes / resolve-dispute) to the role(s) that may invoke it.
4. **Resolve the OVERLAPS/GAPS** — moderator "approve jumper work" vs the proof-verdict authority; "approve tasks" vs the launch flow; admin "full DB access" as a role vs a superuser; where `OPERATOR_USER_IDS` maps; strict-ladder vs overlapping-sets.
5. **Frame the TWO AXES** — administrative-access (admin/operator/moderator) is orthogonal to marketplace-participation (launcher/jumper); one user may be both — keep the axes separate.

## Scope Check

**Question covers goal.** The Question (the role model + its boundaries/hierarchy/axes) maps onto the Goal's deliverable (a role model with the given definitions' overlaps/gaps resolved) within the bounds (administrative roles; clarify-first; launcher/jumper excluded as admin). The MQ4 exclusions are honored.

**Specific-vs-pattern check:** the user gave SPECIFIC role definitions. The ask is to make the **whole model** clear (the broader pattern — the role system + its boundaries + the two-axes), using the given definitions as the fixed inputs to refine/partition, not as the only things to state. Default applied: address the whole role model, with admin/operator/moderator/member's given definitions as the anchors.

## Layer Commitment

**Trigger present** — the ask is to DEFINE a model ("we should have admins/operators/moderators", "make this clear"); MQ1 surfaces `define-the-role-model`.

**Primary layer — MEANING.** What the administrative roles ARE: each role's essence + permission-boundary, the trust hierarchy, the role→authority partition (who-may-do-what at the conceptual level), and the admin-vs-participation axis distinction — with the given definitions' overlaps/gaps resolved. The disciplines adjudicate the definitions/boundaries, not the implementation artifact.

**Other layers — explicitly OUT of scope for THIS run:**
- **Structural** — the RBAC implementation (a `Role` enum, a `user.role` column, `require_role(action)` replacing `OPERATOR_USER_IDS`, the migration). Out: this is the natural NEXT inquiry once the model is clear (it fills the structural finding's maker-checker seam); designing the schema before the boundaries are settled would be premature.
- **Process** — the role-assignment workflows (who grants a role, onboarding a sub-admin). Out: follows the structure.

**Sequential plan:** Meaning (this run — what the roles ARE + their boundaries + the partition + the two-axes) → Structural (the RBAC schema/gate filling the maker-checker seam) → Process (role-assignment workflows). This run fixes the model so the structural layer has a settled partition to implement.
