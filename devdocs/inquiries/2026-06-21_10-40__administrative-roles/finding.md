---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Administrative member roles

## Question

Crowdjump is a Telegram marketplace where task-posters ("Launchers") pay verified humans ("Jumpers") in crypto/points for digital tasks, proven by a screen-recording. A human operator runs the trust-and-money work by hand during the cold-start phase, through an admin dashboard whose *meaning* and *structure* were settled in two prior inquiries (the dashboard IS the "Operator's Seat" — the human doing the jobs the system will later automate; it exposes endpoints for verifying proofs, releasing payments, resolving disputes, etc.).

Today the codebase has **one flat administrative tier**: a config list (`OPERATOR_USER_IDS`) of user-ids who pass a single `require_operator` check — there is no distinction between kinds of admin, and no role stored on the user. The structural inquiry left a **maker-checker seam** open (`require_operator(op, action)` — a gate parametrized by action, where per-role permissions would later attach) but did not say what the roles *are*.

This inquiry answers that: **what should the administrative member roles be?** The user proposed three — **admin, operator, moderator** — plus ordinary **members** (who are Launchers or Jumpers), and asked to "make this clear before moving on." This is a *meaning-layer* inquiry: it clarifies what each role IS, its permission boundary, the hierarchy, and how the roles relate to ordinary participation — **before** any role-based-access-control (RBAC) code is written (that's the next, structural layer).

## Finding Summary

- **The three roles are not an arbitrary org-chart — they are a money-safety architecture.** They form a **money-sensitivity trust diamond**: the higher a role sits, the more it can do with money. Admin (can *create* money) at the top; operator (can *move* money) and moderator (can touch *no* money) in the middle; member (no admin power) at the base.

- **Admin = the PLATFORM tier.** Sees the total platform money and the system wallet, adds money (the faucet), and can do anything an operator or moderator can. The founder is admin. (Important: "full access including DB" means full *dashboard* power — the founder *also* having database/server access is an infrastructure fact the application can't and shouldn't model as a permission.)

- **Operator = the MONEY tier.** Approves releases (pays Jumpers), resolves disputes, edits tasks. Touches money execution; does **not** create money and does **not** judge work.

- **Moderator = the WORK tier.** Verifies proofs (this *is* "approve jumper work"), approves/flags tasks for the platform (admission / quality / ToS), and extracts identity attributes. Touches work and content; has **no money power at all**.

- **The operator/moderator split IS the separation-of-duties the dashboard wanted.** Because the work-approver (moderator) and the money-releaser (operator) are *different roles*, the maker-checker seam the structural inquiry left open is now filled: a moderator approves the work, an operator releases the money — two people, so no single person can both approve a task and pay for it (the classic fraud).

- **Operator and moderator are SIBLINGS, not a ladder.** Neither contains the other (one is money, one is work). A simple "higher rank can do everything lower" ladder was rejected: it would let an operator *also* verify work, collapsing the separation. Admin sits above both and can do either.

- **"Member" is not a stored role — it's the absence of an admin role.** A user *launches* a task or *jumps* on one (those are per-action, never stored roles). Administrative-access (admin/operator/moderator) is a *standing grant* on a different axis from marketplace-participation (launcher/jumper); one person could be both.

- **The model is the standard secure-access architecture.** The diamond is least-privilege; the disjoint split is separation-of-duties; member is default-deny; admin is "break-glass" (most power, rarely used, most heavily audited); and "is this authority money, work, or platform?" is the rule that assigns any future authority to a role.

- **This is the MODEL only — no RBAC code is written here.** The implementation (a role stored on the user, a `require_role(action)` gate replacing the flat list, and enforcement of the separation) is the next, structural inquiry — and at solo-founder scale it's not urgent (the founder is the sole admin today).

## Finding

The goal is to nail down *who may do what* before building the dashboard's actions and hiring any help — so the actions ship with a clear authorization model behind them, and so the founder can later delegate safely. The model below is that authorization foundation.

### 1. The four roles (a money-sensitivity diamond)

Picture a diamond. **Admin** at the top. **Operator** and **moderator** side-by-side in the middle. **Member** at the base.

- **Admin — the PLATFORM tier.** Can see the total money in the platform and each of the system's money-positions ("wallets"), can add money to the platform (the faucet), and can do anything an operator or moderator can do. The founder is admin. The phrase "full access to anything including the DB" is read as: full power *within the dashboard/application*, plus the acknowledgment that the founder *separately* holds database and server access — but that infrastructure access is a real-world fact, **not** a permission the application grants (an app simply cannot hand out a psql login). So in the model, admin = the top *app* role.

- **Operator — the MONEY tier.** Approves the *release* of money (paying a Jumper after the work is verified), resolves disputes (the operator-directed transfer), and edits tasks (operational fixes to a task's content). The operator handles money execution. The operator does **not** create money (no faucet) and does **not** judge whether work was done.

- **Moderator — the WORK tier.** Verifies proofs — and this is exactly the user's "approve jumper work": the proof verdict (did the Jumper actually do the task?) is the moderator's call. The moderator also approves or flags *tasks* for the platform (should this task be allowed at all — quality, terms-of-service) and extracts identity attributes from KYC proofs. The moderator touches work and content. The moderator has **no money power whatsoever**.

- **Member — not an administrative role.** A user with no admin grant. They *participate* as a Launcher (they own a task they posted) or a Jumper (they do someone's task). "Member" is simply the *absence* of an admin role — there's nothing to store; being a launcher or jumper is something you *do* per task, not a role you *hold*.

### 2. Why these three, in this order: money-power

The ordering is not arbitrary. It tracks **money-sensitivity** — how much damage a rogue or compromised account in that role could do to the money:

- admin can *create* money (and see/move it all) — the highest trust;
- operator can *move* money (release a payment, reverse a dispute) — high trust;
- moderator can touch *no* money — only work and content — so the trust bar is lower;
- member has no administrative power at all.

This is the security principle of **least privilege**: each role holds the *minimum* authority its job needs. The payoff is a bounded blast radius — a moderator (the role you'd hire most readily, for high-volume work-approval) literally cannot move a single coin, so a bad moderator hire can't drain anything.

### 3. The heart: the operator/moderator split is separation-of-duties

The single most important structural fact: **operator and moderator are disjoint siblings — one handles money, the other handles work — and that split is precisely what makes the marketplace's "maker-checker" control work.** A moderator approves the work; an operator releases the money. Two different roles → two different people → no one person can both approve a task *and* pay themselves for it.

A tempting simplification — a single rank ladder where "operator outranks moderator and can do everything a moderator can" — was **rejected**, because it would let one operator both verify the work and release the payment, destroying exactly the separation the split exists to create. So the middle of the diamond is *two incomparable roles*, not one rung above another. (Admin, at the top, *can* do both — but with one founder that's unavoidable, and the design still lets the founder delegate the two halves to different people the moment they hire.)

### 4. Two separate axes: administrative-access vs participation

There are two independent things a person can "be":

- **Administrative-access** — admin / operator / moderator — is a *standing grant* (you ARE an operator, regardless of any particular task).
- **Marketplace-participation** — launcher / jumper — is *per-action* (you launch *this* task; you jump on *that* one). The codebase already works this way ("role is per-action").

These axes are orthogonal: one person could be an operator who also launches tasks. The model keeps them separate. (A natural consequence — the **self-administration ban** — is recommended below: a staff member may participate, but should never administer their *own* participation.)

### 5. The model is the standard secure-access architecture

Stepping back, the three roles aren't a bespoke invention — they instantiate the five standard principles of secure access control, which is *why* the model feels right:

- **Least privilege** = the money-sensitivity diamond (each role has the minimum).
- **Separation of duties** = the operator/moderator (money/work) split.
- **Default-deny** = member (a user starts with no admin power; a role is an additive grant).
- **Break-glass** = admin (the most powerful role, used rarely, and — see the audit principle — the most heavily logged).
- **The classification rule** = "is this authority money, work, or platform?" → operator / moderator / admin. This makes the model *extensible*: any new authority slots into a role by asking that one question.

A related principle for later: **audit weight tracks money-power** — the more money a role can touch, the more its actions should be logged (admin actions most of all). This is the design rule for the audit view the structural inquiry already seamed.

### 6. Scope: this is the model, not the build

Everything above is the *meaning* — the authorization foundation the user asked to clarify "before moving on." It is **not** code. The implementation — storing a role on each user, replacing the flat `OPERATOR_USER_IDS` check with a `require_role(action)` gate (filling the maker-checker seam), and *enforcing* the separation — is the next, structural inquiry. And it isn't urgent: at solo-founder scale the founder is the only admin (today's flat list maps to "the founder does everything"); the role split earns its keep at the first hire.

## Next Actions

From the inquiry's onward route-map (`routelister.md`, kept in this folder).

### MUST
- **What:** Confirm the three **recommended resolutions** before the structural layer consumes them — (i) the **self-administration ban** (staff may participate but never administer their own task: an operator can't release their own jump's pay; a moderator can't verify their own work); (ii) **per-task enforced separation** (the same user can't both verify and release the *same* task, even if they hold both roles); (iii) the **admin scope** (admin = full *dashboard* power; "DB access" is the founder's infrastructure reality, not an app permission).
  **Who:** the user (these are policy calls the loop recommended, not invented-and-committed).
  **Gate:** before the structural RBAC inquiry starts (it builds on them).
  **Why:** the loop chose clean defaults but they're the user's to ratify.

### COULD
- **What:** Open the **structural RBAC inquiry** — a `Role` on the user, the action→role classification rule, and `require_role(action)` replacing the flat `OPERATOR_USER_IDS`, filling the maker-checker seam. Interlocks with the dashboard's own action-builds (release/dispute), which need their role-gate.
  **Who:** a `/traverse`-style structural inquiry (the same Meaning→Structural sequence the dashboard used).
  **Gate:** after the recommended resolutions are confirmed; the *enforcement* sub-part (the bans above) is itself gated to the first hire.
  **Why:** turns the model into a real authorization system.
  **Depends-on:** MUST item "confirm the recommended resolutions." GATED — confirm first.
- **What:** Resolve the **two still-open policy decisions** — the KYC-extract tier (is attribute-extraction a moderator/work power, or higher because it handles PII?) and the read-tiering (which reads are admin-only — total platform money / the system wallet — vs role-scoped — each role sees only its own worklist?).
  **Who:** the user / the structural inquiry.
  **Gate:** when the structural model is drafted.
  **Why:** two leaf decisions that shape the partition's edges (neither blocks the other).

### DEFERRED
- **What:** The **permissions-not-roles** graduation (per-permission grants / attribute-based access instead of three fixed roles).
  **Gate:** revival — when the team and the authority list grow enough that three fixed roles chafe (sub-typed operators, regional moderators, custom grants).
  **Why (if revived):** finer-grained access; the "money/work/platform" classification rule is the bridge.

## Reasoning

The model is the surviving design after the critique tested it against the real code, the prior dashboard findings, and the solo-founder reality.

**What survived cleanly.** The diamond survived because the disjoint operator/moderator split is the *only* shape that preserves the separation-of-duties (a simple ladder was killed: it lets one person verify *and* pay). Reassigning the proof verdict to the moderator (and money-release to the operator) survived because it's a *refinement*, not a contradiction — today's single "operator" tier was role-agnostic; this splits it, and the structural layer implements the split through the already-named `require_operator(op, action)` seam. Scoping admin's "DB access" to the app-role survived because an application genuinely cannot grant infrastructure access; modeling it would be a fiction.

**What was refined (right-sized).** The secure-defaults — the self-administration ban and the per-task enforced separation — are correct as *principles* (and resolve two open decisions), but their *enforcement code* is premature for a solo founder with no team. So they're stated now as recommended resolutions and their enforcement is deferred to the first hire. The audit-gradient is likewise a meaning (the design rule for the deferred audit view), not a build.

**What was named but deferred.** The eventual move to per-permission access (ABAC) is the natural graduation, but three fixed roles are right-sized now; naming it keeps the classification rule pointed at it.

**Nothing was killed except the ladder.** The single rejected option — collapsing the diamond into a rank ladder — was killed precisely because it would break the separation-of-duties that is the whole point of the three roles. Its death *confirms* the diamond.

## Open Questions

### Blocked
- The **structural RBAC build** depends on the user confirming the three recommended resolutions (self-administration ban, per-task separation, admin-scope) — they shape what the implementation enforces.

### Refinement Triggers
- The **KYC-extract tier** re-opens when the structural model is drafted — confirm whether attribute-extraction (PII-sensitive) stays a moderator power or moves higher.
- The **read-tiering** re-opens then too — confirm total-platform-money is admin-only while worklists are role-scoped.
- The **enforcement** of the separation (the self-admin ban, the per-task check) re-opens **at the first hire** — until then the founder is the sole admin and there is no conflict to enforce against.

### Research Frontiers
- The **permissions-not-roles (ABAC)** model — a future inquiry, taken up when three fixed roles no longer fit.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
in devdocs/inquiries/2026-06-21_02-11__admin-dashboard-structural/finding.md we had a better understanding of admin dashboard , but i guess we did not discuss the adminastrative member roles, i think we should have admins, operators , moderators

admin is someone who can see the total money in paltform. add money to it. have full access to anything including db
operator is someone who can approve releases of money, edit tasks (yes dashboard should allow this too)
and moderator is some one who cna flag tasks for further check. approve tasks , approve jumper work etc


and before moving on we should make this clear. 

and other than that we have usual members who can be launcher or jumper thats all
```

</details>
