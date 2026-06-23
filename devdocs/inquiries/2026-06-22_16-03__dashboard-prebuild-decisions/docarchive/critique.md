# Critique — dashboard pre-build decisions

## User Input

`devdocs/inquiries/2026-06-22_16-03__dashboard-prebuild-decisions/_branch.md` + consume ALL prior outputs. STRUCTURAL layer (the pre-build readiness list — typed P0-P4, lens-filtered). Ground every verdict in the CONFIRMED code + how browsers/HTTP/FastAPI work + the solo-founder reality. Especially: (1) M3 the recording-seek re-rating [sharpest], (2) M1 shrink-the-gate / "afternoon" + the under-rated risks, (3) M2 cut-is-a-feature, (4) M4 single deferral trigger, (5) M7 two-checklists + typed×lens, (6) right-sizedness + the ≥10 delivery. SURVIVE/REFINE/KILL + landscape + coverage + PROCEED/FLAG/RE-RUN. Save to critique.md.

---

## Code grounding (external anchors — confirmed this session)

| Referent | Actual | Bearing |
|---|---|---|
| The spine | `/admin/overview` + the 3 `/admin/worklist/*` + `…/recording` + `…/extractions/{user_id}` + the action POSTs — all BUILT; founder = admin | C2 |
| Action contracts | verdict `{outcome: Literal["verified","rejected"]}`; release no-body; verify `VerifyIn {attributes: dict, identity_confirmed: bool}` — SIMPLE + confirmed | C2 |
| `/recording` | full-body `Response(content=bytes, media_type=mime)` — **no `Accept-Ranges`**; `TG_FILE_LIMIT_MB = 20` | C1 |
| `VerdictQueueRow.proof_id` | **NULLABLE** — a SUBMITTED jump can have no recording | C2 |
| auth | `/auth/login` open to any user; `/auth/me` → empty caps for a non-staff member; `/admin` reads `require_operator`-gated | C2 |

Browser/HTTP behavior (external anchor for C1): `<video>` elements request media with a `Range` header; **Safari in particular requires a `206 Partial Content` / `Accept-Ranges` response to play+seek reliably** (a `200` full-body is poorly handled). Chrome/Firefox are more forgiving (will download a `200` and seek within the buffer) but seeking is not guaranteed across all versions without range support. → the full-load-seek claim is browser-dependent, not reliable.

---

## Phase 0 — Dimensions

| # | Dimension | What it asks | Weight | From |
|---|---|---|---|---|
| D1 | **Code-fidelity** | Does the rating match what's actually built + how the platform behaves? | **CRITICAL** | the anchors |
| D2 | **Honest-sizing** | Is the essentiality/size rating honest — neither a fear-list (over) nor too-rosy (under)? | **CRITICAL** | the user's "how essential" + the de-risk WHY |
| D3 | **Completeness (no glossed v1 work)** | Does the v1 list include the small-but-necessary correctness items? | HIGH | de-risk-the-build |
| D4 | **Deliverable-fit** | Does the shape (two horizons, typed items) fit "a list with how essential," ≥10? | HIGH | the explicit ask |
| D5 | **Build-divergence-prevention** | Does the list prevent what a plain build gets wrong (over-scope / a real gap)? | HIGH | the value |
| D6 | **Parsimony** | Over-engineered for a decision-list? | MED | Elegance |

**Frame-premise test** (the candidate-space rests on the innovation's optimism). Premise: *"the v1 gate is small (an afternoon)."* What-if-wrong: if a "small" item is actually browser-dependent-unreliable (recording-seek) or if several glossed correctness details add up, "an afternoon" is wrong and the build hits friction. → tested in C1 + C2 (both fire partial corrections). The frame-premise test is doing its job: the optimism is right in SHAPE but tested for NUMBER.

---

## Phase 1 — Fitness landscape

- **Viable:** claims grounded in built state + honest sizing (M2 cuts, M4 trigger, M7 shape, the typed×lens model).
- **Boundary:** the optimistic claims that are right-in-shape but need a number/resolution correction (M3 recording-seek; M1 "afternoon").
- **Dead:** any claim that would ship a broken player (gamble on browser seek) or call the v1 "done" while glossing proof_id-null / the no-access state. (Avoided once C1/C2 refine.)
- **Unexplored:** none material (the spine + contracts are confirmed).

---

## Phase 2-3 — Verdicts

### C1 — M3 the recording-seek re-rating — **the sharpest**
- **Prosecution (D1, external-anchor):** the "full-load buffered-seek is good enough" claim is **browser-dependent and unreliable.** `<video>` requests media with a `Range`; **Safari requires a `206`/`Accept-Ranges`** to play+seek reliably — against a `200` full-body it often fails to play or seek at all. So "the browser can seek within the buffer" is a *gamble*, not a fact; shipping the degraded full-load risks a player that's broken in Safari and flaky elsewhere.
- **Defense:** the re-rating's CORE claim is correct — this is **not a project-blocker.** A FastAPI range handler is genuinely small (parse `Range`, return `206` + `Content-Range` + the byte slice + `Accept-Ranges: bytes` — ~30-40 lines, a touch more than "~20" but trivial).
- **Collision → REFINE.** M3 wins that ③ is NOT a project-blocker (defense holds); but the *resolution* is wrong — "ship the degraded full-load and gamble on browser seek" should be replaced by **"just add the small range handler."** It's cheap enough that adding it *beats* gambling on browser full-load behavior (and it's the only path that works in Safari). **Precise verdict: ③ stays P1, restated as "add a ~30-40-line `Range` handler to `/recording`" — a small must, not a hard call, not a tolerated degradation.** (The "tolerable no-seek for v1" framing is dropped.) D1 ✓.

