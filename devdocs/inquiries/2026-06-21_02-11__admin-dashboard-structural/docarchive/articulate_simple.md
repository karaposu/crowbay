# Articulate-Simple — Admin Dashboard (structural layer)

## User Input

```text
Open the STRUCTURAL-layer inquiry (what the seat exposes)
grain: project-space · kind: teleological · engagement-type: INVESTIGATE-FRONTIER · Priority: MED · Confidence: MED
Movement: the next sequential layer per _branch.md's Layer Commitment plan — the dashboard's schema/views/endpoints/the seat's surface.
WHY: the meaning is now fixed (a stable referent exists); the Layer Commitment explicitly sequenced Meaning → Structural → Process. The NOW/FORWARD split + the 4 authorities + the 2-3 faces are the structural inputs.
Guidance (compact): carry the NOW/FORWARD split in — design the NOW surface; leave seams (not builds) for the FORWARD graduations (audit-face, maker-checker).
do this
```

---

## Itemize

- **count:** 1
- **items:** `[I1: "Design the structural surface of the Crowdjump admin dashboard (the Operator's Seat) — what it exposes (schema / views / endpoints), the NOW surface designed, the FORWARD graduations left as seams."]`

**Keep-together rationale.** "Schema / views / endpoints" are three *facets of one exposed surface*, not three separate work items; the task names them as a single thing ("what the seat exposes"). The authorities (verify / release / reverse / extract) each need structural support, but again as facets of the one surface. Asymmetric-failure bias → keep-together. (A schema-vs-endpoints-vs-views split was considered and is preserved downstream as an output-grain ambiguity, not forced into separate items.)

---

## Item I1 — the structural surface of the admin dashboard

### MQ1 — verdict-axis: *what is the user asking for?*

**identified-ambiguities-list:**
- `define-the-endpoint-surface` — the API the dashboard exposes/calls (the action + read endpoints).
- `define-the-schema-deltas` — the NEW entities/columns the authorities need (release-config, a Dispute entity, a real system-account, a reversal/transfer ledger event).
- `define-the-view-projections` — the read shapes (overview / users / worklists — several already built NOW).
- `define-the-FORWARD-seams` — where the audit-face and maker-checker plug in later (placeholders, not builds).
- `the-grain` — a complete buildable structural spec, vs the structural MAP/inventory of what-exposes-what.

### MQ2 — context-need axis: *what context does the response need that isn't in the statement?*

