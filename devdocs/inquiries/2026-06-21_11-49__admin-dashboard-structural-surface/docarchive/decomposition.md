# Decomposition — Admin Dashboard structural surface

## User Input

Consume sensemaking.md + surfacing.md. STRUCTURAL layer — decompose the conceptual structure of the stabilized surface model (the gate-capability), NOT the build. Candidate pieces P1–P7; surface the hidden coupling (P1 = spine; P4 = the _SIGN landmine + system-User↔solvency; action→role map = one-to-many); distinguish SETTLED structure vs OPEN policy-leaves; order foundational→derived. [Full guidance in the invocation.]

---

## 1. Coupling Map

**Elements:** the gate (`require_role` + `User.role` + action→role map) · the 6 built reads · the 3 unbuilt action 4-tuples (release / dispute / admission) · `ledger._SIGN` · the built money-positions/solvency reads (R1) · `audit.record` · the Page[T]/row shapes.

```
                     ┌──────────────────────────────────────────┐
                     │  P1  GATE-SEAM (the spine / hub)          │
                     │  User.role + require_role + action→role   │
                     └───┬───────┬───────┬───────┬───────┬───────┘
        (gate-swap)      │       │(gate) │(gate) │(gate) │(gate)
                         ▼       ▼       ▼       ▼       ▼
                ┌────────────┐ ┌─────┐ ┌───────────────┐ ┌──────────┐ ┌──────────┐
                │ P2 RE-HOME │ │ P3  │ │ P4 DISPUTE    │ │ P5 ADMIS-│ │ P6 AUDIT │
                │ built reads│ │ REL.│ │ (HIGH-COUPLE) │ │ SION     │ │ -FACE    │
                └─────┬──────┘ └──┬──┘ └───┬───────┬───┘ └────┬─────┘ └────┬─────┘
                      │           │        │       │          │            │(soft:
                      │           │ STRONG  │       │ STRONG    │            │ evidence)
                      │           ▼        ▼       ▼          ▼            ▼
                      │     built-verdict  ledger  R1 money-   task-     audit.record
                      │     /settlement    ._SIGN  positions   lifecycle  (existing)
                      │     (auto_release  (LAND-  /solvency   (launch/   stream
                      │      decides)      MINE)   (system-    clarifier
                      │                            User)       gate)
                      └────────────── P7 VIEW-ROW CONSISTENCY (cross-cutting over P2/P3/P4/P5 rows) ──────────────┘
```

**Coupling gradient read:**
- **P1 is the hub (strong, one-to-many).** Every other action/read piece attaches its role through P1's `require_role` + action→role map. Change the map → every gated site's required role changes. P1 has NO upstream dependency (it only needs `User.role` + the classification) → **foundational**.
- **P4 is the highest-coupling internal cluster AND couples outward.** Inside P4: `Dispute` + `DISPUTE_DEBIT/DISPUTE_CREDIT` + `Payment.dispute_id` + **`ledger._SIGN`** + the balanced-pair (DEBIT+CREDIT net-zero) are STRONGLY coupled — they must change together or conservation breaks. Outward: P4 ↔ **R1's money-positions/solvency** (the built reads) via two channels — (a) the `_SIGN` landmine (a new PaymentType silently mis-sums every balance/solvency read unless `_SIGN` is updated), (b) the **system-User** counterparty (a `system`-absorbed loss must debit a real account row for solvency to see it). This is the **headline coupling**: P4's schema-leg reaches into already-built read code.
- **P3 (release) moderately couples to the built verdict/settlement flow.** `Task.auto_release` decides whether the verdict auto-settles (built path) or holds for a separate release action → P3 touches `services.verdict`/`settlement`'s trigger, not the engine.
- **P5 (admission) moderately couples to the task lifecycle.** `Task.admin_state` (flagged/suspended) must be consulted by launch/jump/clarifier gates (does a flagged task still accept jumps?) → P5 touches the task-state guard, not a new engine.
- **P6 (audit-face) is weakly coupled** — a read-only projection over the existing `audit.record` stream; depends on P1 only for the admin gate. Soft coupling to P4 (disputes lean on the audit trail as evidence).
- **P7 (view-row consistency) is cross-cutting, not sequential** — a CONSISTENCY constraint over P2/P3/P4/P5's worklist rows (same Page[T] shape, same proof/ref conventions), applied across them, not a piece that runs before/after.

