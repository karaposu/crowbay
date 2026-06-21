# Sensemaking — Administrative member roles

## User Input

> Consume surfacing.md (9 regions + 4 frontier flags). MEANING layer. Build the stable role model SV1→SV6. Resolve: F-1 the authority partition + the hierarchy SHAPE (strict ladder vs money-vs-work siblings); F-2 the gaps (moderator owns verify/work; moderator = task-admission; admin DB = app-role only; the money-sensitivity gradient as the ordering); F-3 axis B (stored admin-roles ⟂ per-action participation; conflict-of-interest); F-4 the small ones (flat→founder=admin; member = absence). SHOULD-BE: a money-sensitivity ladder, operator/moderator as money-vs-work siblings realizing maker-checker, orthogonal to participation, admin-DB scoped to the app-role. SHOULDN'T-BE: strict-ladder-breaking-maker-checker; DB-as-app-permission; launcher/jumper-as-admin; moderator-with-money; no-bootstrap. PRESERVE: conflict-of-interest, enforced-vs-allowed separation, KYC-extract role, read-tiering.

---

## SV1 — Baseline Understanding

Three admin roles plus members: admin can do everything (and see/add money), operator handles money releases and task edits, moderator handles task/work approvals, members just launch or jump. First impression: three privilege tiers of decreasing power, with members at the bottom.

---

## Phase 1 — Cognitive Anchor Extraction

**Constraints**
- C-1 · MEANING layer only — define the roles + boundaries + hierarchy + the two axes; the RBAC schema is the next layer.
- C-2 · today there is ONE flat tier (`OPERATOR_USER_IDS`) — the model SPLITS it; the founder must be able to bootstrap (someone is admin first).
- C-3 · launcher/jumper are per-ACTION (the User docstring: "role is per-action"), NOT stored roles — administrative-access is a different kind of thing.
- C-4 · the maker-checker SEAM (`require_operator(op, action)`) already exists from the structural finding — the role model gives `action` its who-may-do-it.
- C-5 · the app cannot grant infra access — "full DB access" is operational reality (psql/server), not a permission the application can hand out.

