# Innovation — dashboard pre-build decisions

## User Input

`devdocs/inquiries/2026-06-22_16-03__dashboard-prebuild-decisions/_branch.md` + consume `sensemaking.md` + `decomposition.md` + `surfacing.md`. STRUCTURAL — non-obvious MOVES/REFRAMES on the readiness MODEL (the typed P0-P4, lens-filtered prioritization; PC1-PC6). Sharpen/harden/right-size; grounded in confirmed code + how browsers/HTTP/FastAPI work. Do NOT re-open the UI design or the role/capability backend. Seven targets: M1 shrink-the-gate · M2 cut-is-a-feature · M3 recording-seek re-rating · M4 the single deferral trigger · M5 the typed×lens scale as reusable · M6 contrarian-reject (build-it-all / premature) · M7 the two-checklists deliverable. Each generic/focused/contrarian + 5-test + Inherited Frame Audit + assembly check.

---

## Phase 1 — Seed

**Seed (type: dissatisfaction).** A plain reading of "what to resolve before building" produces a long, scary blocker-list — and the user's "at least 10" invites padding it. The seed is the gap between that fear-list and the truth the model already found: the genuine pre-build gate is tiny because the spine (the reads/actions) is built and the founder is admin. Innovation sharpens HOW the list is framed so it reads as *de-risking* (cheap, do-it-now) rather than *fear* (huge, scary), and hardens the one item where the optimism could be wrong (recording-seek).

**Methodology-mode consideration (seed-time, fires once).**
- **Inherited mode:** *Standard default* (balanced 4G+3F). The seed says "sharpen/harden/right-size" + names 7 targets across Generators (combination, domain-transfer, absence-recognition, extrapolation) and Framers (lens-shift, constraint-manip, inversion).
- **Alternative mode named:** *Contrarian-rethink (Framer-weighted)* — lead with the inversions (build-it-all / premature).
- **What follows under the alternative:** it would re-litigate the right-sizing sensemaking already settled HIGH; the contrarian work is warranted but *scoped* (M6 does it).
- **Decision:** **default (Standard).** Contrarian isolated to M6 + the Inherited Frame Audit. *Mode confirmed: Standard default.*

**Production-task framing.** The seed is a piece-list (PC1-PC6 → the targets). Meta-decision targets committing a framing the rest operates under: M1 (the gate is small) · M3 (recording-seek re-rated) · M2 (cut-is-a-feature) · M7 (the deliverable is two checklists) · M5 (the rating is a reusable scale). Each gets an explicit contrarian (inversion) variant below.

---

## Phase 2 — Generate

Each target → **generic** · **focused** · **contrarian** (the piece-level inversion, tested not assumed-to-win).

### M1 — The Shrink-the-Gate reframe  *(Combination + Lens Shift)*