**identified-ambiguities-list:**
- **verdict:** the relationship to what's ALREADY BUILT — the read-only NOW slice just shipped (`GET /admin/overview`, `/admin/users`, `/admin/worklist/verdicts`, `/admin/worklist/extractions`) + the existing operator endpoints (the proof verdict `rule_jump`, the POINTS faucet, the verification verify/reject) + the ledger/Payment types + the settlement engine. The structural surface EXTENDS these, not greenfield.
- **verdict:** the now-RESOLVED decisions as structural inputs — **G1** (release is *configurable*: auto-pay on verdict OR a separate release press), **G2** (disputes = an *operator-directed transfer*: pick loss-bearer ∈ {system, jumper, launcher} × beneficiary ∈ {jumper, launcher}), **G3** (G2's "system eats the loss" FORCES a real system/platform account).
- **kinds:** the structural artifact types (endpoint contracts / pydantic schemas / SQLAlchemy models+columns / migrations) and the entity vocabulary (existing User/Task/Jump/Payment/Settlement + NEW Dispute / system-account / release-config / reversal-or-transfer payment-type).
- **stance:** a NOW-build-spec vs a structural MAP (design doc).
- **stance:** how-literal — concrete schema + routes, vs the organized inventory of what-exposes-what.

### MQ3 — intent-axis (WHAT): *what is the user trying to accomplish?*

**identified-ambiguities-list:**
- `produce-a-buildable-structural-spec` — concrete endpoints + schema deltas, ready to implement next.
- `produce-a-structural-MAP` — the organized inventory of what the seat exposes (a design doc, not yet code).
- `identify-the-schema-gaps` — surface the NEW backend structure the resolved authorities force (release-config / Dispute / system-account / reversal-or-transfer type) as the structural core.
- `define-the-API-contract` — the endpoint request/response shapes the dashboard frontend will call.

### MQ4 — boundary-axis: *what is the user explicitly excluding?*

**identified-ambiguities-list (exclusions):**
- `EXCLUDED: BUILDING the FORWARD graduations` — the audit-face + maker-checker are **seams only, not builds** (explicit in the guidance).
- `EXCLUDED: the PROCESS layer` — operator step-by-step workflows + build order (the NEXT sequential inquiry per the Layer Commitment plan).
- `EXCLUDED: re-opening the MEANING layer` — the essence (Operator's Seat) is fixed; don't re-litigate it.
- `POSSIBLY-EXCLUDED: the frontend UI rendering` — structural = the backend surface/API/schema *contract*, not the rendered screens; "views" is ambiguous (API view-projections vs UI views) — lean to the API/schema reading.

### MQA — meta-question alignment

**reconcile.** MQ1's `define-the-endpoint-surface / schema-deltas / views` overlaps MQ3's `buildable-spec / map / schema-gaps / API-contract` on a single joint axis:

> **Joint axis — STRUCTURAL-OUTPUT-GRAIN: a concrete BUILDABLE SPEC (ready-to-implement endpoints + schema deltas) vs a structural MAP (the organized inventory of what-exposes-what).**

Both MQs press whether the deliverable is implementation-ready or design-level. Folded: the surface has the same *content* either way (the views + actions + schema-deltas + seams); the open question is the *grain* at which it's expressed.

### Deconstruct

**tuple = (deliverable, kinds, bounds):**
- **deliverable:** a structural design — the admin dashboard's exposed surface: endpoints + schemas + the schema-deltas the authorities need + the FORWARD seams.
- **kinds:** structural artifacts — endpoint contracts, pydantic/SQLAlchemy shapes, an entity/column inventory, migration sketches.
- **bounds:** STRUCTURAL layer only; EXTENDS the built read-only slice; NOW surface designed, FORWARD as seams; excludes the process layer, the FORWARD builds, and meaning re-litigation.

**late-split check:** one cohesive structural-surface design; the facets (read views / action endpoints / schema deltas / seams) are parts of the one surface. No late-split. (Moderate friction: schema-vs-endpoints was the plausible split, preserved as the MQA output-grain axis.)

### MultiDepth

**literal-statement (non-contaminating):**
> Open the structural-layer inquiry — what the Operator's Seat exposes: the dashboard's schema, views, endpoints, the seat's surface. The meaning is fixed; the Layer Commitment sequenced Meaning → Structural → Process. The NOW/FORWARD split + the 4 authorities + the 2-3 faces are the structural inputs. Carry the NOW/FORWARD split in — design the NOW surface; leave seams (not builds) for the FORWARD graduations (audit-face, maker-checker). Do this.

**purpose-motivation-ambiguities (WHY-axis):**
- `implementation-enablement` — turn the fixed meaning into a concrete buildable surface the dashboard (frontend + backend) can implement.
- `schema-gap-discovery` — surface the NEW backend structure the authorities need (release-config / Dispute / system-account / reversal-or-transfer) BEFORE building, so it doesn't surprise.
- `right-sizing` — design NOW, seam FORWARD; don't over-build the future (the cost-control motive in the guidance).
- `process-layer-enablement` — give the next inquiry (process: operator workflows + build order) a stable surface to sequence over.

### Considered Articulations (Rephrase)

1. **Buildable structural spec** — the concrete endpoint contracts + pydantic/SQLAlchemy schema deltas the NOW surface needs: extend the built read-only slice with the action surface (release per G1, dispute-transfer per G2, the system-account per G3), with audit-face + maker-checker as named seams.
2. **Structural map / inventory** — an organized design doc cataloguing everything the seat exposes (read views built + to-extend; action endpoints verdict/extract built + release/dispute to-add; entities existing + new), without committing to implementation-ready detail.
3. **Schema-gaps-first** — center on the NEW backend entities/columns the resolved authorities force (release-config G1; Dispute + operator-directed-transfer/reversal event G2; real system/platform account G3), with the endpoint/view surface derived from them.
4. **API-contract-first** — define the endpoint request/response shapes the dashboard frontend calls for the full NOW surface (the 4 read endpoints + the new release + dispute-resolution actions), treating schema/DB as derived from the contract.
5. **NOW build-spec + FORWARD seam-map** — the concrete NOW surface (endpoints + schema) ready to implement, PLUS an explicit list of the FORWARD seams (where audit-face + maker-checker plug in later) — the right-sized union honoring "design NOW, seam FORWARD."

---

## Self-Assessment

**LAYER 1 self-check (single LIGHT pass):**
- Mode 1 (premature split): not fired (count = 1).
- Mode 2 (late multi-item): not fired — the facets are one exposed surface; user names it singular ("what the seat exposes"). Moderate friction (schema-vs-endpoints-vs-views was the plausible split; preserved as the MQA output-grain axis).
- Mode 3 (MQ extension): not fired (four axes).
- Mode 4 (missing field): not fired.
- Mode 5 (MQ2 verdict/kinds/stance): not fired (all three present).
- Mode 6: not fired.
- Mode 7 (2-shape violation): not fired (all identified-ambiguities-lists; no commitments).
- Mode 8 (ambiguity-nature conflation): not fired (MQ3 = WHAT output-shapes; MultiDepth = WHY motivations; clean).
- Mode 9 (drift): not fired (variants stay structural; exclude FORWARD-builds / process / meaning).

**Zero fires; low-to-moderate friction** (the one judgment call was keep-together vs the schema/endpoints/views split, resolved to keep-together with the split preserved as the MQA output-grain axis).

**Verdict: HIGH-PROCEED**
