# Decomposition — dashboard pre-build decisions

## User Input

Consume sensemaking.md + surfacing.md. STRUCTURAL layer — decompose the stabilized readiness MODEL (SV6: the typed P0-P4, lens-filtered prioritization of the 17 pre-build items) into build-sequence PIECES. Candidate pieces PC1-PC6; surface the hidden coupling (the build-stack spine; PC3-scope GATES PC2-correctness-relevance; PC4 couples to the un-built MIGRATE; PC6 cross-cutting; recording-seek = the unavoidable P1). Distinguish SETTLED vs OPEN flags; order by the PRE-BUILD SEQUENCE. [Full guidance in the invocation.]

---

## 1. Coupling Map

**Elements:** the rating model (typed × lens) · CORS · the build-stack · recording-seek · the action contracts · the v1 cut-decisions (Tasks/user-detail/dispute/forward-caps/multi-coin//me-role) · the first-hire cluster (invite/per-read-gating/per-action-gating) · the security-forward set (2FA/open-register/notifications/empty-states) · (external) the un-built role-authority MIGRATE + the existing `/admin` reads/actions.

```
            ┌──────────────────────────────────────────────────────────────┐
            │  PC6  ESSENTIALITY MODEL (typed × lens, 5 tiers) — CROSS-CUTTING│
            │  rates every item below; the frame, not a sequential step      │
            └───────────────────────────┬───────────────────────────────────┘
                                        │ (applied across)
   ┌───────────────────┬────────────────┼─────────────────┬──────────────────┐
   ▼                   ▼                                   ▼                  ▼
┌─────────────┐  ┌──────────────────┐              ┌──────────────┐  ┌──────────────┐
│ PC1 BUILD-  │  │ PC3 V1-SCOPE CUT │── gates ────▶│ PC2 CORE-LOOP│  │ PC4 FIRST-   │
│ GATE (P0)   │  │ (P2 decisions)   │  relevance   │ CORRECTNESS  │  │ HIRE BOLT-ON │
│ ②build-stack│  │ ⑤Tasks ⑥u-detail│  of ──────▶  │ (P1)         │  │ (P3, defer)  │
│  = SPINE    │  │ ⑦dispute ⑧fwd-cap│              │ ③recording-  │  │ ⑪invite      │
│ ①CORS (∥)   │  │ ⑨multi-coin ⑩/me │              │   seek (★)   │  │ ⑫per-read    │
└──────┬──────┘  │  -role           │              │ ④action-     │  │ ⑬per-action  │
       │ renders └──────────────────┘              │   contracts  │  │  (MIGRATE)   │
       │ everything                                └──────┬───────┘  └──────┬───────┘
       ▼ in the stack                                     │ bind to         │ couples to
   (the v1 frontend)                                      ▼                 ▼
                                                  (existing /admin    (un-built role-
                                                   reads + actions)    authority MIGRATE
                                                                       + invite endpoint)
   ┌──────────────────────────────────────────────────────────────┐
   │ PC5 SECURITY-FORWARD (P4, defer): ⑭2FA ⑮open-register ⑯notif ⑰empty-states │
   └──────────────────────────────────────────────────────────────┘
   ★ recording-seek = the ONE P1 the solo-founder lens does NOT excuse (core loop)
```

**Coupling gradient read:**
- **PC1's BUILD-STACK is the SPINE (load-bearing).** Every frontend piece renders in the chosen stack (`fe-admin/` reusing `fe/`'s `api()`). No upstream dependency → foundational. CORS is a *parallel independent* P0 prerequisite (a one-line backend allow-list edit; not coupled to the stack).
- **PC3 (the v1-scope cut) GATES PC2's relevance.** Which panes v1 includes determines which P1 correctness items actually bite: if the extraction pane is IN, ④'s verify-contract is a real blocker; if cut, it isn't. The verdict pane is the always-in center, so ③ recording-seek is unavoidable. **Decide PC3 (scope) before finalizing PC2.** Strong scope→correctness gating.
- **recording-seek (★, in PC2) is special:** unlike the P3/P4 deferrals, the solo-founder lens does NOT excuse it (it degrades the core watch→rule loop) → a real pre-build call even at solo scale.
- **PC4 (first-hire bolt-on) couples OUT to a DEFERRED backend** — the role-authority MIGRATE (cut `OPERATOR_USER_IDS` gates → `require_capability`) + the un-built invite endpoint. Deferred-with-a-named-dependency; activates at the first hire.
- **PC6 (the essentiality model) is CROSS-CUTTING** — it's the typed-×-lens frame the whole list is expressed in, applied to every item; not a sequential step.
- **PC5 (security-forward)** is a loosely-coupled deferred set (each item independent; all P4).

**Boundaries (cut at low coupling):** PC1 | PC3 | PC2 | PC4 | PC5 are clean cuts; PC6 is cross-cutting (the rating over all). The one "don't cut" is PC3↔PC2's scope→correctness gate (decide scope before correctness). PC1-stack vs PC1-CORS are independent within PC1 (could split, but both P0 "can't-start" → kept together as the build-gate).

