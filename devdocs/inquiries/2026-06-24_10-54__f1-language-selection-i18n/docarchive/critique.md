# Critique — F1 i18n design: load-bearing claims

## User Input

> Adversarially evaluate the load-bearing claims of the i18n design (spine M1 + decomposition + innovation), grounded in the live code + the solo-founder / PRE-PILOT reality. SURVIVE/REFINE/KILL per claim + fitness landscape + coverage + PROCEED/FLAG/RE-RUN. Special attention: #2 the TIMING/priority (does i18n belong now, given the unrun money-loop pilot?) and #1 (is "forced" precise?). [Full claim list + code facts in the branch/grounding.]

---

## (a) Dimensions + weights

| Dimension | Weight | Extracted from |
|---|---|---|
| **Correctness** | critical | does the claim hold against the verified code? |
| **Timing-fitness** *(project-specific risk dim)* | **critical** | the money loop is the priority gap; the pilot is unrun (id 7 = 0 POINTS); solo founder — *is this the right thing NOW?* |
| **Feasibility (solo-founder cost)** | high | one person, pre-launch |
| **Elegance / right-sizing** | high | minimum sufficient; gold-plating check |
| **Coherence (codebase fit)** | high | pure-API-client bot; shared-module reality |
| **Robustness** | medium | RU plurals, mis-defaults, copy-rot |

**Frame-premise test (fires — the candidate-space rests on inherited commitments):** load-bearing premises = (i) "the i18n/onboarding track is worth building"; (ii) "store on User is forced"; (iii) "build before F2–F6." The what-if-wrong prosecution of (i) **IS** claim #2 (timing) — the design assumes i18n belongs in the build queue now; that premise is the one most able to invalidate the whole candidate-space, so timing-fitness is weighted critical. **External anchor:** the source code (grep/read-verified) — claims are checkable, not structural-only → no quarantine.

## (b) Fitness Landscape

- **Viable:** the **spine** (storage=`User.language`; mechanism=catalog+`t()`+middleware; `language_code`-seeded picker; ~75-string surface) — high correctness + coherence.
- **Boundary (needs refinement):** the **timing** (right design, wrong slot in the sequence); the **"forced" wording**; **HC#2's solution** (over-specified); the **error-subset cost** (unverified); **P12 at pilot** (premature).
- **Dead:** none of the spine. (The only "dead" thing is the *implicit* "build the full i18n track before the pilot.")
- **Unexplored:** the actual *pilot-user language profile* (are the invited pilot users TR/RU or English?) — the swing fact the timing verdict depends on.

## (c) Claim Verdicts (prosecution · defense · collision)

### Claim 1 — "Storage is FORCED" → **REFINE**
- *Prosecution:* "forced" overstates. Steelman bot-side: a bot-**local persistent store** keyed by `telegram_id` (not FSM) could hold language; the server renders English. The FSM-wipe (C1) only kills FSM, not a bot-local store — so bot-side is *technically* viable.
- *Defense:* that steelman concedes English server surfaces (the half-localized leak), and a bot-local store **re-implements `User.language` in a second place** — duplicating identity the bot already reaches via the API. For ANY server-rendered localization (C2: notifications web-polled, user-reachable errors), the language MUST be on the shared row.
- *Collision:* the steelman survives **only in bot-copy-only (T1) scope**; it dies the moment scope ⊇ server surfaces. And even at T1 it's *pointless* (a needless second store). So the conclusion (`User.language`) stands, but "forced" is imprecise.
- **Constructive:** restate as — *"`User.language` is the right home unconditionally (the bot already reaches User via the API, so it's the cheapest store), and strictly forced once scope includes any server-rendered surface. Bot-local storage is viable only for bot-copy-only scope and is a needless duplicate even there."* The conclusion is unchanged; the *reason* sharpens from "impossible otherwise" to "the cheapest home + forced at T2."