### C2 — M1 shrink-the-gate / "afternoon" + the under-rated risks
- **Prosecution (D3):** "an afternoon" UNDER-rates real correctness work the design glosses: **(a) `proof_id = NULL`** — the verdict worklist includes SUBMITTED jumps with no recording; the verdict pane must show a "no recording — rule on the description / criterion only" state, not a broken `<video>`; **(b) the no-access auth state** — any member can `/auth/login` at the dashboard origin → `/auth/me` empty caps → the console must render "no staff access," not a blank/broken screen; **(c)** the range handler (C1). Each is small, but together they push "an afternoon" toward "a day or two."
- **Defense:** the CORE claim survives — the gate is *small, not a project*: the spine exists, the contracts are confirmed-simple (D1), so the bulk is wiring. "An afternoon" is the right *order of magnitude* (small), and these are each a null-check / an empty-state / a 40-line handler.
- **Collision → REFINE.** M1's shape SURVIVES (code-confirmed: small gate). But the *number* is too rosy → **REFINE "an afternoon" → "a day or two," and ADD the three glossed items to the v1 list as P1-correctness:** ③-as-range-handler, proof_id-null handling, the no-access auth state. The v1 list grows by ~3 small items but stays small — and is now honest. D2 ✓ D3 ✓.

### C3 — M2 cut-is-a-feature
- **Prosecution:** cutting the Tasks page / user-detail / dispute lane might remove something the founder needs for daily triage.
- **Defense:** the cuts are correct — Tasks page + dispute lane have **no backend AND no referent** (no disputes at points-scale; tasks are visible via the DB/member client). The M2-contrarian refinement is right: **cut the dedicated user-detail PAGE, but keep a no-endpoint inline peek** from an Inbox/Users row using already-returned data (jumper_id, task_desc, status) — a triage aid that adds zero backend.
- **Collision → SURVIVE.** Caveat (D5): the inline peek is limited to what the rows already carry; a richer per-user history needs `/admin/users/{id}` which stays cut. State the peek as "minimal, from row data." D5 ✓.

### C4 — M4 the single deferral trigger
- **Prosecution:** is the P3 cluster really one trigger with no pre-hire need / rework?
- **Defense:** confirmed — the dashboard gates on `/auth/me` **capabilities**, which **re-source under the role model** (the capability shim + role-authority EXPAND already built that seam), so when roles activate at the first hire the UI needs **zero rework** (same capability names, new source). The cluster (invite + per-read/per-action gating) genuinely flips on at one event. **`/me`-role pulled to P2 is correct:** the founder = admin holds all capabilities → all sidebar groups show → grouping is **derivable from capabilities** without `role`; `role` is needed only for the cosmetic role *chip* (display "admin"), which is itself derivable. So role-on-`/me` is genuinely optional-now (P2).
- **Collision → SURVIVE.** D5 ✓.

### C5 — M7 two-checklists + the typed×lens model
- **Prosecution:** does "one doc, two horizon sections, typed items" over-engineer "a list with how essential"? Is typed×lens cleverness the user didn't want?
- **Defense:** the two-horizon shape **honors** the ask (typed items = "how essential"; under horizon headers = "a list") and is the *honest* answer, because essentiality here genuinely IS context-dependent — the **moderator-sees-money proof** shows a flat scalar would mis-rank it (high-security on paper, moot now). The lens isn't cleverness; it's what prevents the fear-list.
- **Collision → SURVIVE.** Caveat (D6): keep the *presentation* plain — lead with the two horizons + a one-word essentiality per item; don't drown the user in "P0-P4" jargon (the tiers are the internal model; the finding should read as a plain prioritized list). D4 ✓ D6 ✓.