- **Generic.** The pre-build list is shorter than it looks.
- **Focused.** The "huge pre-build list" is a **mirage created by reading the FULL design doc instead of the founder-only v1.** The spine — the Board (`/admin/overview`), the Inbox triage (the 3 worklist fetches + the recording stream + the extraction drill-down), and the verdict/release/faucet/verify actions — **already exists and works for the founder (= admin)**. So "before moving forwards" reduces to: **CORS** (one allow-list line) + a **build-stack decision** (`fe-admin/` reusing `fe/`'s `api()`) + **one technical call** (recording-seek) + **a couple of contract confirms**. That's an *afternoon of decisions*, not a project. The leverage a fear-list reading misses: the gate's size is set by what's *un-built that v1 needs*, and that set is nearly empty.
- **Contrarian (piece-level inversion).** *Reversed assumption: "the gate is small."* What if a hidden dependency makes it big? **Test → the only candidate is recording-seek** (the one un-built thing the core loop touches) — and M3 softens even that. Every other "gap" is either already-built (spine), cut (P2), or deferred (P3/P4). The inversion *confirms* the gate is small by failing to find a big hidden blocker (besides the one M3 handles). → SURVIVE (strengthened).

### M2 — Cut-is-a-Feature reframe  *(Lens Shift + Constraint Manipulation)*

- **Generic.** Cutting pages from v1 is fine.
- **Focused.** Cutting the **Tasks page / user-detail / dispute lane** is **NOT debt or compromise — it's correct scoping.** They have **no backend** (`/admin/tasks*`, `/admin/users/{id}`, the dispute entity all absent) **and no referent** (no disputes at points-scale; the founder sees tasks via the DB/member client). The cheapest resolution of a gap is to **not build it**. Reframe the P2 decisions from "omissions we're settling for" → "positive scope-setting that keeps v1 honest." A cut here *removes* a backend dependency rather than incurring one.
- **Contrarian (piece-level inversion, Constraint REMOVE).** *Reversed assumption: "cut them."* What if a cut item is actually load-bearing for the founder's daily work? **Test → REFINE the cut for user-detail only:** the Tasks page + dispute lane are clean cuts (no need now); but the founder *might* want to click a queue row → see that user's other jumps/history (a triage aid). **Resolution:** cut the *dedicated* Users-detail PAGE, but allow a lightweight inline expand from the Inbox/Users row using *already-returned* data (no new endpoint). So "cut" is right for the page; a zero-backend inline peek is the graceful middle. → SURVIVE (refined: cut the page, keep a no-endpoint inline peek).

### M3 — The Recording-Seek Re-rating  *(Domain Transfer ← browser/HTTP video semantics — the sharpest move)*

- **Generic.** Maybe "no range = can't seek" is too strong.
- **Focused.** Surfacing/sensemaking rated `/recording`'s missing HTTP range a **"P1 blocker — the player can't seek."** Tested against how `<video>` + HTTP actually work: a `<video src="/recording">` against a **full-body `Response` DOWNLOADS the whole clip**, and the browser **can seek WITHIN the fully-buffered data.** With the **20 MB `TG_FILE_LIMIT` cap**, the whole clip loads in seconds on localhost. So "no range" means **no instant-start, no seek-before-fully-loaded, whole-file-upfront — NOT "seeking is impossible."** **Re-rate ③** from *hard-P1-blocker* → **"P1-but-tolerable for v1 at the 20 MB cap; HTTP range (`StreamingResponse` + a `Range` handler, ~20 lines) is a GRADUATION for instant-start / larger files."** This materially shrinks the true v1 gate — the *one* real technical blocker softens to a known, acceptable degradation.
- **Contrarian (piece-level inversion).** *Reversed assumption: "full-load buffered-seek is good enough."* What if a target browser **gates seeking on range support** (sends a `Range`, and on a `200` full-body treats the stream as non-seekable for forward seeks past the buffer)? **Test → REFINE with a verify-step:** the claim has a real nuance — *some* browsers won't expose a working seekbar without a `206`/`Accept-Ranges`. So the honest rating is: **P1, tolerable-IF-verified; the fallback (a ~20-line FastAPI range handler) is small enough that it's a cheap must, not a project.** Either way ③ is **not a project-blocker** — it's "verify the browser behavior; add a tiny range handler if needed." → SURVIVE (refined: tolerable-pending-a-one-line-browser-check; range is a ~20-line fallback, never a blocker).

### M4 — The Single Deferral Trigger  *(Combination + Lens Shift)*

- **Generic.** The deferred stuff is for later.
- **Focused.** The **entire P3 cluster** — invite/accept-invite + per-read gating + per-action gating (the MIGRATE) + role-on-`/me`-for-others — activates at **ONE event: the first staff hire.** It's not N scattered "later"s; it's **one named trigger that flips the whole cluster from deferred to due.** And because the **capability shim + the role-authority EXPAND** already built the seam, the cluster is a **bolt-on, not a rework** (the UI gates on capabilities that re-source under it). Frame "the first hire" as the single gate, and P3 stops being a worry-set and becomes a *one-line revival condition*.
- **Contrarian (piece-level inversion).** *Reversed assumption: "P3 is one trigger."* Could a P3 item be needed *before* a hire? **Test → only `/me`-role borders it** (the founder's own sidebar grouping). But that's resolved in P2 (derive from capabilities, or add `role` cheaply) — so it's pulled OUT of the first-hire cluster, leaving P3 genuinely single-triggered. The inversion *sharpens* the boundary: `/me`-role is P2 (now-optional), the rest of P3 is one first-hire trigger. → SURVIVE (boundary sharpened).

### M5 — The Typed × Lens Rating as a Reusable Scale  *(Absence Recognition + Extrapolation)*

- **Generic.** The rating model is general.
- **Focused.** The **(TYPE × LENS) 5-tier scale** isn't just for this list — it's the **general shape of any "what's essential before X" question at a startup**: essentiality is *always* type-relative (build vs correctness vs scope vs security) and *always* horizon-relative (now vs a named future trigger). Name it as a **meta-output**: the deliverable isn't 17 ratings, it's a **rating model** that the next "are we ready for Y?" question reuses. Absence recognized: most readiness lists ship a flat scalar and silently lose the horizon axis.
- **Contrarian (piece-level inversion).** *Reversed assumption: "promote the scale as reusable."* Is that over-reach for a one-off list? **Test → DEFER the meta-claim:** the scale earned its keep on THIS list (it fixed the moderator-sees-money mis-rating); claiming it as a reusable framework is a single-instance over-generalization. **Resolution:** use it here, *note* it as a candidate pattern, don't promote it to a framework on one use. → DEFERRED (revival: if a 2nd/3rd readiness inquiry reuses it).

### M6 — Contrarian-to-Test-and-Reject  *(Inversion — the localized contrarian)*

- **Inversion A — "BUILD-IT-ALL-FIRST"** (back the full design — all endpoints, invite, gating, disputes — before the UI). **Test → REJECT.** Over-scopes v1 ~5×; the founder-only v1 needs *none* of it (spine exists, founder is admin). This is the **fear-list anti-pattern** the whole model exists to kill — the rejection is the sharpest statement of *why* the list is typed-and-lensed, not flat.
- **Inversion B — "THE-DASHBOARD-IS-PREMATURE"** (don't build at points-scale). **Test → REJECT.** Premature applies to the *full* design, not the *minimal v1*: the spine exists, the v1 gate is ~an afternoon, and the founder genuinely benefits from browser triage over by-hand ruling. *(Depth-check: invert again — "is even the v1 premature?" → no: the value is real now [triage], the cost is near-zero [reuse the spine]. The deferral the model commits is for the FULL design, which the inversion confirms.)*

### M7 — The Two-Checklists reframe  *(Absence Recognition — the deliverable's real shape)*

- **Generic.** The list could be grouped.
- **Focused.** The user asked for "a list … with how essential." The honest deliverable is **TWO horizon-scoped checklists, not one ranked blob:** **① BEFORE v1** (the small P0+P1 gate + the P2 cut-decisions) and **② BEFORE the first hire** (the P3 cluster) — plus a **③ SOMEDAY/security** footnote (P4). A single ranked list *hides* the lens (and would rank a first-hire item against a build item as if comparable); **two horizon-scoped checklists SHOW it** — the reader instantly sees "this is what blocks me NOW" vs "this is what I'll need WHEN I hire." The "≥10 items" is satisfied across the two lists (and honestly, not padded).
- **Contrarian (piece-level inversion).** *Reversed assumption: "two checklists beats one ranked list."* The user literally said "a list … how essential" — maybe they want one ranked thing. **Test → REFINE:** keep the typed essentiality *on each item* (honor "how essential"), but present under the two horizon headers (honor "a list"). So it's **one document, two sections, each item typed** — not two disconnected lists, not one flat blob. The inversion reconciles the user's wording with the lens. → SURVIVE (refined: one doc / two horizon sections / typed items).

---

## Inherited Frame Audit

**Step (i) — Seed's central assumption:** "the genuine pre-build gate is small (the spine exists; the founder is admin)." Sub-assumptions: recording-seek-is-tolerable (M3); cut-is-correct (M2); P3-is-one-trigger (M4); the-deliverable-is-two-checklists (M7).

**Step (ii) — meta-decision commitments:** M1 (gate-is-small) · M3 (seek re-rated) · M2 (cut-is-a-feature) · M4 (single trigger) · M7 (two checklists) · M5 (reusable scale).

**Step (iii) — Challenge scan:**
- *Central (gate-is-small):* **explicitly challenged** by M6-A (build-it-all → tests the over-scope) + M1's contrarian (hunts a big hidden blocker, finds only M3's). ✓
- *recording-seek-tolerable:* challenged by **M3's own contrarian** (the browser-gates-seek-on-range nuance → refined to verify-pending). ✓
- *cut-is-correct:* challenged by **M2's contrarian** (a cut item might be load-bearing → refined to keep a no-endpoint inline peek). ✓
- *P3-one-trigger:* challenged by **M4's contrarian** (a P3 item needed pre-hire → /me-role pulled to P2). ✓
- *two-checklists:* challenged by **M7's contrarian** (user said "a list" → refined to one-doc-two-sections). ✓
- *premature:* challenged + rejected by **M6-B**. ✓

**Step (iv) — Firing condition.** Every assumption has an explicit, tested challenge. **The audit does NOT fire.** *(No override needed — the contrarians + M6 supplied the challenges; notably M3's and M2's contrarians materially refined the optimism rather than rubber-stamping it.)*

---

## Phase 3 — Test

| Output | Novelty | Scrutiny survival | Fertility | Actionability | Mech-independence | Verdict |
|---|---|---|---|---|---|---|
| **M1 shrink-the-gate** | reframes "huge list" → "an afternoon" | survives (the contrarian found no big hidden blocker) | high — the headline | yes — names the ~4 real items | combination + lens-shift converge | **SURVIVE (strengthened)** |
| **M2 cut-is-a-feature** | cut as positive scoping | survives (refined: keep a no-endpoint inline peek) | high — frees v1 of 3 backend deps | yes — the P2 cut-decisions | lens-shift + constraint-REMOVE converge | **SURVIVE (refined)** |
| **M3 recording-seek re-rating** | corrects "no range = can't seek" via real video/HTTP semantics | survives (refined: tolerable-pending-a-browser-check; ~20-line range fallback) | high — softens the one real blocker | yes — verify browser, add range if needed | domain-transfer + the contrarian's verify-step converge | **SURVIVE (refined — the sharpest move)** |
| **M4 single deferral trigger** | the whole P3 cluster = one first-hire gate | survives (boundary sharpened: /me-role → P2) | high — P3 becomes one revival condition | yes — name the trigger | combination + lens-shift converge | **SURVIVE (sharpened)** |
| **M5 reusable scale** | the typed×lens model as a pattern | survives (deferred — single-instance) | medium — a candidate pattern | note, don't promote | absence-recognition + extrapolation | **DEFERRED (revival: 2nd reuse)** |
| **M6-A reject build-it-all** | — (confirms typed-lens) | n/a (rejection) | the sharpest "why not flat" | confirms the model | inversion | **REJECT-as-designed** |
| **M6-B reject premature** | — (confirms v1-now) | n/a (rejection) | fixes premature→full-design-only | confirms build-now | inversion + depth-check | **REJECT-as-designed** |
| **M7 two-checklists** | the deliverable is horizon-sectioned | survives (refined: one doc / two sections / typed items) | high — the finding's shape | yes — the output format | absence-recognition + the contrarian reconcile | **SURVIVE (refined)** |

### Assembly check

*"Do shrink-the-gate (M1) + recording-seek-re-rating (M3) + cut-is-a-feature (M2) + the-single-deferral-trigger (M4) compose into 'the v1 gate is an afternoon, not a project'?"* — **Yes, and they produce the finding's headline.**

**The composed claim:** the pre-build gate for the founder-only v1 is **small and cheap** because (M1) the spine is built, (M2) the missing-backend pages are *cut* not built (removing dependencies, not adding them), (M3) the one real technical blocker (recording-seek) softens to a tolerable degradation with a ~20-line fallback, and (M4) the entire scary multi-staff cluster collapses to **one deferred trigger** (the first hire) on an already-built seam. **Emergent one-liner:** *"Before moving forwards" = an afternoon of decisions (CORS, the stack, the seek-call, two contract-confirms) + a set of honest cuts — because the work that scares the list is either already built, deliberately cut, or one trigger away.* And (M7) the right way to *present* it is two horizon-scoped sections so the lens is visible. None of the individual reframes yields this "afternoon not a project, shown as two horizons" shape alone.

### Axis coverage check

| Axis | Variant present |
|---|---|
| Gate size (small ↔ large/hidden-blocker) | M1 + its contrarian |
| Gap-resolution (cut ↔ build) | M2 + its contrarian |
| Recording-seek (tolerable ↔ hard-blocker) | M3 + its contrarian |
| Deferral (one-trigger ↔ scattered/pre-hire-need) | M4 + its contrarian |
| Scope (minimal-v1 ↔ build-it-all ↔ premature) | M6-A + M6-B |
| Deliverable shape (two-sections ↔ one-list) | M7 + its contrarian |
| Rating model (reusable ↔ one-off) | M5 + its contrarian |

No relevant axis un-varied.

---

## Survivors & Dispositions

- **ACTIONABLE:** M1 shrink-the-gate · M2 cut-is-a-feature (+ the no-endpoint inline peek) · **M3 recording-seek re-rated** (tolerable-pending-browser-check; ~20-line range fallback) · M4 single deferral trigger (/me-role pulled to P2) · M7 two-horizon-sections-typed-items (the deliverable shape).
- **DEFERRED:** M5 the reusable typed×lens scale (revival: a 2nd/3rd readiness inquiry reuses it).
- **REJECT-as-designed:** M6-A build-it-all · M6-B premature.
- **EMERGENT:** *"the v1 gate is an afternoon, not a project"* — the synthesizing headline.

**Headline for downstream:** the readiness list sharpens from a scary flat blocker-list into **"the founder-only v1 gate is an afternoon": the spine is built (M1), the missing-backend pages are cut not built (M2), the one real technical blocker (recording-seek) is a tolerable degradation with a ~20-line fallback (M3 — the sharpest correction), and the multi-staff cluster is one deferred first-hire trigger on a built seam (M4) — presented as two horizon-scoped sections of typed items (M7).**

---

## Telemetry

- **Generators applied:** 4 / 4 (Combination [M1/M4] · Domain Transfer [M3] · Absence Recognition [M5/M7] · Extrapolation [M5 / M6-B depth-check]).
- **Framers applied:** 3 / 3 (Lens Shifting [M1/M2/M4] · Constraint Manipulation [M2 REMOVE] · Inversion [M6 + every piece-level contrarian]).
- **Convergence:** **YES** — ≥3 mechanisms (M1+M2+M3+M4) converge on the emergent "afternoon-not-a-project" headline.
- **Survivors tested:** 8 / 8 through the 5-test table + assembly + axis-coverage.
- **Per-piece mechanism log:** M1:[combination, lens-shift, inversion] · M2:[lens-shift, constraint-REMOVE, inversion] · M3:[domain-transfer, inversion] · M4:[combination, lens-shift, inversion] · M5:[absence-recognition, extrapolation, inversion] · M6:[inversion×2 + depth-check] · M7:[absence-recognition, inversion].
- **Inherited Frame Audit:** did NOT fire (central + each sub-assumption challenged; M3's + M2's contrarians materially refined the optimism, not rubber-stamped).
- **Failure modes observed:** none. (Not survival-bias: the optimistic claims [gate-is-small, seek-tolerable] were each adversarially tested and *refined*, not waved through — M3 added a verify-step + fallback; M2 added the inline-peek.)
- **Overall: PROCEED** — full coverage (4G+3F), convergence on the emergent, all survivors tested, audit clean. Hand to Critique — flag M3 (the recording-seek re-rating) as the claim most worth a hard adversarial check (it softens the one real blocker).