### Claim 2 — TIMING / priority *(the headline)* → **REFINE (high-severity reorder)**
- *Prosecution:* the founder has **not run the points pilot** (id 7 = 0 POINTS; the money loop is the stated priority gap). i18n came from **refine-1 onboarding polish**. A ~75-string refactor + migration + middleware + picker **before the core loop is proven live** is the classic solo-founder misordering — polishing onboarding for users who can't yet complete the loop. "Build-before-F2–F6" is true *within* onboarding but **masks that the whole onboarding/i18n track sits behind the pilot.**
- *Defense (two honest counters):* (a) the audience is plausibly **TR/RU-first** (Turkish founder; TR/RU chosen deliberately) — if the **invited pilot users are Turkish**, an English-only bot could **depress engagement and confound the demand signal**, making T1 i18n a pilot *enabler*, not polish. (b) The **dogfood** pilot (founder solo, reads English) needs **zero** i18n; only the **invited** pilot with real TR/RU users does.
- *Collision:* prosecution wins the general claim (don't build the full i18n track before the loop is proven); defense forces a **split by pilot phase**. The money-loop **dogfood/technical proof needs no i18n**; the **invited TR/RU pilot** needs at least **T1 (bot copy)** in the users' language to get an honest demand signal.
- **Constructive (the reorder):** **(1)** run the money-loop **dogfood in English first** — prove the loop end-to-end (no i18n); **(2)** *then*, gated to the **invited-pilot step**, build **T1 bot-copy i18n** (in the invited users' language) **iff** those users aren't English; **(3)** server tiers (T2) + web (T3) **post-pilot**. i18n is **neither "now" (before any pilot) nor "post-launch"** — it's gated to *"just before the first non-English invited pilot."* This deep-dive's design is the right *blueprint*; this is its right *slot*.

### Claim 3 — HC#1 (shared-module seam) → **SURVIVE** · HC#2 (API+cache language read) → **REFINE**
- *HC#1:* both bot and FastAPI live under `src/`; a neutral `src/i18n/` is trivially importable by both — there's no "forbidden," just "don't bury the catalog inside `src/bot/`." Real, low-severity, correctly flagged. **SURVIVE** (a placement note).
- *HC#2 prosecution:* at pilot scale (a handful of users), a per-update language fetch is fine; the "API+cache" is premature infra. *Defense:* an extra round-trip per message adds latency, and language is already obtainable in the `ensure_account`/`me` call the bot **already makes**. *Collision:* the constraint is real (the bot genuinely can't DB-read), but the **solution is over-specified**. **Constructive:** **piggyback language on the existing bridge/`me` response** (no new call); skip the caching layer at pilot (or a trivial per-process dict). Don't build cache infrastructure.

### Claim 4 — Cost estimates (~75 strings; ~10–20 user-reachable errors) → **REFINE / FLAG**
- ~75 is grep-derived → **SURVIVE**. The **~10–20 user-reachable errors is unverified** (nobody enumerated which of the 98 `HTTPException`s actually reach a user via `friendly_api_error`). **Constructive / FLAG:** before committing T2 cost, **enumerate the user-reachable error subset** (a 20-min grep of the raises on the user paths: `POST /tasks`, `/jump`, `/verdict`, `submit-proof`, `/wallet/faucet`). Don't price T2 on a guess.

### Claim 5 — RU/TR plural trap → **SURVIVE (scoped + defused)**
- *Prosecution:* overblown — the copy is **label-style** ("Budget: {n} USDT", "{n} Jumper(s) × …"), which dodges agreement, and the founder writes TR by hand. *Defense:* RU genuinely can't render "{n} <noun>" plurals from one template. *Collision:* **real but scoped to RU count-nouns and largely defused** by the existing label-style + hand-written TR. It's a **copy guideline, not an architecture change** — do NOT adopt Fluent/ICU for the pilot on this basis. **Constructive:** one-line guideline ("in TR/RU copy, avoid number-prefixed inflected nouns; keep label-style"). Innovation's I1 verdict confirmed.

### Claim 6 — P11 / P12 / I2-deferral
- **P11 (change-language affordance)** → **SURVIVE (small; merge into P6)** — tiny (Profile button + `/lang`), and it de-risks a `language_code` mis-default. Not a separate heavyweight piece.
- **P12 (catalog-completeness test)** → **REFINE (defer)** — right idea, but at 75 keys / pre-pilot it's optional; it **earns its keep as copy grows (F2–F6+) or a 2nd translator joins**. Keep as a named guard; don't gate the pilot on it.
- **I2 deferral (picker vs auto-detect)** → **SURVIVE (correct to defer; sharpen)** — genuinely a UX/audience call. **Constructive:** for a **TR/RU-on-possibly-English-phones** audience, auto-detect would **mis-default** many → lean to the founder's **explicit picker**, seeded from `language_code`. Deferral stands; recommendation sharpened.

### Claim 7 — Scope right-sizing → **REFINE**
- *Wrongly IN (gold-plating):* the **full i18n track before the pilot** (claim 2); **T2 before the loop is proven**; **P12 at pilot** (claim 6). *Wrongly OUT:* `fe/` — correct (the pilot is bot-first). *Collision:* the **tiering is right-sized as a roadmap**, but the **first ship should be leaner**: gate i18n to the invited pilot, ship **only T1 bot-copy** in the invited language, defer the rest. **Constructive:** keep the tiers as the roadmap; cut the *first build* to T1-gated-to-invited-pilot.

## (d) Coverage Map

| Region | Status |
|---|---|
| Spine (storage/mechanism/picker) | covered — SURVIVES; correctness + coherence high |
| Timing/sequencing | covered — REFINE (high-severity reorder), the headline |
| Coupling realism (HC#1/HC#2) | covered — HC#1 survive, HC#2 refine (simplify) |
| Cost honesty | covered — ~75 solid, error-subset FLAGGED |
| i18n correctness edges (RU/TR plurals) | covered — survive, scoped+defused |
| Innovation additions (P11/P12/I2) | covered — survive/defer/sharpen |
| **Pilot-user language profile** | **UNEXPLORED** — the swing fact (are invited users TR/RU or EN?) the timing verdict hinges on; the founder holds it |

## (e) Signal

**TERMINATE → PROCEED.** A clean SURVIVE exists (the spine). The high-value output is the **REFINE on timing** — *right design, wrong slot*: run the money-loop dogfood in English first, gate **T1 bot-copy i18n** to the **first non-English invited pilot**, defer server tiers + web. Plus 4 sharpening refinements (forced→conditional; HC#2 piggyback-not-cache; verify the error-subset; defer P12; merge P11 into the picker; lean explicit-picker for this audience). No KILLs — nothing in the spine is dead.

## Assembly + Convergence Telemetry

- **Emergent architecture (Phase 3.5):** *"Right design, wrong time — gate it to the invited pilot."* The spine + the reorder + the simplifications compose into a single corrected recommendation: build the loop first, then the leanest i18n (T1) exactly when a non-English user is about to be invited.
- **Dimension coverage:** 6 dims incl. the critical project-specific **timing-fitness**; frame-premise test fired (timing). **Adversarial strength: STRONG** (every claim got a real steelman; the timing prosecution flipped the design's implicit ordering; the storage steelman was taken at its strongest, not the weak FSM version).
- **Landscape stability: CHANGED** (the timing reorder restructures the recommendation).
- **Clean SURVIVE exists:** yes (the spine). **External-grounding:** the code (verified) — not quarantined.
- **Failure modes checked:** not Rubber-Stamping (a high-severity REFINE on timing, not all-pass); not Nitpicking (RU-plural defused not killed; P12 deferred not killed; severity-weighted); not Wrong-Dimensions (timing-fitness added as the load-bearing axis); not Self-Reference.
- **Output: PROCEED** — the design survives intact as a blueprint; its single most important correction is *when* to build it (gate to the invited pilot), not *how*.