**Boundaries (cut at low coupling):** P1 | P2 | P3 | P4 | P5 | P6, with P7 as a cross-cutting constraint. The only place NOT to cut is INSIDE P4 (schema + `_SIGN` + balanced-pair + system-User stay one piece — cutting them apart is the landmine).

---

## 2. Question Tree (pieces as structural-design questions + verification criteria)

### P1 — GATE-SEAM (foundational): *How does a role attach to an action, once, for every caller?*
- [ ] `User.role` defined as a stored nullable enum (`admin|operator|moderator`; null = member).
- [ ] `require_role(user, action)` specified as a SERVICE-level function (raises 403), usable by non-route callers (sweep, bot, clarifier fan-out) — optionally wrapped as a route dependency.
- [ ] the **action→role map** enumerates every gated action with its required role (money→operator / work→moderator / platform→admin).
- [ ] the ≥3 duplicated flat `OPERATOR_USER_IDS` checks are identified as the swap-sites this replaces.
- [ ] verification: every existing operator-gated site can be expressed as `require_role(user, <action>)` with the action present in the map.

### P2 — BUILT-READ RE-HOMING: *How do the 6 shipped reads move from flat-gate to role-gate, and which are tiered?*
- [ ] each of the 6 `/admin` reads has a required role assigned (overview money/solvency = admin; users-activity = shared admin/operator/moderator; verdict + extraction worklists = moderator).
- [ ] the swap is `require_operator` → `require_role(READ_X)` — projection code unchanged (verified: no query rewrite, only the gate call changes).
- [ ] read-tiering shape decided: admin-only DATA (total money / system account / audit) on admin-gated routes; role-scoped worklists role-shaped on shared endpoints.
- [ ] (OPEN leaf) `/admin/overview` money-tiering exactness — does the operator see totals or only their queues?
- [ ] (OPEN leaf, inherited) extraction reads stay metadata-only (KYC PII-tier still open) — no proof-byte exposure.

### P3 — RELEASE 4-tuple: *What surface exposes the held-payment release authority?*
- [ ] schema-home: `Task.auto_release` (bool) — auto-settle on verdict vs hold.
- [ ] endpoint + action: an operator-gated release action; a `/admin/worklist/releases` view of held-but-unreleased tasks.
- [ ] view-row: `ReleaseQueueRow` (task/jump/amount/verified-at).
- [ ] role-gate: operator (money).
- [ ] verification: the verdict trigger consults `auto_release` (verified against `services.verdict`/`settlement` — engine unchanged, only the trigger branches).

### P4 — DISPUTE 4-tuple (HIGHEST RISK): *What surface exposes dispute resolution WITHOUT breaking conservation?*
- [ ] schema-home: `Dispute` entity (lifecycle: open → resolved; loss-bearer ∈ {system,jumper,launcher} × beneficiary ∈ {jumper,launcher}).
- [ ] money: `DISPUTE_DEBIT` + `DISPUTE_CREDIT` PaymentType **+ `ledger._SIGN` updated in the SAME change** (the landmine) + the pair is balanced (net-zero) + `Payment.dispute_id`.
- [ ] system-User: a reserved account row exists so a `system`-absorbed loss debits a real account (so R1 solvency sees it).
- [ ] endpoint + action: an operator-gated resolve action; a `/admin/worklist/disputes` view.
- [ ] view-row: `DisputeQueueRow`.
- [ ] role-gate: operator (money).
- [ ] verification (CRITICAL): after a dispute resolves, every built balance/solvency read still sums correctly (the `_SIGN` entries make DEBIT/CREDIT net-zero; conservation holds) — re-run the R1 double-entry identity test with a dispute present.