**Key Insights**
- K-1 · **The ordering principle is MONEY-POWER** (trust = money-sensitivity): admin *creates* money (faucet) > operator *moves* money (release/dispute) > moderator touches *no* money (work only) > member none. The tiers aren't arbitrary — each role's height tracks its money-risk exactly.
- K-2 · **Operator = MONEY, Moderator = WORK, Admin = PLATFORM.** The split is by *what kind of thing you touch*: operator touches money execution (release, dispute, edit-task); moderator touches work/content (verify proof = "approve jumper work", approve/flag tasks); admin touches the platform itself (see all money, fund it) and dominates both.
- K-2b · **Operator and moderator are SIBLINGS, not nested** — partitioned by money-vs-work. This is what makes the marketplace's **maker-checker** work: the *moderator approves the work*, the *operator releases the money* — two different roles = separation of duties. A strict ladder (operator also verifies) would let one person both approve work AND pay — defeating the separation.
- K-3 · **"Admin DB access" = the app-role's full dashboard; the infra-superuser is OUT of the app.** The role "admin" means "can do everything in the dashboard + see/fund all money"; the founder *also* having psql/server access is a real-world fact the application doesn't (and can't) model as a permission.
- K-4 · **Two orthogonal axes.** Administrative-access (admin/operator/moderator — a *stored standing grant*) is independent of marketplace-participation (launcher/jumper — *per-action*). A user could be an operator who also launches a task.

**Structural Points**
- S-1 · the four roles: admin, operator, moderator, member.
- S-2 · the authority-partition matrix (roles × authorities).
- S-3 · the hierarchy shape: admin ⊇ (operator ∪ moderator); operator/moderator = money-vs-work siblings.
- S-4 · the maker-checker realization (moderator verifies → operator releases).
- S-5 · the two axes (administrative-access ⟂ participation).

**Foundational Principles**
- P-1 · least-privilege ordered by money-power (each role gets the minimum authority for its job → bounded blast radius).
- P-2 · money ⟂ work separation (the operator/moderator split).
- P-3 · admin = an app-role, not an infra grant.
- P-4 · stored-admin-role ⟂ per-action-participation.

**Meaning-Nodes**
- the money-sensitivity ladder · operator=money / moderator=work / admin=platform · maker-checker-via-the-role-split · member=absence-of-an-admin-role.

### SV2 — Anchor-Informed Understanding

The three roles are NOT just "decreasing power" (SV1) — they're a **principled partition by money-sensitivity and by money-vs-work**. The key reframe: the moderator owns the *work-approval* authority (the proof verdict — "approve jumper work"), and the operator owns the *money-release* authority — which means the user's own three-role design *already implements* the separation-of-duties (maker-checker) the structural layer wanted. The roles aren't an arbitrary org-chart; they're a money-safety architecture.

*(Meta-inspection H4/H5: the coined nodes — "money-sensitivity ladder", "operator=money/moderator=work", "maker-checker-via-roles" — tested in Phase 3 against the user's literal definitions. Motivating examples (the given role definitions) checked specific-vs-pattern.)*

---

## Phase 2 — Perspective Checking

- **Technical/Logical** → The roles map onto the existing `require_operator(op, action)` seam: each gated action declares the role(s) that may invoke it; admin is the superset. The split is implementable as one stored role per user + an action→role map — no new mechanism. Confirms feasibility.
- **Risk/Security** → Least-privilege concentrates the dangerous powers (create-money, move-money, infra) at admin/operator and keeps the most-delegated tier (moderator) entirely *away from money*. This is exactly right — you can hire cheap moderators to approve work with zero money-risk. New anchor: the conflict-of-interest risk (an operator releasing money on a task they themselves launched) — a policy to flag.
- **Human/Operational** → At solo cold-start the founder *is* admin (holds all powers); the roles only bite when delegating (hiring a moderator for work-approval, a trusted operator for money). The model is "designed now, used at the first hire."
- **Strategic** → The money-vs-work split *scales hiring*: work-approval (moderator) is high-volume, low-trust, cheap to staff; money (operator) is low-volume, high-trust, staffed carefully; platform (admin) stays with the founder. The partition matches how you'd actually grow a team.
- **Definitional/Consistency** → launcher/jumper-as-action (the User docstring) is consistent with axis B (participation ≠ a stored role). The maker-checker (structural finding) is *realized* by the operator/moderator split — consistent, not contradictory. "Admin DB access" as app-role-not-infra-permission removes an internal contradiction (an app can't grant what it doesn't control).
- **Phase/Calibration-State (required — the roles are phase-dependent)** → All roles **collapse to the founder (admin)** at cold-start; the distinctions matter only when a team exists. The default: the founder is admin; no operator/moderator is assigned until a hire. So the model is a *delegation design* whose value is latent until the first hire — but defining it now is correct (it's the authorization foundation the dashboard actions check, and it shapes the `action` parameter).

### SV3 — Multi-Perspective Understanding

Two reframings landed. (1) The roles are a **money-safety architecture**, not an org-chart — the ordering IS money-power, and the operator/moderator split IS the maker-checker separation. (2) The split is also a **hiring architecture** — it matches how trust is actually delegated as a marketplace grows (cheap work-approvers, careful money-handlers, founder-held platform). The conflict-of-interest case (staff participating in the marketplace) surfaced as a real policy decision.

---

## Phase 3 — Ambiguity Collapse

### Ambiguity 1 — F-1/H-d: the hierarchy SHAPE (strict ladder vs money-vs-work siblings)

**Strongest counter-interpretation:** a strict ladder — admin ⊇ operator ⊇ moderator — is the simplest model (each higher role can do everything the lower can).

**Why the counter fails (structural):** a strict ladder makes the operator a superset of the moderator, so an operator could *both* verify a jumper's work *and* release the payment. That is precisely the separation-of-duties (maker-checker) the structural layer wanted to enable — and a strict ladder *defeats* it (one person approves work and pays for it, the classic fraud vector). The user's own definitions keep them separate ("approve jumper work" → moderator; "approve releases" → operator), which is evidence against nesting.

**Confidence:** HIGH.
**Resolution:** **admin ⊇ (operator ∪ moderator), but operator and moderator are SIBLINGS partitioned money-vs-work — NOT nested.** Admin dominates both (can do anything); operator and moderator have *disjoint* core authorities (money vs work) so that the work-approver and the money-releaser can be different people.
**Now fixed:** the hierarchy is a "diamond" (admin on top; operator/moderator as disjoint siblings; member at the base), not a line.
**No longer allowed:** a strict ladder where operator subsumes moderator.
**Now depends on this:** the maker-checker realization; the partition matrix.
**Model change:** SV1's "decreasing-power line" → "a diamond: platform / {money | work} / participation."

### Ambiguity 2 — H-a: does the moderator OWN the verify (work-approval) authority?

**Strongest counter-interpretation:** "verify" is an operator action (today it's gated by the single operator tier), so the operator keeps it.
**Why the counter fails (structural):** the user explicitly assigned "approve jumper work" to the *moderator* and "approve releases of money" to the *operator* — two different roles, two different verbs. And the whole value of the split (Ambiguity 1) is that the work-judge and the money-releaser are different. If the operator kept verify, the moderator would have almost nothing and the separation would collapse.
**Confidence:** HIGH.
**Resolution:** the **moderator owns the work/verification authorities** — the proof verdict (= "approve jumper work"), task approval/flagging (admission), and (provisionally) attribute extraction. The **operator owns only the money + task-editing authorities.** This *reassigns* the proof verdict from the generic "operator" tier to the moderator role.
**Now fixed:** moderator = work; operator = money.
**No longer allowed:** the operator owning the proof verdict.

### Ambiguity 3 — H-b: moderator's "approve / flag tasks" = the task-admission authority?

**Strongest counter-interpretation:** task-approval is the launcher's own gate (`accept_jumpers_manually` / `launcher_review`) or the operator's task-editing.
**Why the counter fails (structural):** the launcher's gates curate *their own* jumpers (a participation tool, not platform governance); the operator's "edit tasks" is *operational* (fix a task's content). Neither is *should-this-task-be-allowed-on-the-platform* (ToS/quality) — which is what "flag for further check / approve tasks" means, and which already has a sibling in the clarifier ToS gate. So moderator's task-authority is **platform-level task ADMISSION**, distinct from both.
**Confidence:** MED-HIGH.
**Resolution:** moderator = the **task-admission / content-moderation** authority (approve a task onto the platform; flag a suspicious one for review). Distinct from the operator's task-*editing* (operational fixes) and the launcher's own jumper-curation.
**Now fixed:** three distinct task-touching concepts (admission=moderator; editing=operator; jumper-curation=launcher).

### Ambiguity 4 — H-c: admin "full DB access including anything"

**Strongest counter-interpretation:** model a "full access / superuser" permission in the app's RBAC.
**Why the counter fails (structural):** the application cannot grant database or server access — that's infrastructure (psql credentials, SSH), outside what the app controls. An app "superuser" permission would be a fiction that implies a power the role can't actually confer.
**Confidence:** HIGH.
**Resolution:** the role **admin = the top *app* role** (full dashboard access + see/fund all money + dominates operator/moderator). The founder *also* having out-of-band DB/infra access is a **real-world fact, not an app permission** — acknowledged, but explicitly OUTSIDE the role model. ("Full access to anything in the dashboard" is the app-role; "including DB" is the founder's infra reality.)
**Now fixed:** admin = app-role; infra-superuser = out-of-scope-of-RBAC.
**No longer allowed:** a fictional app-level "DB access" permission.

### Ambiguity 5 — F-3: axis B (stored admin-role ⟂ participation) + conflict-of-interest

**Strongest counter-interpretation:** collapse the axes — an "admin" is just a high-privilege member.
**Why the counter fails (structural):** launcher/jumper are *per-action* (you launch *a task*); there is nothing to "be" as a member except the actions you take. Administrative-access is a *standing* grant (you ARE an operator regardless of any task). Conflating them breaks the model: a launcher isn't an operator. So the two are orthogonal — administrative-access is a stored role; participation is per-action.
**Confidence:** HIGH.
**Resolution:** **administrative-access is a stored role; marketplace-participation is per-action; the two axes are independent.** A single user *could* hold both (an operator who also launches tasks). **PRESERVED decision:** whether admin-staff may participate at all (a conflict-of-interest policy — e.g., an operator must not release money on a task they launched, or must not at all) — flagged, not decided.
**Now fixed:** the two-axes orthogonality.
**No longer allowed:** treating launcher/jumper as administrative roles.

### Ambiguity 6 — H-e/H-f: the migration + "member"

**Strongest counter-interpretation:** "member" is a stored role like the others.
**Why the counter fails (structural):** given launcher/jumper are per-action, a "member" has no stored administrative attribute — "member" *is* "a user with no admin role." And today's flat `OPERATOR_USER_IDS` is one tier doing everything = the founder = **admin**.
**Confidence:** MED (a default `role=none` could be stored for uniformity; conceptually it's the absence).
**Resolution:** "member" = **the absence of an admin role** (the default). The migration: the founder (today's `OPERATOR_USER_IDS`) becomes **admin**; sub-admins later get operator/moderator. Bootstrap: at least one admin must exist (the founder) for the system to function.
**Now fixed:** member = default/absence; founder = admin at migration.

*(Load-bearing concept test: "money-sensitivity ladder", "operator=money/moderator=work", "maker-checker-via-roles", "admin=app-role-not-infra" — each tested against the user's literal definitions + the codebase (the User docstring; the require_operator seam; the inability to grant infra). They restate the user's design coherently, not loop-coined neologisms. Specific-vs-pattern: the given role definitions are the anchors; the model generalizes them into the partition + the two-axes per the branch Scope Check.)*

### SV4 — Clarified Understanding

The model is a **diamond**: admin (platform — see/fund all money, dominates below) at the top; operator (money — release, dispute, edit-task) and moderator (work — verify proof / approve-work, task-admission) as *disjoint siblings* in the middle; member (no admin role; launches/jumps per-action) at the base. The operator/moderator split *is* the maker-checker separation (work-approver ≠ money-releaser). Administrative-access is a stored role orthogonal to per-action participation. Admin's "DB access" is the founder's infra reality, not an app permission. No longer viable: a strict ladder, the operator owning the verdict, an app "superuser" permission, launcher/jumper-as-admin, moderator with money.

---

## Phase 4 — Degrees-of-Freedom Reduction

**Fixed (locked role-model commitments):**
- **Four roles, ordered by money-power:** admin (create/see all money) > operator (move money) > moderator (no money; work) > member (none).
- **The partition:** admin = platform (see-total-money, faucet) + dominates below; operator = money (release, resolve-dispute, edit-task); moderator = work (verify-proof/approve-work, approve/flag-task admission); member = participation only.
- **The shape:** a diamond — admin ⊇ (operator ∪ moderator); operator/moderator disjoint siblings (money vs work).
- **Maker-checker realized:** moderator approves work → operator releases money = separation of duties.
- **Two axes:** stored admin-role ⟂ per-action participation.
- **Admin = app-role; infra-superuser out of RBAC.** Member = absence of an admin role. Founder = admin at migration; bootstrap requires one admin.

**Eliminated:** strict ladder (operator ⊇ moderator) · operator-owns-verdict · app-level "DB/superuser" permission · launcher/jumper-as-admin · moderator-with-money · a stored "member" role being load-bearing · a no-admin bootstrap.

**Remaining viable paths = the preserved decisions:**
- **D-conflict (axis B):** may admin-staff also participate (launch/jump)? and may they act on their OWN tasks?
- **D-separation:** MUST verify (moderator) and release (operator) be *different people* (hard separation), or just *can* they (admin/one person may do both at solo scale)?
- **D-kyc:** the attribute-extraction (KYC) authority — moderator (it's work) vs a higher tier (PII-sensitivity)?
- **D-reads:** which reads are admin-only (total platform money / system wallet) vs role-scoped (each role sees its own worklist)?

### SV5 — Constrained Understanding

The solution space is now: a FIXED four-role diamond ordered by money-power, with a FIXED money-vs-work partition that realizes maker-checker, on a FIXED orthogonal-to-participation axis, with admin scoped to the app — and FOUR preserved policy decisions (conflict-of-interest, enforced-vs-allowed separation, the KYC-extract tier, the read-tiering).

---

## Phase 5 — Conceptual Stabilization

**Model-fit check (Accommodation trigger):** the model did not require patching — each perspective confirmed the partition (Technical: it maps to the seam; Risk: least-privilege concentrates money-power correctly; Strategic: it matches hiring; Definitional: consistent with the codebase) and the one structural correction (the diamond, not the ladder) resolved the maker-checker tension cleanly. Convergent, stable.

### SV6 — Stabilized Model

> **The administrative roles are a money-sensitivity trust diamond: admin (platform) on top, operator (money) and moderator (work) as disjoint siblings in the middle, member (participation) at the base — and the operator/moderator split IS the marketplace's maker-checker separation. This axis of standing administrative privilege is orthogonal to the per-action axis of marketplace participation (launcher/jumper).**

The four roles:
- **Admin — the PLATFORM tier.** Sees the total platform money and the system wallet; adds money (the faucet); and can do anything an operator or moderator can. The founder is admin. (Note: "full DB access" is the founder's *out-of-band infrastructure* reality — psql/server — **not** an application permission; the app-role "admin" means full *dashboard* power, not a database grant the app can't actually confer.)
- **Operator — the MONEY tier.** Approves releases (pays Jumpers), resolves disputes (the operator-directed transfer), and edits tasks. Touches money execution and operational task content; **does not create money** (no faucet) and **does not judge work**.
- **Moderator — the WORK tier.** Verifies proofs (= "approve jumper work"), approves/flags tasks for the platform (admission / ToS / quality), and extracts identity attributes. Touches work and content judgment; has **no money power at all**.
- **Member — not an administrative role.** A user with no admin grant, who *participates* as a Launcher (owns a task) or Jumper (does a task). "Member" is the **absence** of an admin role; launcher/jumper are per-action, never stored roles.

Three structural truths:
1. **The ordering principle is money-power** (trust = money-sensitivity): admin *creates* money > operator *moves* money > moderator touches *no* money > member none. This is least-privilege — each role holds the minimum authority for its job, so a compromised or rogue sub-admin's blast radius is bounded (a moderator can never move a cent).
2. **Operator and moderator are siblings, not nested** — split by money-vs-work — *specifically so* the marketplace's maker-checker works: the **moderator approves the work, the operator releases the money**, two different roles = separation of duties. A strict ladder (an operator who could also verify) would let one person approve work and pay for it — the exact fraud the split prevents.
3. **Administrative-access is a stored standing grant, orthogonal to per-action participation.** One user could be an operator who also launches tasks; the two axes are independent.

Preserved decisions (the user's policy calls, not invented here): may admin-staff also participate (and act on their own tasks)?; must work-approval and money-release be *different people* (hard separation) or merely *can* they?; is attribute-extraction (KYC, PII-sensitive) a moderator power or a higher tier?; which reads are admin-only (total platform money) vs role-scoped (each role's worklist)?

**How SV6 differs from SV1:** SV1 saw "three tiers of decreasing power plus members." SV6 sees a **money-safety architecture** — a diamond ordered by money-power whose middle layer is *deliberately split* (money vs work) so that the three roles *are* the marketplace's maker-checker separation, sitting on an axis orthogonal to launcher/jumper participation, with "admin DB access" correctly recognized as infrastructure rather than an app permission.

---

## Saturation / Telemetry

- **Perspective saturation:** the last two perspectives (Definitional, Phase/Calibration) confirmed/sharpened (consistency with the codebase; the cold-start collapse) rather than new anchor types → saturating.
- **Ambiguity resolution ratio:** 6 ambiguities; all resolved structurally; 4 carry explicit preserved policy-flags — none dropped.
- **SV delta:** large (decreasing-power-line → a money-safety diamond realizing maker-checker, on two orthogonal axes).
- **Anchor diversity:** all five anchor types; six perspectives.
- **Failure modes watched:** Status-quo bias (avoided — didn't keep the verdict with the "operator" just because today's flat tier owns it; reassigned it to moderator); Premature stabilization (tested the strict-ladder counter, the operator-keeps-verify counter, the app-superuser counter); Anchor dominance (the "money-power ordering" principle is dominant — checked: it's load-bearing because each role's power genuinely tracks money-risk, and the money-vs-work *sibling* split is an independent structural fact, not derivable from the ordering alone, so the model isn't one-note); Clean-resolution trap (the conflict-of-interest + enforced-separation were NOT cleanly resolved — honestly flagged as policy decisions); Perspective blindness (Risk surfaced the conflict-of-interest; Phase/Calibration surfaced the cold-start collapse).

**Self-assessment: STABLE** — a coherent, code-grounded role model: a money-sensitivity diamond whose operator/moderator split realizes maker-checker, orthogonal to participation, with admin scoped to the app and four policy decisions preserved. Ready for Decomposition.