### C6 — Right-sizedness + the ≥10 delivery
- **Prosecution:** a 7-discipline loop for a decision-list is heavy; after the cuts/defers, are there ≥10 *distinct* items, or does the list collapse below 10?
- **Defense:** the list has **17 items** across the tiers (well above 10), and they're genuinely distinct decisions (not padded) — the cuts/defers don't remove them, they *classify* them. The loop's value over a quick list: the typed×lens model + the recording-seek correction + the honest "small gate" headline. The user explicitly invoked `/traverse` (opted into the full treatment).
- **Collision → SURVIVE.** The ≥10 is delivered honestly. D4 ✓. Caveat: the finding must present the 17 legibly (the two horizons + plain essentiality), not as discipline-jargon.

---

## Phase 3.5 — Assembly check

The survivors + the two refinements compose into the finding cleanly — and the refinements *strengthen* it:

**The finding's shape:** a **one-doc, two-horizon checklist** (BEFORE-v1 / BEFORE-first-hire + a P4 footnote) of **typed items**, where:
- the **BEFORE-v1 gate is small but honest — "a day or two"** (C2): CORS · the build-stack decision · **add the `/recording` range handler** (C1) · handle `proof_id = null` in the verdict pane · the no-access auth state · the (already-confirmed-simple) action contracts · the P2 scope-cuts (Tasks/user-detail/dispute/forward-caps/multi-coin, with a no-endpoint inline peek);
- the **BEFORE-first-hire cluster is one deferred trigger** (C4) on a built bolt-on seam (invite + per-read/per-action gating + role-on-`/me`);
- the **P4 footnote** (2FA, open-register hygiene, notifications, empty-states).

**Emergent (corrected headline):** *"Before moving forwards" on the founder-only v1 is **a day or two**, not a project — the spine is built and the contracts are simple, so the real work is one small backend add (the range handler) + a few correctness states (proof_id-null, no-access) + a set of honest scope-cuts; everything that scares the list is built, cut, or one first-hire trigger away.* The critique's net: the optimism was **right in shape** (small gate, deferred cluster) and needed two honesty corrections — **the number** (afternoon → day-or-two, +3 small items) and **one resolution** (recording-seek: add the handler, don't tolerate no-seek). Both HARDEN, none kill.

---

## Phase 4 — Coverage, convergence, signal

**Coverage:** all 6 load-bearing claims evaluated against the critical dims (D1 code-fidelity, D2 honest-sizing) + the high dims (D3/D4/D5); external anchors cited (the code + the documented browser range behavior). No claim unexplored.

**Landscape stability:** STABLE — M3 + M1 moved from "boundary (too-rosy)" to "viable (corrected)"; the rest viable. No oscillation.

**Convergence:** clean SURVIVEs (C3, C4, C5, C6) + two REFINEs (C1, C2) that converge on ONE corrective theme — *the optimism is right in shape, honest-up the number + the one resolution.* Decreasing new information.

**Signal: PROCEED (TERMINATE).** The readiness model SURVIVES. Two refinements: **(R1)** recording-seek → **"add a ~30-40-line `Range` handler to `/recording`"** (a small P1 must; drop the "tolerate no-seek" framing — it's browser-unreliable, esp. Safari); **(R2)** honest-up the v1 gate from "an afternoon" → **"a day or two," adding the three glossed P1-correctness items** (the range handler, `proof_id = null` handling, the no-access auth state). Plus the carry-throughs: present as two horizons / plain essentiality (C5/C6); inline peek not a user-detail page (C3).

---

## Convergence Telemetry

- **Dimension coverage:** 6 dims (2 critical, 3 high, 1 med); D1 (code-fidelity) + D2 (honest-sizing) carried the load and discriminated (C1/C2 boundary→viable vs C3/C4/C5/C6 viable).
- **Adversarial strength:** STRONG — the prosecution landed a real external-anchor correction on C1 (Safari/range behavior — the full-load-seek claim was a gamble) and a real completeness gap on C2 (proof_id-null + no-access), not nitpicks; defenses recovered the cores; collisions → REFINE (absorb-the-fix, the model's shape was right).
- **Landscape stability:** STABLE.
- **Clean SURVIVE exists:** YES (C3, C4, C5, C6).
- **External grounding:** PRESENT (code cited + documented `<video>`/range behavior). Mechanism-independence: **validated**.
- **Failure modes checked:** not Rubber-Stamping (two real code/behavior-grounded REFINEs — the M3 optimism was NOT waved through); not Nitpicking (the REFINEs are on CRITICAL dims D1/D2 and the model's value [D5] was credited); not Wrong-Dimensions (honest-sizing D2 = the exact plane where the "afternoon" optimism could fail; the frame-premise test fired); not External-Grounding-Absence (anchors cited). None observed.
- **Overall: PROCEED** — sufficient coverage + convergence on the two honesty-corrections + clean survivors; hand R1/R2 + the corrected "day-or-two, two-horizon" shape to Routelister.