### P5 — MODERATOR-ADMISSION 4-tuple: *Where does the moderator's flag/approve-task authority live?*
- [ ] schema-home: a DISTINCT admin-owned field — lean `Task.admin_state` enum (`active|flagged|suspended`) (+ optional `flagged_reason`); NOT the launcher's `accept_jumpers_manually`/`launcher_review`.
- [ ] (OPEN leaf) column vs a `TaskFlag` table (graduation if flag-history/multi-flag needed).
- [ ] endpoint + action: moderator-gated flag/approve actions; a `/admin/worklist/flagged` view.
- [ ] view-row: a flagged-task row.
- [ ] role-gate: moderator (work).
- [ ] verification: the launch/jump/clarifier guards consult `admin_state` (a flagged/suspended task blocks the right transitions) without colliding with the launcher's own controls.

### P6 — AUDIT-FACE seam: *Does the existing audit stream get a read-face now?*
- [ ] `GET /admin/audit` read over the existing `audit.record` stream (admin-tier).
- [ ] (OPEN leaf) now-minimal vs forward-full (immutable export / per-operator scoping).
- [ ] verification: no new write path; a pure read over existing rows; gated admin.

### P7 — VIEW-ROW CONSISTENCY (cross-cutting): *Are all worklist surfaces one shape?*
- [ ] all worklists return `Page[T]`; rows carry a consistent id/ref/timestamp convention; evidence refs (proof/recording) follow the built `VerdictQueueRow` pattern.
- [ ] verification: `ReleaseQueueRow`/`DisputeQueueRow`/flagged-row mirror the built `VerdictQueueRow`/`ExtractionQueueRow` conventions.

---

## 3. Interface Map

| Source → Target | What flows | Direction | Strength |
|---|---|---|---|
| P1 → P2 | the required role per read (action→role map) + `require_role` | one-way | strong (gate-swap) |
| P1 → P3/P4/P5 | the required role per action (operator/operator/moderator) | one-way | strong |
| P1 → P6 | admin role for the audit read | one-way | strong |
| P4 → `ledger._SIGN` | new sign entries for DISPUTE_DEBIT/CREDIT | one-way (P4 must write) | **STRONG (landmine)** |
| P4 → P2/R1 reads | the dispute pair must net-zero + debit the system-User so money-positions/solvency stay correct | one-way (P4 must not break R1) | **STRONG (correctness)** |
| P3 → built verdict/settlement | `auto_release` read by the verdict trigger | one-way | moderate |
| P5 → task lifecycle guards | `admin_state` read by launch/jump/clarifier | one-way | moderate |
| P4 → P6 | disputes consume the audit trail as evidence | one-way | soft (optional) |
| P7 ↔ P2/P3/P4/P5 | row-shape consistency constraint | cross-cutting | constraint (not data) |

