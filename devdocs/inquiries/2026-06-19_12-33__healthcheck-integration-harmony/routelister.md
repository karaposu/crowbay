# Route-Map — Healthcheck Integration Harmony

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_12-33__healthcheck-integration-harmony/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs). goal: "the harmony verdict + the **safe apply sequence** — commit the heavily-uncommitted tree first (least-reversible risk), and STAGE the gate (checks + `depends_on: service_started` now → verify the backend gate with dummy creds → harden to `service_healthy` after the first validated `--build` boot confirms the gateway nc line [closes R4]) — with a forward-edit fallback (never `git checkout`) and the mandatory `--build` rebuild — serving deadlock-avoidance / reversibility / work-protection / launch-payoff." Save the route-map to `…/routelister.md`; the index lives at `…/_route.md` (fresh — created this run).

---

## Map Header

- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 8 · **High-priority:** 4 (R1, R2, R3, R4) · **Excluded:** 4
- **At-a-glance:** the onward field is the **staged safe-apply sequence**: **R1 commit-first** (the prerequisite) → **R2 curl+rebuild** + **R3 checks+`service_started`** (the safe compose change now) → **R4 verify the backend gate now** → **R5 first-boot confirm + harden to `service_healthy`** (creds-gated; closes R4-the-open) — with **R6 the forward-edit fallback** + **R7 the start_period hedge** alongside, and **R8 a CI smoke-test** deferred. The headline correction this inquiry made: the design is harmonious, but **apply it STAGED** (soft gates now, harden after a validated boot), not hard-gates-now. Critical path: **R1 → (R2 + R3) → R4 → R5**, with **R6 + R7 ∥**.

---

## Route Index

| # | Direction | grain | kind | engagement-type | Priority |
|---|---|---|---|---|---|
| R1 | commit the working tree (on a branch) — the fix-first prerequisite | project-space | teleological | DEVELOP | HIGH |
| R2 | add curl to the Dockerfile + the `--build` rebuild discipline | project-space | teleological | DEVELOP | HIGH |
| R3 | add the healthchecks + `depends_on: service_started` (stage-1 — safe) | project-space | teleological | DEVELOP | HIGH |
| R4 | verify the BACKEND gate now (dummy creds + the DB) | project-space | epistemic | TEST | HIGH |
| R5 | first-boot confirm the gateway → harden to `service_healthy` (stage-2) | project-space | epistemic | TEST | HIGH (creds-gated) |
| R6 | document the forward-edit fallback (never `git checkout`) | project-space | epistemic | CONSOLIDATE | MED-HIGH |
| R7 | tune `start_period` generous as the R4 hedge | project-space | epistemic | REFINE | MED |
| R8 | a CI compose-boot smoke-test (dummy creds) | project-space | teleological | PURSUE-SEED | LOW |

---

## Per-Route Records

### R1 — commit the working tree (the fix-first prerequisite)
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · **Priority: HIGH · Confidence: HIGH**
- **Movement:** review the 60 uncommitted changes and commit them **on a branch** (not `main`) BEFORE touching the compose — protecting the work (incl. the once-lost `api_client.py`) and giving the healthcheck edits a clean separate commit.
- **WHY:** critique D2/D4 — the **least-reversible** risk and the cheapest fix; the `git checkout` incident already lost work once.
- **Guidance Mode:** compact · · "branch-commit is fully reversible AND protective; do it first so a later git mistake can't lose the pile" (the work-protection rationale)

### R2 — add curl + the rebuild discipline
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · **Priority: HIGH · Confidence: HIGH**
- **Movement:** add `RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*` to the Dockerfile; document that you MUST `docker compose up --build` after (a plain `up` reuses the stale curl-less image → the backend healthcheck fails → deadlock).
- **WHY:** the rebuild-trap (verified: the current `crowdjump-backend` image lacks curl) — the most likely failure to actually bite.
- **Guidance Mode:** compact · · "`--build` is the interface between the Dockerfile and the backend healthcheck; make it explicit in the runbook" (the hidden coupling)