---

## 2. Question Tree (pieces as decision/work questions + verification criteria)

### PC6 — ESSENTIALITY MODEL (cross-cutting; frame first): *How is "how essential" expressed?*
- [ ] the rating = **TYPE × LENS**, a 5-tier scale: P0 blocker-build · P1 blocker-correctness-v1 · P2 v1-scope-cut-decision · P3 first-hire-deferred · P4 security-deferrable.
- [ ] the lens = founder-only-v1 (now) vs first-hire; each item carries it.
- [ ] verification: every one of the 17 items has a (type, tier, lens); no item is rated on a bare scalar; a "high-security-but-no-referent-now" item (per-read gating) lands P3, not P0.

### PC1 — BUILD-GATE (P0, foundational): *What must be settled before ANY build?*
- [ ] **②build-stack** (the spine): `fe-admin/` (sibling) reusing `fe/`'s `api()`/refresh/token; no framework. *(flag: `fe-admin/` vs `fe/admin/`; share vs copy `api()`)*
- [ ] **①CORS**: add the dashboard dev origin to `settings.CORS_ORIGINS` (or serve on `:8080`).
- [ ] verification: a static page served at the chosen origin can call `/auth/login` + `/admin/overview` without a CORS error, in the chosen stack.

### PC3 — V1-SCOPE CUT (P2; decide BEFORE PC2): *What does v1 contain?*
- [ ] **⑤Tasks page** → CUT (no `/admin/tasks` backend). **⑥user-detail** → CUT (Users LIST only; no `/admin/users/{id}`). **⑦dispute lane** → CUT (un-built). **⑧forward caps** → DROP from the v1 gating table. **⑨multi-coin** → POINTS-ONLY display.
- [ ] **⑩/me-role** (border P2/P3): add `role` to `/auth/me` now, **or** derive the founder's sidebar grouping from capabilities. *(flag)*
- [ ] verification: the v1 surface = Board + Inbox (verdict/extraction/release) + Users LIST + Money/faucet; every cut item is absent from v1; the cut set has no backend dependency left dangling.

### PC2 — CORE-LOOP CORRECTNESS (P1; for the in-scope panes): *What correctness gaps bite v1?*
- [ ] **③recording-seek** (★, unavoidable — the verdict pane is always in): decide **add HTTP range** (StreamingResponse + Range) **vs accept no-seek for v1**. *(flag)*
- [ ] **④action contracts**: confirm the verdict `{outcome}` enum + the held-vs-released (`auto_release`) branch; the extraction `verify`/attributes schema — for each pane v1 includes.
- [ ] verification: the verdict pane can play (+ seek, or knowingly not) and POST a correct verdict; the extraction pane's form matches the real verify schema; each in-scope action POST has a confirmed body.

### PC4 — FIRST-HIRE BOLT-ON (P3, deferred; named): *What's needed before a SECOND staffer?*
- [ ] **⑪invite/accept-invite** endpoint (no second staffer without it); **⑫per-read capability gating** (so a moderator doesn't see the money overview); **⑬per-action gating** (the MIGRATE — cut `OPERATOR_USER_IDS` action-gates → `require_capability`) + role-on-`/me`-for-others.
- [ ] verification: listed as P3 with the lens "first hire" + the named backend dependency (the role-authority MIGRATE + invite endpoint); NOT built for v1.

### PC5 — SECURITY-FORWARD (P4, deferred): *What security/polish is deferred?*
- [ ] **⑭2FA** (real-money trigger); **⑮open-register hygiene** (dashboard shows no register UI now; close the endpoint later); **⑯notifications/polling** (manual refresh for v1) *(flag: poll vs manual)*; **⑰empty/inbox-zero states** (design the empty state; small).
- [ ] verification: listed as P4-deferred with triggers; none block v1; the dashboard surfaces no register button.

---

## 3. Interface Map

| Source → Target | What flows | Direction | Strength |
|---|---|---|---|
| PC6 → all (PC1-PC5) | the typed × lens rating applied to each item | cross-cutting | constraint |
| PC1-stack → the v1 frontend | the stack everything renders in | one-way | strong (spine) |
| PC1-CORS → every API call | the allowed origin (parallel prereq) | one-way | strong (independent) |
| **PC3 → PC2** | **which panes are in v1 → which correctness items bite** | one-way | **strong (decide scope first)** |
| PC2 → existing `/admin` reads/actions | binds the in-scope panes to the built endpoints + the recording stream | one-way (to built) | moderate |
| PC4 → role-authority MIGRATE + invite endpoint | the un-built backend the bolt-on needs | one-way (to deferred backend) | strong (deferred) |
| PC5 → real-money / first-hire triggers | the deferral conditions | one-way | soft |

**Assumptions-not-data check (hidden coupling):**
- PC2 ASSUMES PC3's scope is decided — finalizing "which correctness items are blockers" before deciding which panes exist would over- or under-scope the P1 gate (e.g. fretting the verify-contract for an extraction pane that's been cut). Decide PC3 first.
- PC4 ASSUMES the role-authority MIGRATE + an invite endpoint — both un-built. So PC4 is purely "named-deferred"; it cannot be "done" pre-v1 without building deferred backend (which the model says NOT to).
- PC1-stack ASSUMES `fe/`'s `api()` is reusable — TRUE (it's audience-neutral); but the share-vs-copy decision (flag) affects whether a change to `fe/app.js` ripples.

