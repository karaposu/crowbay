# Innovation — Dashboard UI design (separate web page)

## User Input

`devdocs/inquiries/2026-06-21_17-00__dashboard-ui-design/_branch.md` + consume `sensemaking.md` + `decomposition.md` + `surfacing.md` (same folder). STRUCTURAL layer — generate non-obvious MOVES/REFRAMES on the UI design model (P1 shell+auth / P2 role-scoped nav / P3 board / P4 inbox framework / P5 detail panes + recording player / P6 entities / P7 admin / P8 design). Sharpen/harden/right-size — grounded in the settled backend + UI/ops-tool prior-art. Do NOT re-open the backend meaning/roles/API. Seven mechanism-targets named: (M1) the unified Inbox · (M2) capability-driven UI · (M3) the review-queue recording player · (M4) the board as an alert/exception surface · (M5) role-grouping visible-now/gated-later · (M6) the contrarian-to-test-and-reject (BI-home + member-portal-in-app) · (M7) auth right-sizing. Each generic/focused/contrarian + 5-test + Inherited Frame Audit + assembly check. Save innovation.md in the inquiry folder.

---

## Phase 1 — Seed

**Seed (type: dissatisfaction + collision).** The stabilized model (sensemaking SV6) is correct but *plain*: "a staff-only ops console — shell + Board + Inbox, role-scoped, inbox-centric." A plain build of that reads the model literally and produces N separate queue pages, role-string `if`-checks, a video tag in a detail pane, and a totals-and-charts overview. The seed is the felt gap between the *settled shape* and the *non-obvious moves* that make it actually sharp — the leverage a literal reading of SV6 misses. The decomposition handed up the spine (P1 shell+auth+role-on-session) and the key reuse (P4 inbox-framework built ONCE → P5 panes) as the load-bearing structure; innovation operates on HOW each piece is shaped.

**Methodology-mode consideration (seed-time, fires once).**
- **Inherited mode:** *Standard default* (balanced 4G+3F). The seed framing says "sharpen/harden/right-size" + names seven mechanism-targets spanning Generators (combination, domain-transfer, absence-recognition) and Framers (lens-shift, constraint-manipulation, inversion). It elaborates a committed direction (the settled model), so the stance is "produce ship-ready reframes," not "challenge the whole frame."
- **Alternative mode named:** *Contrarian-rethink (Framer-weighted).* Under it, innovation would treat "staff-only inbox-centric ops console" as a *candidate to invalidate* and lead with inversions of the audience / the inbox-centricity / the one-app choice.
- **What follows under the alternative:** the run would spend its weight re-litigating the audience (members-in-app?) and the BI-vs-ops framing rather than sharpening the agreed shape — re-opening sensemaking's HIGH-confidence resolutions. That work is *partially* warranted (and is exactly what M6 does, scoped) but as the whole run's stance it would under-serve the user's ask ("how should the UI BE") by producing contrarian noise around settled decisions.
- **Decision:** **default (Standard).** Run the seven targets as sharpen/harden/right-size, with the contrarian stance *localized to M6* (the explicit test-and-reject target). This gives defense-in-depth (the frame still gets challenged, at M6 + the Inherited Frame Audit) without dissolving the settled model. *Mode confirmed: Standard default; contrarian work isolated to M6 + the audit.*

**Production-task framing.** The seed is effectively a piece-list (P1–P8 → the seven reframe-targets map onto pieces). Several targets are **meta-decision pieces** — they commit a *framing-semantic* the rest of the UI operates under (M1 "unify the workspace, keep the API typed"; M2 "render from capabilities not roles"; M3 "the core loop is watch→rule→next"; M4 "the board's job is exception-surfacing"; M5 "grouping-now becomes gating-later"). Per the Piece-Level Inversion Rule, each meta-decision target gets an explicit **contrarian (inversion) candidate** naming the assumption it reverses — delivered as the third variant per mechanism below.

---

## Phase 2 — Generate

Each target → **generic** (the move) · **focused** (the sharp, codebase-grounded form) · **contrarian** (the piece-level inversion — names the reversed assumption, states what follows, is tested not assumed-to-win).