### R3 — add the healthchecks + `depends_on: service_started` (stage-1)
- grain: project-space · kind: teleological · engagement-type: **DEVELOP** · **Priority: HIGH · Confidence: HIGH**
- **Movement:** add the gateway `nc` check + the backend `curl /health` check (visibility) AND wire `depends_on` as `service_started` (ordering, NO health-gating) — so nothing is gated on *health* until the checks are proven.
- **WHY:** innovation E3 (the flip) — stage-1 gets ordering + visibility with **zero deadlock risk** on the unverified gateway gate.
- **Guidance Mode:** compact
  - · "`service_started` loses the transient-boot-error avoidance (benign + temporary; the apps retry); the harden step (R5) restores it" (critique's E3 refine)
  - Meaning-gaps:
    - which edges go `service_started` now vs `service_healthy` at harden — low — all three edges stage together; harden together at R5.

### R4 — verify the BACKEND gate now (dummy creds)
- grain: project-space · kind: epistemic · engagement-type: **TEST** · **Priority: HIGH · Confidence: HIGH**
- **Movement:** with curl added, `docker compose build backend`, run the backend standalone with **dummy** `TELEGRAM_API_ID/HASH` + the present DB, and confirm `curl -f /health` returns healthy — de-risking the backend half before any real-creds boot.
- **WHY:** innovation E4 — the backend gate is verifiable NOW (dummy creds satisfy the `${...:?}` guard; the DB is at head; `/health`=`SELECT 1`), narrowing the first-boot unknown to **just the gateway nc line**.
- **Guidance Mode:** compact · · "this needs no real Telegram creds — only the gateway gate (R5) does" (the verifiability split)

### R5 — first-boot confirm the gateway → harden to `service_healthy` (stage-2)
- grain: project-space · kind: epistemic · engagement-type: **TEST** · **Priority: HIGH (creds-gated) · Confidence: MED**
- **Movement:** on the first real `docker compose up --build` (real `api_id/hash`), confirm the gateway reaches `healthy` (the `nc -w 1 ... </dev/null` line exits 0 against the live persistent server — **closes R4-the-open**); THEN upgrade `depends_on` to `service_healthy`.
- **WHY:** decomposition P4 + innovation E3-stage2 — the validation gate; the hard gate is the END state, reached after one validated boot.
- **Guidance Mode:** compact · · "if the gateway never goes healthy → apply R6's fallback (keep the gateway edge at `service_started`), don't hang" (the failure branch)

### R6 — document the forward-edit fallback (never `git checkout`)
- grain: project-space · kind: epistemic · engagement-type: **CONSOLIDATE** · **Priority: MED-HIGH · Confidence: HIGH**
- **Movement:** pre-write the fallback as a FORWARD edit (soften the gateway edge to `service_started`), explicitly NOT a `git checkout`/revert (dangerous on the dirty tree — the incident).
- **WHY:** innovation E6 / critique D2 — a recovery path that doesn't risk the uncommitted pile.
- **Guidance Mode:** compact · · "the rollback for a deadlock is an edit, not a git revert — the tree's uncommitted state makes git-revert unsafe" (incident-grounded)

### R7 — tune `start_period` generous as the R4 hedge
- grain: project-space · kind: epistemic · engagement-type: **REFINE** · **Priority: MED · Confidence: MED**
- **Movement:** set the gateway `start_period` generous (~40s) so a slightly-flaky `nc` line gets room before counting failures; tune down after the real cold-boot is measured.
- **WHY:** innovation E5 — a cheap hedge against the R4 uncertainty.
- **Guidance Mode:** compact · · "generous now, tighten after the first boot measures the real cold-boot" (the empirical tune)

### R8 — a CI compose-boot smoke-test · DEFERRED
- grain: project-space · kind: teleological · engagement-type: **PURSUE-SEED** · **Priority: LOW · Confidence: LOW**
- **Movement:** a CI job that `docker compose up`s the stack with dummy creds and asserts the services reach healthy — catching the rebuild-trap + YAML + gate-hang BEFORE a real deploy.
- **WHY:** innovation E7 (redesign-level absence) — the automated form of the first-boot manual validation.
- **Guidance Mode:** compact · · "revival trigger: when unattended/CI deploys exist (the manual first-boot validation is its seed)" (deferred)

---

## Excluded (candidate-concepts considered + rejected, with reasons)

| Candidate | Why excluded |
|---|---|
| **hard `service_healthy` gates at first apply** | **SUPERSEDED** by the staged plan (R3→R5) — strictly dominated (same payoff, more first-boot deadlock risk). The dead region, not a route. |
| **`git checkout` / git-revert rollback** | **DEAD (the incident):** reverting on the 60-change dirty tree risks losing work. R6 (the forward-edit fallback) is the route that replaces it. |
| **re-deciding the healthcheck design (nc / curl / the gate semantics)** | out of scope — the user said the design "makes sense"; settled by the prior `gateway-healthcheck-choice` finding. |
| **the autoheal sidecar / the R8-finding correction / the gateway-doc update** | the PRIOR inquiry's (`gateway-healthcheck-choice`) routes — a different territory; this inquiry is the *integration-harmony* of applying the change. |

---

## Telemetry

- **Mode:** root / project-space (breadth) · **Entry:** fresh (created `_route.md` this run)
- **Identities enumerated:** 8 · **Routes by kind:** teleological 4 (R1, R2, R3, R8) / epistemic 4 (R4, R5, R6, R7) · **High-priority:** 4 (R1–R4)
- **Engagement-type distribution:** DEVELOP 3 · TEST 2 · CONSOLIDATE 1 · REFINE 1 · PURSUE-SEED 1
- **Individuations made:** split R3 (stage-1 checks+`service_started`) from R5 (stage-2 harden) — the staged plan's two phases are distinct routes; split R4 (verify-backend-now) from R5 (first-boot-gateway) — different verifiability (dummy creds vs real creds); split R6 (the fallback) from R3 — a distinct recovery concern. Folded: the rebuild-trap into R2's guidance (the `--build` interface).
- **Uncertain individuations flagged:** none material.
- **Stale entries:** none (fresh).
- **Convergence:** swept at identity resolution; a second sweep yielded no new goal-relevant identities. Frontier flags: none.
- **Failure modes checked** — LAYER 1: Over-merge (guarded — R3/R5 + R4/R5 split) · Under-coverage (the prerequisite + the staged apply + the validation + the fallback + the deferred all covered) · Wrong-grain (identities, not manifestations) · Goal-loss (every route biased to the safe-apply goal) · Type-misassignment (each verb partitioned by kind + checked) · Index-drift (fresh) — none fired. LAYER 2: Selection-creep (no winner chosen — Priority attributive) · Process-coupling (no control-flow routes — the critical path R1→R2+R3→R4→R5 is a header signal, not a route) · Description-collapse (prescriptive directions) · Manifestation-dump (one route per identity) — none fired.
- **Self-assessment verdict: PROCEED** — the safe-apply route-field is enumerated, typed, and guided; the dominant high-priority routes are R1 (commit-first), R2+R3 (the safe compose change), and R4 (verify the backend gate now), with R5 (the first-boot harden) creds-gated.
