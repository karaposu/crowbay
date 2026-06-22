# Routelister — Dashboard UI design (onward route-field)

## User Input

**territory:** this inquiry's artifacts (`_branch.md` + the 6 discipline outputs: articulate_simple / surfacing / sensemaking / decomposition / innovation / critique). **goal:** turn the settled dashboard-UI DESIGN model into onward directions — the design decisions to confirm, the build (when revived) with its backend seams/dependencies, and the cross-finding reconciliation. The UI BUILD stays deferred (greenfield — no frontend exists; solo-founder / points-scale), so the field is mostly **confirm / develop-the-design / seed / reconcile**, not build-now. The concluded model (post-critique): a STAFF-ONLY web OPS CONSOLE — one role-scoped app (shell: sidebar+topbar+content) over the two faces (a glance-and-go **alert-board** + the primary **inbox** = a triage-only unified index → typed detail panes, the verdict pane = a player-centric watch→rule→next loop), **capability-rendered** (gate on capability-predicates, not role-strings) over a thin **/me role-resolution shim** (the critique's KEYSTONE — maps the flat `OPERATOR_USER_IDS` → a founder/all capability set today, re-sourced from `User.role`+registry later), a **diamond-grouped sidebar** (grouping-now = gating-later), auth = login + accept-invite (NO public signup surface). Critique refinements: R1 triage-only index · R2 the shim-keystone (capability-gating now / registry deferred) · R3 the open-`/auth/register` security flag. Save the route-map to routelister.md; the persistent index lives at `_route.md` (fresh — create it).

---

## Map Header

- **Identities enumerated:** 13 · **high-priority:** 5 · **mode:** root / project-space (breadth) · **entry:** fresh
- **Headline route:** R1 — the **/me role-resolution shim** (the keystone that converts the three "imagined backend" claims into one buildable seam).

## Route Index

| # | Direction | grain | kind | engagement | Priority |
|---|---|---|---|---|---|
| R1 | the /me role-resolution shim (the keystone) | project | teleological | DEVELOP | HIGH |
| R2 | the unified-index / typed-detail Inbox IA | project | epistemic | REFINE | HIGH |
| R3 | the capability-rendered gating model | project | teleological | DEVELOP | HIGH |
| R4 | the deferred role-authority backend (User.role + require_role + registry) | project | teleological | INVESTIGATE-FRONTIER | MED |
| R5 | the staff auth/onboarding IA (login + accept-invite) | project | teleological | DEVELOP | MED |
| R6 | the open `/auth/register` security flag | project | epistemic | DIAGNOSE | HIGH |
| R7 | the board-as-alert/exception surface | project | teleological | DEVELOP | MED |
| R8 | the recording-player review loop | project | teleological | DEVELOP | HIGH |
| R9 | the diamond-grouped sidebar | project | teleological | DEVELOP | LOW-MED |
| R10 | the unified console build-spec (consolidation) | project | epistemic | CONSOLIDATE | HIGH |
| R11 | the frontend build (when revived) | project | teleological | INVESTIGATE-FRONTIER | MED |
| R12 | reconcile the /me capability-surface back into the structural-surface finding | project | epistemic | CONSOLIDATE | MED |
| R13 | the extraction viewer's KYC-bytes PII-tier | project | epistemic | DIAGNOSE | LOW-MED |

---

## Per-route records

