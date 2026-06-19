# Surfacing — Healthcheck Integration Harmony

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-19_12-33__healthcheck-integration-harmony/_branch.md`

(Goal: a harmony / integration-risk audit + a sequencing judgment — surface disharmonies/hidden issues of the proposed healthcheck change set against the *existing* system, and judge fix-first-or-not. Design is settled; this is integration.)

---

## Mode + Entry

- **Mode:** artifact (concrete territory: the real `docker-compose.yml` / `Dockerfile` / `src/` + the project's git state) + the proposed change set as the audited subject. **Entry:** signal-first.
- **Territory:** explicit-bounded — (A) change↔compose consistency, (B) change↔build/image consistency, (C) the broader project/git state, (D) the validation gap. No boundary-discovery.
- **Focus-deep fired** — ran `git status`, `alembic current`, `docker images` to ground the audit on the *real* state, not assumptions.

---

## Traversal Trace

### Region A — change ↔ existing-compose consistency (the narrow harmony)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| A1 | the `depends_on` long-form conversion is correct (the bot has TWO edges; both must be in map form) | core | HIGH | the proposed form is valid YAML |
| A2 | **the gateway healthcheck now GATES backend + bot startup** → the whole stack's startup hinges on it passing | core | HIGH | the deadlock-risk concentrator |
| A3 | the bot is `profiles: ["bot"]` → default `up` starts gateway+backend only; the bot's `depends_on` only matters with `--profile bot` | sub | HIGH | scopes A2's bot-edge |
| A4 | the backend `/health` does `SELECT 1` → needs the DB; **DB is at head `5314f15824cf` + the file exists** → it will pass | sub | HIGH | **confirmed-OK — not an issue** |
| A5 | in-container reachability (`nc`→127.0.0.1:8081, `curl`→localhost:8000) — both in-container localhost | side | HIGH | fine; no host-port needed |

### Region B — change ↔ build/image consistency (the rebuild trap)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| B1 | **the Dockerfile `curl` add REQUIRES a rebuild** — the current `crowdjump-backend` image was built 22h ago WITHOUT curl; `docker compose up` *without* `--build` uses the stale image → `curl` absent → backend healthcheck fails → **deadlock (backend never healthy → bot never starts)** | core | HIGH | **THE concrete integration trap** |
| B2 | the bot shares the image (`build: .`) → curl lands in it too | side | HIGH | harmless |
| B3 | adding curl = a first `apt-get` layer in a currently-apt-free Dockerfile | side | MED | minor build-surface addition |

### Region C — the broader project / git state (the commit-first lens)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| C1 | **the working tree is heavily uncommitted — 60 changes (27 modified + 33 untracked)**, incl. the compose work (untracked) + `api_client.py` (modified) | core | HIGH | the commit-first candidate; last commit `cb032d8` |
| C2 | the **`git checkout` incident precedent** — `api_client.py` was already lost+restored once; destructive git ops on this tree are dangerous, and more uncommitted change compounds the loss-risk | core | HIGH | the *why* behind C1 |
| C3 | applying the change adds ~2 already-untracked files + 0 new edits beyond them | sub | MED | low *incremental* risk, but onto a big pile |

### Region D — the validation gap (never-run-end-to-end)

| # | Item | Tag | Conf | Note |
|---|---|---|---|---|
| D1 | **the compose stack has NEVER been run end-to-end** (needs real `api_id/hash`) → we're adding *startup gates* to an unvalidated stack | core | HIGH | gates on an unproven boot path |
| D2 | the gateway `nc` line is verified for open/closed discrimination but **NOT against the live persistent server** (the R4 open) — and it now **gates the whole stack's startup** | core | HIGH | **escalates R4 from "nice to confirm" to "gates startup"** |
| D3 | the `${TELEGRAM_API_ID:?...}` guard → no compose command (`config`/`build`/`up`) runs without creds (even dummy) | sub | MED | testing the change needs dummy creds |

---

## State Summary

- **Territory echo:** the proposed healthcheck change ↔ the real compose/Dockerfile/code + the project's git/validation state.
- **Purpose echo:** surface disharmonies/hidden issues + judge fix-first-or-not (design settled).
- **Coverage map:** Region A (compose-consistency) — confirmed; Region B (build/image) — confirmed (the rebuild trap is concrete); Region C (git state) — confirmed (60 uncommitted); Region D (validation) — confirmed. Aggregate: every region carried core items.
- **Confirmed-absent:** the DB-migration hidden issue (A4 — DB is at head + present, so `/health` passes; NOT a blocker).
- **Concept-names list:**
  - `rebuild-trap` (coined-term, B1) — the Dockerfile change deadlocks the stack if `--build` is skipped.
  - `stack-gated-on-gateway-health` (coined-term, A2/D2) — backend+bot startup now hinges on the unverified gateway nc-check.
  - `uncommitted-pile` (coined-term, C1) — 60 uncommitted changes; the commit-first candidate.
  - `git-checkout-precedent` (structural-reference, C2) — the prior loss+restore; the fragility argument.
  - `never-run-end-to-end` (coined-term, D1) — the compose stack has never booted; gates added to an unproven path.
  - `r4-escalated` (structural-reference, D2) — the live-gateway nc confirm is now load-bearing for startup, not just for the healthcheck.
- **Recency distribution:** git/DB/image probes = live (today). (Descriptive.)
- **Frontier flags:**
  - Does the gateway `nc` line actually pass against the *live* server (R4) — now gating startup (sensemaking/critique to weigh; needs real creds to fully close).
  - Should the uncommitted pile be committed before applying (C1/C2 — the sequencing question's biggest input).
  - Is there a softer gate (e.g., bot waits on gateway `service_started` not `service_healthy`) that de-risks the deadlock while keeping the readiness benefit — for sensemaking.
- **Workspace-populated:** `{populated: true, populated-at: 2026-06-19_12-3x, extent: 4 regions / 15 items}`.

---

## Telemetry

- Mode: artifact · Entry: signal-first
- Cycles: 4 (one per region) · Items: 15 · Tags: core 8 / sub 4 / side 3 / umbrella 0
- Sub-phase fired: no (explicit-bounded) · Focus-deep fired: yes (git/DB/image probes)
- Convergence: territory swept; no item filtered at uncertain level; nothing rejected
- Workspace-overload: not triggered
- Failure modes checked — LAYER 1: Missed-relevance (guarded — probed real state vs assuming) · Surfaced-irrelevance (none) · Over-coverage (no) · Territory-mis-binding (no) · others (n/a) — none fired. LAYER 2: Interpretive-overstep (held to item-tagging; the *verdict* — fix-first-or-not — is left to sensemaking/critique) · Purpose-loss (no) · Self-coupling (no) — none fired.
- `items_with_mtime`: 0 · `items_without_mtime`: 15
- **Self-assessment: PROCEED** — three genuine hidden issues surfaced (the rebuild-trap B1; the uncommitted-pile C1/C2; the stack-now-gated-on-an-unverified-gateway-check A2/D1/D2), plus one candidate-issue confirmed NOT a problem (the DB, A4). The fix-first-or-not judgment + severity-weighting is on the table for sensemaking.