---

## 4. Dependency Order (the PRE-BUILD SEQUENCE)

```
FRAME:     PC6 (the essentiality model)            ← express the rating first; the frame for all
              │ (applied across)
PRE-BUILD GATE:
  ① PC1 (build-gate: build-stack SPINE + CORS)     ← before ANY build
              │
  ② PC3 (v1-scope cut — what v1 contains)          ← decide scope; GATES PC2
              │ (scope → which correctness items bite)
  ③ PC2 (core-loop correctness for in-scope panes) ← recording-seek (★ unavoidable) + the contracts

DEFERRED (named, NOT in the pre-build sequence):
     PC4 (first-hire bolt-on) → needs the role-authority MIGRATE + invite endpoint
     PC5 (security-forward)   → 2FA/open-register/notifications/empty-states; triggers named

OPEN flags sit INSIDE their piece, gate nothing structural:
  build-stack location + share-vs-copy api() (PC1) · the exact v1 cut Tasks/user-detail (PC3) ·
  /me-role add-vs-derive (PC3) · recording-seek range-vs-no-seek (PC2) · notifications poll-vs-manual (PC5).
```

- **PC6 frames first** (the rating model the list is expressed in).
- **PC1 strictly precedes any build** (the stack + CORS).
- **PC3 before PC2** (the one "don't cut" — scope decides which correctness items matter).
- **PC4/PC5 are deferred** (named with triggers/dependencies; not pre-build work).
- **The heaviest *decision-density* is PC3** (six cut/keep calls) but each is a quick decision; the heaviest *judgement* is PC2's recording-seek (the one real technical call). Balanced: the pre-build path is light (a stack decision + CORS + six scope-cuts + one technical call + a couple of contract confirms).

---

## 5. Self-Evaluation

| Dimension | Check | Verdict |
|---|---|---|
| **Independence** | Each piece answerable without reading siblings, except via interfaces? | **PASS** — PC1/PC3/PC4/PC5 independent; PC2 deliberately depends on PC3's scope (captured); PC6 cross-cuts (captured). |
| **Completeness** | Do the pieces cover the whole model? | **PASS** — the 5 tiers' 17 items all land in PC1-PC5; PC6 is the rating over them. No item orphaned. |
| **Reassembly** | Pieces + interfaces = the readiness list? | **PASS** — frame the rating (PC6) → the P0 gate (PC1) → the v1 scope (PC3) → the in-scope correctness (PC2) → the deferred clusters (PC4/PC5) = the prioritized pre-build list. |
| **Tractability** | Each piece a single focused pass? | **PASS** — each piece is a small decision/work set; the readiness list is itself the output. |
| **Interface clarity** | All cross-piece flows explicit, no hidden deps? | **PASS** — the assumptions-not-data check pinned PC3→PC2 (scope-first) + PC4→deferred-backend + PC1-stack-reuse. |
| **Balance** | Complexity roughly proportional? | **FLAG (intended)** — PC3 holds the most *decisions* (6 cut/keep) and PC2 holds the one real *technical judgement* (recording-seek); PC4/PC5 are large in *item count* but all deferred (zero pre-build work). The imbalance is correct — the pre-build effort concentrates in PC1-PC3, exactly where the model says. |
| **Confidence** | Top-down + bottom-up agree on boundaries? | **PASS** — the atoms (CORS, a stack choice, a range decision, a cut-list, an invite endpoint, a 2FA flag) group into PC1-PC6 the same both directions; the one "don't cut" (PC3→PC2) is explicit. |

**Determination-mechanism check:** the load-bearing determination is "is this item a v1 blocker or deferred?" — PC6's typed × lens rating IS that mechanism (it classifies each item by type + lens), and PC3 (scope) feeds it (a cut item can't be a v1 blocker). Not presupposed; addressed. PASS.

**Headline for downstream (innovation/critique):** PC6 (the typed × lens rating) is the frame; **PC1's build-stack is the spine + CORS the parallel prereq**; the key sequencing coupling is **PC3 (decide v1 scope) BEFORE PC2 (the correctness items that then bite)**; **recording-seek is the one P1 the solo-founder lens doesn't excuse**; PC4/PC5 are named-deferred (PC4 coupled to the un-built role-authority MIGRATE + invite). The settled structure is the 5-tier model + the founder-only v1 scope + the small P0+P1 gate + cut-don't-build for the secondary pages; the 5 flags sit inside their pieces.