**Assumptions-not-data check (hidden coupling):**
- P3/P4/P5 each ASSUME their action is already in P1's action→role map — if P1 ships without enumerating an action, that action's endpoint silently has no gate. (Mitigation: P1's map must be the single enumerated source; adding an action 4-tuple REQUIRES adding its map entry.)
- P4 ASSUMES the built reads derive balances from `_SIGN` (true — `ledger.balance` + `admin._money_positions` both use it). This is exactly why the landmine bites: the assumption is correct, so a missing `_SIGN` entry corrupts both silently.
- P2 ASSUMES re-homing is gate-only (no query change) — true ONLY if read-tiering is response-shaping, not a data-model change. (Hold: don't let read-tiering smuggle a schema change into P2.)

---

## 4. Dependency Order

```
FOUNDATION:  P1 (gate-seam)              ← everything attaches here; no upstream dep
                │
   ┌────────────┼───────────────┬──────────────┬───────────────┐
   ▼            ▼               ▼              ▼               ▼
P2 (re-home)  P3 (release)   P4 (dispute)   P5 (admission)   P6 (audit-face)
NOW-unblocked NOW-buildable  NOW-buildable  NOW-buildable    NOW-minimal/FWD
              (couples to    (HIGHEST RISK; (couples to
               verdict        couples to     task lifecycle)
               trigger)       _SIGN + R1)

CROSS-CUTTING: P7 (row consistency) — a constraint applied across P2/P3/P4/P5, not sequenced.

FORWARD seams (off the foundation, not now): per-task maker-checker enforcement (needs a "verified_by" stamp); read-tiering hardening; audit-face full; system-User-before-disputes (only if introduced early).
```

- **P1 strictly first** (foundational spine; P2–P6 all consume its map/gate).
- **P2 is the cheapest derived piece** (gate-swap, no schema) → the natural first build after P1.
- **P3/P4/P5 are parallel-capable** AFTER P1 (independent schema-homes), EXCEPT P4 must be sequenced WITH a `_SIGN`+R1-read re-verification (its outward coupling). P4 is the highest-risk → design its internal cluster as ONE atomic change.
- **P6 parallel** (depends on P1 only).
- **OPEN leaves** sit INSIDE their piece and gate nothing structural: façade-or-not (presentation over P2), admin_state column-vs-table (in P5), overview money-tiering (in P2), audit now-vs-forward (in P6), system-User timing (in P4), per-task maker-checker (FORWARD off P1), KYC PII-tier (in P2's extraction read).

---

## 5. Self-Evaluation

| Dimension | Check | Verdict |
|---|---|---|
| **Independence** | Each piece answerable without reading siblings, except via interfaces? | **PASS** — P2/P3/P5/P6 are independent given P1's map; P4 is independent EXCEPT its declared strong interface to `_SIGN`+R1 (captured, not hidden). |
| **Completeness** | Do pieces cover the whole surface model? | **PASS** — gate (P1) + read-face (P2 built + P3/P4/P5/P6 new) + actions (in P3/P4/P5) + consistency (P7) cover SV6's three parts + the NOW/FORWARD split. |
| **Reassembly** | Pieces + interfaces = the gate-capability surface? | **PASS** — P1 attaches roles; P2 re-homes built reads; P3/P4/P5 add the 4-tuples through the gate; P6 the audit seam; P7 keeps rows consistent → the Operator's Seat surface. |
| **Tractability** | Each piece a single focused pass? | **PASS** with one flag — P4 is the heaviest (schema+`_SIGN`+pair+system-User+action+view); it's atomic-by-necessity (the landmine forbids splitting it), so it's a LARGER single pass, not a sub-decomposition. |
| **Interface clarity** | All cross-piece flows explicit, no hidden deps? | **PASS** — the assumptions-not-data check surfaced the 3 hidden assumptions (map-enumeration, `_SIGN`-reliance, re-home-is-gate-only) and pinned them. |
| **Balance** | Complexity roughly proportional? | **FLAG** — P4 (dispute) is ~40% of the surface's risk/complexity; P1 ~25%; P2/P3/P5/P6/P7 share the rest. Imbalance is INHERENT (the dispute money-mutation is the genuinely hard part), not a decomposition error — flagged so the critique/build budget P4 accordingly. |
| **Confidence** | Top-down + bottom-up agree on boundaries? | **PASS** — atoms (User.role, the map, each schema field, `_SIGN`, each view-row) group into the same P1–P7 clusters top-down and bottom-up; the only "don't cut" (inside P4) is explicit. |

**Determination-mechanism check:** the load-bearing runtime determination is "what role does this action require?" — P1's action→role map IS the determination-mechanism piece (not presupposed). PASS.

**Headline for downstream (innovation/critique):** P1 is the spine (build first, everything attaches); **P4 is the landmine** (the dispute pair must update `ledger._SIGN` and net-zero and debit the system-User, or it silently breaks the already-built R1 solvency/balance reads — the single highest-risk coupling in the surface). The settled structure is the gate-capability + the 4-tuple shape; the 7 policy-leaves sit inside their pieces and gate nothing structural.