### R1 — the /me role-resolution shim (the keystone)
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** HIGH · **Confidence:** MED
- **Movement:** develop the critique's keystone into a concrete spec — a `/me` (session) payload that resolves the *flat* `OPERATOR_USER_IDS` membership into a **capability set** (`can_verify`/`can_release`/`can_faucet`/`can_resolve_dispute`/`can_invite_staff`…), exposed for the UI to render from.
- **WHY:** the critique's Phase-3.5 assembly found this is the single seam that makes C2 (capability-gating), C4 (role-on-session), and C5 (invite-source) *real instead of imagined* — today computed from the flat gate (operator ⇒ all-true), re-sourced from `User.role`+registry later with zero UI change.
- **Guidance Mode:** full
  - · "compute it backend-side from the EXISTING gate (`operator.id ∈ OPERATOR_USER_IDS` ⇒ founder/all), not from a role model that doesn't exist" (bc the shim must bind to built state, per D1)
  - · "make the capability *names* the contract the UI gates on; the *source* is swappable" (bc that's what gives scope-later = zero-UI-code)
  - Meaning-gaps:
    - the exact capability vocabulary (which predicates) — **mid** — the UI's whole gating surface keys off it; multiple plausible granularities (per-action vs per-section), but stub-able from the built action set
    - the payload shape (`/me` extension vs a new endpoint) — **low** — deferable; a thin additive read
    - the flat-gate→capability mapping rule — **low** — one obvious reading today (operator ⇒ all)

### R2 — the unified-index / typed-detail Inbox IA
- **grain/kind/engagement:** project-space / epistemic / **REFINE** · **Priority:** HIGH · **Confidence:** HIGH
- **Movement:** sharpen the load-bearing IA boundary the critique refined — the Inbox is a **triage-only unified INDEX** (common fields: type-chip, subject, age, one-line, deep-link; age-sorted) **client-composed over the 3 typed `/admin/worklist/*` fetches**, with the typed affordances living in the **detail pane** — and the merge is **NEVER a new merged endpoint** (that would resurrect the coupling the structural finding rejected).
- **WHY:** this is the spine of the Inbox; a plain build gets it wrong in two opposite ways (N bespoke pages, OR a merged-queue endpoint). The refinement names the exact boundary that avoids both.
- **Guidance Mode:** compact
  - · "act in the typed detail, never from the merged list" (bc the list is triage; acting-from-list forces a lossy common row)
  - · "one type-agnostic sort = age/oldest-first" (bc every parked decision has an age; it's the triage order)

### R3 — the capability-rendered gating model
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** HIGH · **Confidence:** MED
- **Movement:** develop the frontend consumption of R1 — the UI renders sidebar items + action buttons from the **capability predicates** (`show Release if can_release`), not from role-strings (`if role==operator`). Two layers: section-gating (sidebar) + action-gating (buttons).
- **WHY:** prevents the role-string-drift failure (D5) — scattered `if role==X` checks the eventual gate won't match; the UI and the gate share R1's one source.
- **Guidance Mode:** compact
  - · "every gate is a capability predicate, resolved from R1's `/me`" (bc that's the UI⟂gate no-drift guarantee)
  - · "today every predicate resolves true for the founder — the indirection is cheap insurance, not present complexity" (bc it answers the over-engineering prosecution)

### R4 — the deferred role-authority backend (User.role + require_role + the action→role registry)
- **grain/kind/engagement:** project-space / teleological / **INVESTIGATE-FRONTIER** · **Priority:** MED · **Confidence:** LOW
- **Movement:** when revived (first hire / role separation needed), open the identified-but-unbuilt role-authority backend — `User.role` + `require_role` + the action→role registry (the structural-surface finding's M1) — as R1's swapped capability *source*.
- **WHY:** the scope-later half of the model rests on this; today it is correctly deferred (solo founder = all roles), but it is the named dependency that activates role-scoping. Designed in `2026-06-21_11-49`, not built.
- **Guidance Mode:** compact
  - · "revive on the first-hire trigger, not before" (bc at solo scale it scopes nothing)
  - · "it slots UNDER R1 — swap the shim's source, the UI is untouched" (bc that's the seam's payoff)

### R5 — the staff auth/onboarding IA (login + accept-invite)
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** MED · **Confidence:** MED
- **Movement:** develop the dashboard's auth surface — a **Login** screen (the built `/auth` login) + an **Accept-invite / set-password** screen; **no signup screen**. The accept-invite flow depends on the un-built staff-invite endpoint.
- **WHY:** answers the user's "how login/signup will look" honestly (signup = invite-completion); the IA commitment (no signup screen) is real now, the invite endpoint is a named backend dependency. *(Deferred graduations: 2FA + magic-link, both tied to the `real_crypto` settlement trigger — not now.)*
- **Guidance Mode:** compact
  - · "the invite endpoint is designed-not-built — couple R5's accept-invite screen to R4's revival" (bc staff-provisioning needs the role-grant backend)

### R6 — the open `/auth/register` security flag
- **grain/kind/engagement:** project-space / epistemic / **DIAGNOSE** · **Priority:** HIGH · **Confidence:** MED
- **Movement:** investigate the exposure the UI surfaced — `/auth/register` (`auth.py:33`) is **OPEN public registration** (no auth dependency). Diagnose which audience it serves (member/platform web-auth?) and whether the staff dashboard's "no public signup" requires it gated/scoped/closed.
- **WHY:** the staff-only model asserts "no public signup" as settled, but the only built registration is open — a literal build pointing staff-onboarding at the existing `/auth` would inherit it. Security-relevant; in-scope to FLAG, out-of-scope to FIX in this design inquiry.
- **Guidance Mode:** compact
  - · "the dashboard must surface NO register screen regardless — this is about the ENDPOINT, not the UI" (bc the two are separable)
  - · "route this back to an auth/backend inquiry — it's a backend seam, not a UI build" (bc it exceeds the UI design layer)

### R7 — the board-as-alert/exception surface
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** MED · **Confidence:** MED
- **Movement:** develop the Board's real job (M4, critique-confirmed) — a **two-band** surface: a calm health strip (money-position cards + solvency + counts, over `/admin/overview`) ABOVE an **exceptions band** (solvency-at-risk, aging queue, stuck settlement, dispute) that is **empty-when-healthy**; every alert is a **deep-link (router), never an in-place action**.
- **WHY:** a money/trust board's value is exception-surfacing, not vanity charts; the deep-link-not-host boundary keeps it from becoming a second worklist (preserves anti-god-mode).
- **Guidance Mode:** compact
  - Meaning-gaps:
    - the exact alert taxonomy + thresholds (what counts as "aging"; the solvency-risk line) — **mid** — defines the board's whole content; multiple plausible threshold choices, but stub-able with sensible defaults and tuned later

### R8 — the recording-player review loop
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** HIGH · **Confidence:** MED
- **Movement:** develop the one load-bearing **custom component** — the verdict lane's player-centric **watch → rule → next** loop (stream `/admin/worklist/verdicts/{jump_id}/recording`; the frozen criterion rendered beside as the checklist; Verify/Reject). The **shape** is v1; the keyboard batch-review polish is DEFERRED (trigger: > ~20 verdicts/day).
- **WHY:** the product's highest-frequency core loop + the only non-standard-kit component; everything else leans on the admin-shell kit + the built API. Worth the most design care.
- **Guidance Mode:** compact
  - Meaning-gaps:
    - the criterion-display binding (where the frozen observable criterion comes from) — **mid** — the ruling depends on it; couples to the clarifier criterion concept (cross-product)
    - the recording stream/format handling (mime/byte_size are on the row) — **low** — deferable; standard player concerns

### R9 — the diamond-grouped sidebar
- **grain/kind/engagement:** project-space / teleological / **DEVELOP** · **Priority:** LOW-MED · **Confidence:** HIGH
- **Movement:** develop the sidebar grouped by the money/work/platform **diamond** headers (PLATFORM · MONEY · WORK + an always-everyone Board/Inbox band) — visible-all-now for the founder, the grouping BECOMES the gate when R4 lands.
- **WHY:** cheap (section headers) + self-documenting (teaches the diamond) + makes scope-later a no-op; the diamond IS the settled `User.role` target (no guess).
- **Guidance Mode:** compact
  - · "group by the SETTLED diamond, not an invented role list" (bc that's why grouping-now safely becomes gating-later)

### R10 — the unified console build-spec (consolidation)
- **grain/kind/engagement:** project-space / epistemic / **CONSOLIDATE** · **Priority:** HIGH · **Confidence:** MED
- **Movement:** consolidate the survivors (R1-R9) into the single canonical UI target the eventual frontend build follows — *"a capability-rendered ops console over a thin role-resolution shim; two zero-surfaces (alert-zero board + inbox-zero inbox); login+accept-invite; ops-dense on a standard admin-shell kit."*
- **WHY:** the emergent assembly headline; a build needs one coherent spec, not 9 scattered decisions — and the spec's keystone (R1) is what holds it together.
- **Guidance Mode:** compact
  - · "lead the spec with R1 (the shim) — it's the keystone the other pieces hang on" (bc the assembly check found the model coheres only through it)

### R11 — the frontend build (when revived)
- **grain/kind/engagement:** project-space / teleological / **INVESTIGATE-FRONTIER** · **Priority:** MED · **Confidence:** LOW
- **Movement:** the deferred next layer — the actual implementation (framework + admin-shell-kit choice, the components, wiring to the built `/admin` API). Greenfield; no frontend exists.
- **WHY:** this run fixes the DESIGN so the build has a settled target; the build itself is the explicit next-layer direction (the design's whole purpose is to de-risk it).
- **Guidance Mode:** compact
  - · "the kit/framework choice is the first build decision — an OPEN flag this design deliberately left to the build" (bc it's a build-time, not design-time, commitment)
  - · "P4 the inbox-framework is built ONCE; P5 panes plug in — build the framework before the panes" (bc that's the decomposition's key reuse / anti-bespoke-screens)

### R12 — reconcile the /me capability-surface back into the structural-surface finding
- **grain/kind/engagement:** project-space / epistemic / **CONSOLIDATE** · **Priority:** MED · **Confidence:** MED
- **Movement:** propagate this inquiry's refinement back to `2026-06-21_11-49__admin-dashboard-structural-surface` — the structural finding settled the action→role **registry** (M1) as the capability source; this UI design adds the concrete **near-term read-surface** (the R1 `/me` shim) the registry will later source. Reconcile the two so the structural finding reflects "capabilities-on-session (the shim) now, registry-sourced later."
- **WHY:** cross-finding coherence — the same pattern as the dispute-meaning feeding back to the structural dispute design; keeps the registry concept and its read-surface aligned across findings.
- **Guidance Mode:** compact
  - · "the shim is the registry's read-surface, not a competitor — frame it as the now-form of the same concept" (bc that's the reconciliation, not a contradiction)

### R13 — the extraction viewer's KYC-bytes PII-tier
- **grain/kind/engagement:** project-space / epistemic / **DIAGNOSE** · **Priority:** LOW-MED · **Confidence:** LOW
- **Movement:** investigate the still-open PII-tier decision — the extraction detail pane is **metadata-only** now (KYC proof bytes stay encrypted/withheld); diagnose whether/how a moderator ever views proof bytes (and under what authority/audit).
- **WHY:** a preserved open decision carried from the Proof-Uploading / KYC-encryption design; the UI leaves the seam (metadata-only) but the bytes-viewing policy is unresolved.
- **Guidance Mode:** compact
  - · "keep metadata-only as the safe default until the PII-tier is decided" (bc it's the data-minimization-preserving stance)

---

## Excluded (candidate-concepts considered, not routed — with reasons)

- **The member web-portal** — OUT of this territory's frame: a *separate app* (different audience = members/TG, different auth = public signup, different IA = my-tasks vs all-tasks oversight, different security posture). Not a direction *within* this staff dashboard's onward field; if/when launchers need web, it opens its OWN inquiry. (Pointer kept; the user's call on if/when.)
- **A merged-queue worklist endpoint** — actively rejected (structural-surface finding + R2): the UI unifies at the VIEW, the API stays typed. Listing it as a route would invite the coupling the design exists to avoid.
- **2FA / magic-link auth** — not separate routes: deferred graduations folded into R5/R6, both tied to the `real_crypto` settlement trigger. Listing them now would over-state the present (points-scale, no real money).
- **The keyboard batch-review polish** — not a separate route: a deferred sub-facet of R8 (trigger: >20 verdicts/day). Folded into R8's shape-now/polish-later split.

---

## Telemetry

- **Mode:** root / project-space (breadth) · **entry:** fresh (no prior `_route.md` for this inquiry) · created `_route.md`.
- **Identities enumerated:** 13 · **routes by kind:** teleological 8 (R1,R3,R4,R5,R7,R8,R9,R11) · epistemic 5 (R2,R6,R10,R12,R13) · **high-priority:** 5 (R1,R2,R3,R6,R8) + R10.
- **Individuations made:** split the **shim (R1)** from the **capability-gating model (R3)** (backend seam vs frontend rendering — distinct identities); split the **auth IA (R5)** from the **open-register flag (R6)** (UI surface vs backend exposure); merged `User.role`+`require_role`+registry into **one deferred role-authority backend (R4)** (they activate together, one dependency from the UI's view); split **R4 (build-when-revived)** from **R12 (reconcile-findings-now)** (different engagements).
- **Uncertain individuations flagged:** R4↔R12 (the role-authority backend vs its cross-finding reconciliation — lean-to-split kept them separate; mergeable if a consumer treats them as one). R10 (consolidation) borders the finding's job — framed as the forward build-spec concept, NOT "conclude the inquiry" (control-flow, excluded).
- **Stale entries:** none (fresh).
- **Convergence:** breadth sweep at identity resolution; a second pass surfaced only the Excluded candidates (no new live identities).
- **Frontier flags:** R11 (the frontend build) is itself a sub-territory frontier — "drill here" when the build is revived (it will spawn its own component-level routes).
- **Failure modes checked:** LAYER 1 — no Over-merge (lean-to-split applied at R1/R3, R5/R6); no Wrong-grain (identities, not manifestations — e.g., one route per concept, depth deferred to R11); no Goal-loss (every route biased to the confirm/develop/seed/reconcile goal); types fit the membership test. LAYER 2 — no Selection-creep (full field, no winner chosen — Priorities are attributive); no Process-coupling (concept-directions only; R10/R12 framed as concept-consolidation, not terminate/widen/merge-the-process); no Description-collapse (prescriptive moves, not explanations); no Manifestation-dump (compact at identity grain).
- **Self-assessment: PROCEED** — territory swept at identity resolution; the onward field is typed, guided, and compact; the keystone (R1) is the headline; cross-finding reconciliation (R12) and the deferred build (R11/R4) are explicitly seated. One FLAG-worthy item carried as a route, not a flag: R6 (the open-register exposure) routes back to a backend/auth inquiry.
