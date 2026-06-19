# Concept-Map Index — Healthcheck Integration Harmony

> Persistent identity-set for this inquiry's onward route-field (routelister-owned; the `_route.md` state file).
> Records ONLY the within-concept concept-map — identities + their own depth/individuation/timestamps.
> No process/control-flow state. Load → integrate → persist across runs.
> Goal: the SAFE APPLY sequence for the healthcheck change — commit the uncommitted tree first; STAGE the gate
> (checks + `depends_on: service_started` now → verify the backend gate with dummy creds → harden to
> `service_healthy` after the first validated `--build` boot confirms the gateway nc line) — with a
> forward-edit fallback (never `git checkout`) and the mandatory `--build` rebuild.

## Identity-Set

| Identity | engagement-type | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|
| R1 · commit the working tree (branch) | DEVELOP | not drilled | the fix-first PREREQUISITE — branch-commit the 60 uncommitted changes (least-reversible risk; the `git checkout` incident lost work once); gives the healthcheck edits a clean separate commit | 2026-06-19_12-51 | 2026-06-19_12-51 |
| R2 · add curl + the `--build` rebuild discipline | DEVELOP | not drilled | the **rebuild-trap** (the current image lacks curl → plain `up` deadlocks the backend check); `--build` is the Dockerfile↔backend-check interface | 2026-06-19_12-51 | 2026-06-19_12-51 |
| R3 · add checks + `depends_on: service_started` (stage-1) | DEVELOP | not drilled | the safe compose change — checks (visibility) + ordering WITHOUT health-gating → zero deadlock on the unverified gateway gate; loses the benign+temporary transient-boot-error avoidance (restored at R5) | 2026-06-19_12-51 | 2026-06-19_12-51 |
| R4 · verify the BACKEND gate now (dummy creds) | TEST | not drilled | the backend gate is verifiable NOW (dummy creds satisfy the `${...:?}` guard; DB at head; `/health`=`SELECT 1`) → narrows the first-boot unknown to JUST the gateway nc line; needs NO real Telegram creds | 2026-06-19_12-51 | 2026-06-19_12-51 |
| R5 · first-boot confirm gateway → harden to `service_healthy` (stage-2) | TEST | not drilled | **creds-gated** — the first real `--build` boot confirms the gateway `nc` line exits 0 against the live persistent server (closes the R4-open), THEN upgrade the gates to `service_healthy`; the hard gate is the END state | 2026-06-19_12-51 | 2026-06-19_12-51 |
| R6 · document the forward-edit fallback (never `git checkout`) | CONSOLIDATE | not drilled | the recovery for a deadlock is a FORWARD edit (soften the gateway edge to `service_started`), NOT a git revert (unsafe on the dirty tree — the incident) | 2026-06-19_12-51 | 2026-06-19_12-51 |
| R7 · tune `start_period` generous as the R4 hedge | REFINE | not drilled | generous (~40s) so a slightly-flaky nc line gets room before counting failures; tighten after the first boot measures the real cold-boot | 2026-06-19_12-51 | 2026-06-19_12-51 |
| R8 · a CI compose-boot smoke-test | PURSUE-SEED | not drilled | deferred; CI `up`s the stack with dummy creds + asserts healthy → catches the rebuild-trap + YAML + gate-hang pre-deploy; the automated form of R5's manual first-boot validation; revival = when unattended/CI deploys exist | 2026-06-19_12-51 | 2026-06-19_12-51 |

## Individuation History

- **2026-06-19_12-51 (fresh):** 8 identities individuated from the inquiry artifacts.
  - **Splits held (lean-to-split):** R3 (stage-1: checks+`service_started`) kept split from R5 (stage-2: harden) — the staged plan's two phases are distinct routes with different creds-needs; R4 (verify-backend-now, dummy creds) kept split from R5 (first-boot-gateway, real creds) — different verifiability; R6 (the fallback) kept split from R3 — a distinct recovery concern.
  - **Folds:** the rebuild-trap → into R2's depth-signal (the `--build` interface), not a standalone route.
  - **Routed to Excluded:** **hard `service_healthy` gates at first apply** [SUPERSEDED by the staged plan — strictly dominated], **`git checkout`/git-revert rollback** [DEAD — the incident; R6 replaces it], re-deciding the healthcheck design [out of scope — settled], the prior inquiry's routes (autoheal / R8-correction / gateway-doc) [different territory].

## Invocation Log

- **2026-06-19_12-51** · mode: root / project-space (breadth) · entry: fresh · 8 identities (teleological 4 / epistemic 4) · high-priority 4 (R1–R4) · 0 stale · 0 uncertain-individuation · verdict: PROCEED.
