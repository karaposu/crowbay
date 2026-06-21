# Branch: Admin Dashboard (structural layer)

## Source Input

```text
Open the STRUCTURAL-layer inquiry (what the seat exposes)
grain: project-space · kind: teleological · engagement-type: INVESTIGATE-FRONTIER · Priority: MED · Confidence: MED
Movement: the next sequential layer per _branch.md's Layer Commitment plan — the dashboard's schema/views/endpoints/the seat's surface.
WHY: the meaning is now fixed (a stable referent exists); the Layer Commitment explicitly sequenced Meaning → Structural → Process. The NOW/FORWARD split + the 4 authorities + the 2-3 faces are the structural inputs.
Guidance (compact): carry the NOW/FORWARD split in — design the NOW surface; leave seams (not builds) for the FORWARD graduations (audit-face, maker-checker).
do this
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-21_02-11__admin-dashboard-structural/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** `I1` (the structural surface of the admin dashboard)
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Literal statement (I1):** Open the structural-layer inquiry — what the Operator's Seat exposes: the dashboard's schema, views, endpoints, the seat's surface. The meaning is fixed (the Operator's Seat model); the Layer Commitment sequenced Meaning → Structural → Process. The NOW/FORWARD split + the 4 authorities (verify / release / reverse / extract) + the 2-3 faces (Worklist / State-of-the-World / [forward] audit) are the structural inputs. Carry the NOW/FORWARD split in — design the NOW surface; leave seams (not builds) for the FORWARD graduations (audit-face, maker-checker).

**What KIND of ask this carries (MQ1, preserved as ambiguities):**
- `define-the-endpoint-surface` — the API the dashboard exposes/calls.
- `define-the-schema-deltas` — the new entities/columns the authorities need (release-config, Dispute, system-account, reversal/transfer ledger event).
- `define-the-view-projections` — the read shapes (overview / users / worklists — several already built).
- `define-the-FORWARD-seams` — where audit-face + maker-checker plug in later (placeholders, not builds).
- `the-grain` — a complete buildable spec vs the structural map/inventory.

**What action-endpoint is sought (MQ3, WHAT-axis, preserved as ambiguities):**
- `produce-a-buildable-structural-spec` (ready-to-implement endpoints + schema) ·
- `produce-a-structural-MAP` (organized design-doc inventory) ·
- `identify-the-schema-gaps` (the new backend structure the authorities force) ·
- `define-the-API-contract` (the endpoint shapes the frontend calls).

**MQA joint axis (load-bearing):** **STRUCTURAL-OUTPUT-GRAIN** — a concrete BUILDABLE SPEC vs a structural MAP. The surface content is the same either way (views + actions + schema-deltas + seams); the open question is the grain at which it's expressed.

## Goal

**Deliverable shape (Deconstruct):** a structural design — the admin dashboard's exposed surface: endpoints + schemas + the schema-deltas the authorities need + the FORWARD seams. Kinds: endpoint contracts · pydantic/SQLAlchemy shapes · an entity/column inventory · migration sketches. **Bounds: STRUCTURAL layer only**, EXTENDING the built read-only slice; NOW surface designed, FORWARD as seams.

**Motivations a good answer might serve (MultiDepth WHY-axis, preserved as ambiguities):**
- `implementation-enablement` — turn the fixed meaning into a concrete buildable surface.
- `schema-gap-discovery` — surface the new backend structure the authorities need before building.
- `right-sizing` — design NOW, seam FORWARD; don't over-build the future.
- `process-layer-enablement` — give the next inquiry (process: workflows + build order) a stable surface to sequence over.

**Context the answer needs (MQ2, preserved as ambiguities):**
- **verdict:** the ALREADY-BUILT read-only NOW slice (`GET /admin/overview`, `/admin/users`, `/admin/worklist/verdicts`, `/admin/worklist/extractions`) + existing operator endpoints (`rule_jump` verdict, faucet, verification verify/reject) + the ledger/Payment types + the settlement engine. The surface EXTENDS these.
- **verdict:** the now-RESOLVED decisions as structural inputs — **G1** (release configurable: auto-pay vs separate press), **G2** (disputes = operator-directed transfer: loss-bearer ∈ {system, jumper, launcher} × beneficiary ∈ {jumper, launcher}), **G3** (G2 forces a real system/platform account).
- **kinds:** structural artifact types (endpoints / pydantic / SQLAlchemy+columns / migrations) + the entity vocabulary (existing + new Dispute / system-account / release-config / reversal-or-transfer type).
- **stance:** NOW-build-spec vs structural map; how-literal (concrete schema+routes vs the inventory).

**Negative spec — what would explicitly FAIL the ask (MQ4 exclusions):**
- **Building** the FORWARD graduations (audit-face, maker-checker) — seams only.
- The **PROCESS layer** (operator workflows + build order) — the next inquiry.
- **Re-opening the MEANING layer** (the essence is fixed).
- Possibly the **frontend UI rendering** — structural = the backend surface/API/schema contract, not the rendered screens (lean to the API/schema reading; "views" is ambiguous).

## Considered Articulations

**Item I1 — the structural surface of the admin dashboard:**
1. **Buildable structural spec** — concrete endpoint contracts + pydantic/SQLAlchemy schema deltas for the NOW surface: extend the built read-only slice with the action surface (release per G1, dispute-transfer per G2, system-account per G3), audit-face + maker-checker as named seams.
2. **Structural map / inventory** — an organized design doc cataloguing everything the seat exposes (views built + to-extend; actions verdict/extract built + release/dispute to-add; entities existing + new), without implementation-ready detail.
3. **Schema-gaps-first** — center on the new backend entities/columns the resolved authorities force (release-config; Dispute + operator-directed-transfer/reversal event; real system account), with the surface derived from them.
4. **API-contract-first** — the endpoint request/response shapes the frontend calls for the full NOW surface (4 read endpoints + new release + dispute-resolution actions), schema/DB derived from the contract.
5. **NOW build-spec + FORWARD seam-map** — the concrete NOW surface (endpoints + schema) ready to implement, PLUS an explicit list of the FORWARD seams (audit-face, maker-checker plug-in points) — the right-sized union of "design NOW, seam FORWARD."

## Scope Check

**Question covers goal.** The Question (what the seat exposes, across endpoints/schema/views/seams) maps onto the Goal's deliverable (a structural surface design) within the bounds (structural layer; extend the built slice; NOW designed, FORWARD seamed). The MQ4 exclusions (FORWARD builds / process layer / meaning re-litigation / UI rendering) are honored.

**Specific-vs-pattern check:** the inputs name SPECIFIC resolved decisions (G1/G2/G3) and SPECIFIC built endpoints. The ask is the **broader pattern** — the *whole* exposed surface of the seat — using those specifics as the fixed structural inputs the design must accommodate, not as the only things to design. Default applied: address the whole surface (the read slice + the action surface + the schema deltas + the seams), with G1/G2/G3 and the built slice as the fixed anchors.

## Layer Commitment

**Trigger present** — the ask targets the dashboard artifact's structural spec ("what the seat exposes — schema/views/endpoints"), and the route metadata explicitly names the layer.

**Primary layer — STRUCTURAL.** What the dashboard's surface LOOKS LIKE: the endpoints it exposes, the pydantic/SQLAlchemy schemas, the entity/column deltas the authorities need, the migration shape, and the FORWARD seams. The disciplines adjudicate the artifact shape — sections/organization/schema — not the essence (done) or the operator's step-by-step procedure (next).

**Other layers — explicitly OUT of scope for this run:**
- **Meaning** — the Operator's Seat essence + the 4 open decisions. Out: concluded in `devdocs/inquiries/2026-06-20_23-09__admin-dashboard-meaning/finding.md` (and G1/G2/G3 since resolved); this run consumes it as the fixed referent.
- **Process** — the operator's workflows + the build order/sequence. Out: explicitly the NEXT sequential inquiry (Meaning → Structural → **Process**).

**Sequential plan:** Meaning (done) → **Structural** (this run — what the surface IS) → Process (next — the workflows + build order over that surface). This run fixes the surface so the process layer has a stable thing to sequence.