### M1 — The Unified Inbox  *(Combination + Domain Transfer ← email / support-ticket inboxes)*

- **Generic.** One **Inbox** nav item, not four pages. Inside, the parked decisions live as **typed lanes** (Verdicts · Extractions · Releases · +Disputes) over a single list surface with a filter. The operator opens the dashboard to one question — *"what needs me?"* — and one badge = total open work.
- **Focused.** The reconciliation a plain reading misses: the structural finding **rejected a merged-queue at the API** (the rows are heterogeneous typed shapes — a verdict-row carries a recording, an extraction-row carries proofs, a release-row carries an amount), and that rejection stands. But **the merge is a VIEW concern, not an API concern.** The UI fetches the three typed endpoints and composes a *unified index*: one stream, default-sorted oldest-first (triage order), each row rendering by its type with a type-chip + filter. The **UI unifies the workspace; the API stays typed** — no contradiction, because the unification happens client-side over typed fetches. This is the email-inbox pattern exactly: one list, heterogeneous items, filterable.
- **Contrarian (piece-level inversion).** *Reversed assumption: "one unified inbox beats four typed pages."* If kept separate, each queue gets a bespoke full-page layout matched to its action (watch-video vs enter-attributes vs confirm-amount). **Test → REFINE, not kill:** the heterogeneity is real but it lives in the **detail/act**, not the **index**. So unify at the *list/index* level (the "what needs me" entry, one stream) and keep *typed at the detail pane* level (P4's 3-pane absorbs the per-type review UI). The inversion doesn't kill the unified inbox — it tells us **where** to unify (the index) and where to stay typed (the detail). → *unified index + typed detail panes.*

### M2 — Capability-Driven UI  *(Domain Transfer ← capability-based UIs / feature-flags)*

- **Generic.** The session carries a **capability set** (`can_verify`, `can_release`, `can_faucet`, `can_resolve_dispute`, `can_invite_staff`, …), and the UI renders sidebar items + action buttons from capabilities — `show Release if can_release` — rather than from role strings (`if role==operator`).
- **Focused.** The capabilities are **derived from the same action→role registry the backend gate already reads** (the structural finding's M1 — the single source of truth). The backend computes "your capabilities" on the session/`me` payload *from that registry*; the UI consumes it. One source → the UI **cannot drift from the gate** (kills the "button shows but the API 403s" class of bug). New authority = one registry row → the gate AND the UI update together. And it makes the **ship-all-now / scope-later seam trivial**: today every capability resolves true (founder = all); when `User.role` lands, the registry computes per-role sets and the UI changes **zero** code. This is the strongest future-proofing of the whole role-scoping story.
- **Contrarian (piece-level inversion).** *Reversed assumption: "render from capabilities, not roles."* Capabilities are finer-grained than the sidebar's structure; a pure capability model yields a flat list of allowed actions and **loses the diamond's grouping** (money/work/platform). **Test → REFINE + compose:** split the axes — **capabilities drive action-gating** (which buttons/items are live), **role-domain drives section-grouping** (the sidebar headers). Both hold simultaneously; this composes directly with M5 (the diamond supplies the group headers; capabilities gate the items inside).

### M3 — The Review-Queue Recording Player  *(Domain Transfer ← content-moderation / video-review tools + Lens Shift)*

- **Generic.** The verdict detail pane is a real player (play/pause/scrub/speed) with Verify / Reject.
- **Focused.** The verdict review is the **highest-frequency action** (the product's core loop), so design the verdict lane **around fast review**, not as a detail-afterthought: **keyboard-first** (`space`=play/pause · `v`=verify · `r`=reject · `j/k` or `←/→`=prev/next jump · `[ ]`=speed), the **player as the center** of the screen with the queue collapsed to a thin rail, the **frozen criterion** (what the jumper had to do — from the clarifier) rendered beside the player as the checklist to rule against, and **auto-advance** to the next item on a verdict (no mouse round-trip). The loop is literally **watch → rule → next** — a moderation console, not a form.
- **Contrarian (piece-level inversion).** *Reversed assumption: "the player is the center / the highest-frequency surface."* At points-scale cold-start there are ≈ zero verdicts, so optimizing the review loop is premature. **Test → REFINE + split MEANING from BUILD:** the *shape* commitment (the verdict lane is player-centric, three-pane-collapses-to-player) is right for v1 — it's cheap and it's the correct skeleton. The *ergonomic polish* (keyboard batch-review, auto-advance) is a **graduation, DEFERRED** with a revival trigger: *promote when verdict volume > ~20/day* (when batch-review actually saves time). Survives as: player-centric shape now, batch-review polish later.

### M4 — The Board as an Alert / Exception Surface  *(Absence Recognition — the board's real job)*

- **Generic.** The board leads with **what needs attention**, not vanity metrics.
- **Focused.** Absence recognized: a literal "overview dashboard" shows totals + a trend chart — but the **real need is exception-surfacing.** The board is a **smoke detector**: solvency-at-risk (reserve below threshold → red), **aging queues** (a verdict parked > X hours), a flagged/disputed task, a failed settlement, a stuck withdrawal — sorted by severity, each a deep-link into the thing. The money-position cards stay (they ARE the solvency glance), but **charts/trends/graphs are OUT** (vanity for a < 250-task solo founder — no signal in the trend). The board answers one question: *"is anything on fire?"*
- **Contrarian (piece-level inversion).** *Reversed assumption: "lead with exceptions, not metrics."* At zero scale there are zero exceptions → an empty, boring board; maybe the founder *does* want at-a-glance totals (money in system, task count). **Test → REFINE + two-band:** the board has a calm always-on **health strip** (money positions + solvency + counts) ABOVE an **exceptions band** that is *empty-when-healthy* ("✓ nothing needs attention"). Empty-exceptions is a **feature** — it's *inbox-zero for the board*. Survives: the metric-glance is kept (small, top) under the exception-lead (primary).

### M5 — Role-Grouping Visible-Now / Gated-Later  *(Lens Shift + Constraint Manipulation, ADD-direction)*

- **Generic.** Group the sidebar by the money/work/platform **diamond** now, even though the solo founder sees every group.
- **Focused.** Constraint *added*: "the sidebar must be grouped by the diamond even at solo scale." Sections sit under diamond headers — **PLATFORM** (Money/Treasury · Staff & Roles) · **MONEY** (Releases · Disputes · Task-edit) · **WORK** (Verdicts · Extractions · Admission) — above an always-everyone band (Board · Inbox). The founder sees ALL groups now, but **the grouping (a) teaches the model** (the founder literally *sees* the diamond, reinforcing the roles structure) and **(b) makes scope-later a no-op**: when `User.role` lands, activation is just "hide the groups you're not in." Lens-shift: under the *first-hire* condition, the grouping that looked redundant at solo scale **becomes** the gating structure — it was never decoration.
- **Contrarian (piece-level inversion).** *Reversed assumption: "group by the diamond now."* A flat sidebar is simpler; the founder doesn't need to stare at empty role-structure. **Test → SURVIVE (grouping wins):** the grouping costs ~nothing (section headers), while the alternative (flat-now, regroup-later) forces a **future restructure + muscle-memory retrain** exactly when the org is also absorbing its first hire. Cheap insurance + self-documenting. Compose with M2 (groups = role-domain headers; items = capability-gated).

### M6 — Contrarian-to-Test-and-Reject  *(Inversion — the localized contrarian stance)*

- **Inversion A — "the home is a BI/analytics dashboard."** Follow it: the founder lands on revenue-over-time, task-volume trends, a funnel. **Test → REJECT.** At < 250 tasks the charts are noise (no signal in a 3-task day), the work is in the inbox not the chart, and a solo founder does not do self-BI. The rejection is *valuable* — it's the sharpest statement of **why** this is an ops console: the operative ratio is **work-to-DO over data-to-ANALYZE**, and it's lopsided toward do. *(Depth-check / re-invert:* "what if NO home — land directly in the work?" → system-level: for operator/moderator the home **is** the inbox, for admin it's the board. The BI-home inversion lands on the model's *existing* role-dependent-home commitment. **Convergence** — two paths reach the same place.)*
- **Inversion B — "the member web-portal lives IN this app."** Follow it: launchers/jumpers log into the same web app. **Test → REJECT.** Different audience (members vs staff), different auth (public signup vs invite), different IA (my-tasks vs all-tasks oversight), different security posture (a member must NEVER reach operator endpoints). → a **separate app.** Confirms staff-only; the audience boundary holds. The member-portal stays **OUT** (a future separate app, the user's call on if/when).

### M7 — Auth Right-Sizing  *(Constraint Manipulation — BOTH directions mandatory)*

- **REMOVE-direction (remove the password constraint).** Passwordless / **magic-link** / the invite-link itself as the entire onboarding (click the emailed link → you're in, no password). **Test → REJECT for now:** for a money/ops console, magic-link-only means *email-account-compromise = dashboard-compromise* with no second factor. Lean **keep the built email+password**; magic-link is a graduation (or later a second factor), not v1.
- **ADD-direction (add a constraint).** Require **step-up 2FA on money-actions** (faucet/release) — re-auth the sensitive POSTs even within a live session. **Test → DEFERRED with revival trigger:** sound for real money, premature for points-scale. Promote **when the settlement flag flips to `real_crypto`** (the existing money-loop seam).
- **Survives as:** keep email+password + invite-link onboarding **now**; magic-link and 2FA-step-up are graduations both tied to the **real-money trigger**.

---

## Inherited Frame Audit

*(Run after Phase 2 Generate, before Phase 3 Test — scan the candidate set for un-challenged inheritance.)*

**Step (i) — Seed's central assumption.** From sensemaking SV6: **"the dashboard is a staff-only, inbox-centric ops console (one app)."** This is the strongest load-bearing belief carried into the run. Sub-assumptions: *inbox-centric* (the inbox, not the board, is primary) and *one-app* (not separate per-role apps).

**Step (ii) — Piece-level commitments.** Meta-decision targets and their load-bearing commitments: M1 *(framing-semantic: unify the workspace / keep API typed)* · M2 *(evaluation-criterion: render from capabilities)* · M3 *(framing-semantic: core loop = watch→rule→next)* · M4 *(framing-semantic: board = exception surface)* · M5 *(framing-semantic: grouping-now = gating-later)*.

**Step (iii) — Challenge scan.**
- *Central assumption (staff-only ops-console):* **explicitly challenged** by **M6** — Inversion A states the opposite ("the home is a BI dashboard") and Inversion B states the opposite ("members in this app"); both are tested and rejected. Challenge present. ✓
- *Sub-assumption (inbox-centric):* **explicitly challenged** by **M4** — re-elevates the board as a primary exception surface (reversal of "the inbox is THE workspace, the board is glance-only"); reconciled to "both faces are zero-surfaces." Challenge present. ✓
- *Sub-assumption (one-app):* challenged by M6-B (separate member app) and held. ✓
- *Each meta-decision piece (M1/M2/M3/M4/M5):* each carries its **own** contrarian (piece-level inversion) variant above, naming its reversed assumption and testing it. Challenges present. ✓

**Step (iv) — Firing condition.** Every seed-level and piece-level commitment has at least one explicit challenge in the candidate set. **The audit does NOT fire.** (M6 + M4 + the per-piece inversions supply the challenges; the contrarian work the methodology-mode decision localized to M6 + the audit did its job — the frame was challenged without dissolving the run.)

*No override needed (audit did not fire).*

---

## Phase 3 — Test

The per-target tests above already ran the 5-test cycle informally (novelty / scrutiny / fertility / actionability / mechanism-independence) through the generic→focused→contrarian collapse. Consolidated verdicts on the **load-bearing survivors**:

| Output | Novelty | Scrutiny survival | Fertility | Actionability | Mech-independence | Verdict |
|---|---|---|---|---|---|---|
| **M1 unified-index + typed-detail** | reframes "N pages" → one index; reconciles the API-merge rejection | survives (the inversion *located* the unify/typed split) | high — sets the whole Inbox IA | yes — fetch-3 + client-merge over the built endpoints | reached via combination AND domain-transfer | **SURVIVE (refined)** |
| **M2 capability-rendered UI** | non-obvious — UI + gate share the registry source | survives (compose with M5 resolves the grouping loss) | high — future-proofs all role-scoping | yes — `me`-payload computes capabilities from the registry | domain-transfer + the audit's evaluation-criterion check converge | **SURVIVE** |
| **M3 player-centric verdict lane** | the core-loop framing (watch→rule→next) | survives (MEANING/BUILD split defers only the polish) | high — defines the highest-frequency surface | yes (shape now) / deferred (keyboard polish) | domain-transfer + lens-shift converge | **SURVIVE (shape) + DEFER (polish)** |
| **M4 two-band alert board** | absence-recognized (board = smoke detector) | survives (two-band resolves the empty-at-zero-scale objection) | high — the board's real spec | yes — over `/admin/overview` + thresholds | absence-recognition + the inversion converge | **SURVIVE (refined)** |
| **M5 diamond-grouped sidebar** | grouping-now-as-gating-later | survives (cheap insurance vs future restructure) | medium-high — composes with M2 | yes — section headers now | lens-shift + constraint-ADD converge | **SURVIVE** |
| **M6-A reject BI-home** | — (confirms ops-console) | n/a (rejection) | the sharpest WHY-it's-ops-console articulation | confirms the model | inversion + depth-check converge on role-dependent-home | **REJECT-as-designed (frame-confirming)** |
| **M6-B reject member-in-app** | — (confirms staff-only) | n/a (rejection) | fixes the app boundary | member-portal stays OUT (separate app) | inversion holds the audience boundary | **REJECT-as-designed (boundary-confirming)** |
| **M7 keep password; defer magic-link/2FA** | right-sizes auth | survives (security argument for a money tool) | medium — ties graduations to the real-money trigger | yes — keep `/auth`; triggers named | constraint REMOVE + ADD both point to "keep now, graduate later" | **SURVIVE (right-sized)** |

### Assembly check

*"Do M1 (unified inbox) + M2 (capability-driven) + M3 (player-centric) + M4 (alert-board) compose into a coherent ops-console?"* — **Yes, and they produce an emergent architecture none has alone.**

**The composed console:** the operator logs in (P1) → the session carries a **capability set** (M2) → the sidebar renders **grouped-by-diamond** (M5) with capability-gated items/buttons (M2) → the **role-dependent home** presents the two faces: a glance-and-go **BOARD that is an exception surface** (M4 — *"is anything on fire?"*) and an **INBOX that is a unified triage index** (M1 — *"what needs me?"*) whose typed detail panes include the **player-centric verdict review loop** (M3 — *"watch → rule → next"*).

**Emergent candidate (assembly-only):** **both faces collapse to zero-surfaces.** The Board is **alert-zero** ("✓ nothing needs attention") and the Inbox is **inbox-zero** ("✓ queue clear"). The entire console reduces to **two questions per session — "anything wrong?" (board) + "anything to do?" (inbox)** — capability-rendered, with the highest-frequency loop (review) ergonomically optimized. This *two-zero-surfaces* property exists only at the intersection of M1 + M4 (both reframed as exception/zero surfaces) under M2's capability rendering — no single reframe produces it. **It is the sharpest one-line spec of the whole UI:** *a capability-rendered, two-zero-surface ops console.*

**Compose-point tension (surfaced, not a defect):** M1 (unified list) vs M3 (full-screen player-centric review). Resolution — the unified inbox is the **index/entry**; entering the verdict lane **transitions** the list to a thin rail and expands the player to center (the email pattern: list → open → focused mode). Unify the index; let a lane expand into its dedicated review mode.

### Axis coverage check

The candidate set varies along all the orthogonal axes the problem combines:

| Axis | Variant present |
|---|---|
| Inbox structure (unified ↔ typed) | M1 + its inversion |
| Gating source (capability ↔ role) | M2 + its inversion |
| Review ergonomics (player-centric ↔ form) | M3 + its inversion |
| Board semantics (exception ↔ metric) | M4 + its inversion |
| Sidebar organization (diamond-grouped ↔ flat) | M5 + its inversion |
| Home type (ops ↔ BI) | M6-A |
| Auth (password ↔ passwordless; +/− 2FA) | M7 both directions |

No relevant axis is left un-varied. The single-axis-inheritance bias (a frame carried wholesale from sensemaking) is countered — each axis has an explicit alternative that was tested, not assumed.

---

## Survivors & Dispositions

- **ACTIONABLE (multi-mechanism convergent, build-now shape):** M1 unified-index/typed-detail · M2 capability-rendered UI · M4 two-band alert board · M5 diamond-grouped sidebar · M3 *shape* (player-centric verdict lane) · M7 keep email+password+invite-link.
- **DEFERRED with revival trigger:** M3 keyboard batch-review polish (*trigger: verdict volume > ~20/day*) · M7 magic-link + 2FA-step-up (*trigger: settlement flag → `real_crypto`*).
- **REJECT-as-designed (frame-confirming):** M6-A BI-home · M6-B member-portal-in-app (→ separate future app, OUT).
- **EMERGENT (assembly):** the **two-zero-surface, capability-rendered ops console** — the synthesizing one-line spec; carry to Critique/Routelister as the headline.

**Headline for downstream:** the literal SV6 model ("staff-only ops console, shell + Board + Inbox, role-scoped") sharpens into **a capability-rendered console with two zero-surfaces** — the Board is *alert-zero* (exception surface, metrics kept small), the Inbox is *inbox-zero* (unified typed-lane index → typed detail panes, the verdict lane being a watch→rule→next review loop), the sidebar is *diamond-grouped* (grouping-now = gating-later), all gated by a **capability set derived from the same action→role registry the backend already reads** (UI ⟂ gate can't drift), with **auth kept email+password+invite-link** now and magic-link/2FA graduating on the real-money trigger.

---

## Telemetry

- **Generators applied:** 4 / 4 (Combination [M1] · Domain Transfer [M1/M2/M3] · Absence Recognition [M4] · Extrapolation [M3 deferral / M7 triggers — trend-extended to real-money/volume]).
- **Framers applied:** 3 / 3 (Lens Shifting [M3/M5] · Constraint Manipulation [M5 ADD · M7 ADD+REMOVE] · Inversion [M6 + every piece-level contrarian]).
- **Convergence:** **YES** — ≥ 3 mechanisms converge on the emergent *two-zero-surface, capability-rendered ops console* (M1 + M4 + M2 assemble it; M6's depth-check independently lands on the role-dependent-home it implies).
- **Survivors tested:** 8 / 8 load-bearing outputs carried through the 5-test table + assembly + axis-coverage.
- **Per-piece mechanism log:** M1:[combination, domain-transfer, inversion] · M2:[domain-transfer, inversion] · M3:[domain-transfer, lens-shift, inversion] · M4:[absence-recognition, inversion] · M5:[lens-shift, constraint-ADD, inversion] · M6:[inversion×2 + depth-check] · M7:[constraint-REMOVE, constraint-ADD].
- **Meta-decision-piece classification:** M1/M2/M3/M4/M5 = meta-decision (framing-semantic / evaluation-criterion). M6 = inversion-native. M7 = constraint-manipulation (both directions logged).
- **Piece-level Inversion compliance:** M1 satisfied · M2 satisfied · M3 satisfied · M4 satisfied · M5 satisfied (each has a named-assumption contrarian variant, tested, not auto-won). M7 both-direction-mandatory: satisfied (ADD + REMOVE both recorded).
- **Inherited Frame Audit:** did NOT fire (central assumption + each sub-assumption + each meta-decision commitment has an explicit, tested challenge — M6 + M4 + the per-piece inversions).
- **Failure modes observed:** none. (Not single-mechanism: 7 mechanisms. Not early-frame-lock: every survivor refined by its inversion. Not survival-bias: the uncomfortable M6 inversions were generated AND the per-piece contrarians forced the reject-direction into the set. Not premature-evaluation: generate-then-test held.)
- **Overall: PROCEED** — full coverage (4G + 3F), convergence on an emergent assembly candidate, all survivors tested, all meta-decision pieces inversion-compliant, audit clean.
