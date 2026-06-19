---
status: active
model: claude-opus-4-8[1m]
effort: high
---
# Finding: Healthcheck Integration Harmony

## Question

Before applying the agreed healthcheck change set to Crowdjump's gateway deployment, the user asked to **"double-check the harmony of what we have and what you're suggesting, and [decide] if we should resolve some hidden issues first or not."**

The change set (the *design* of which was already settled and agreed): add `curl` to the backend `Dockerfile`; add a gateway healthcheck (`nc -w 1 127.0.0.1 8081 </dev/null`) and a backend healthcheck (`curl -f /health`); convert `docker-compose.yml`'s `depends_on` to the long form, gating the bot and backend on `condition: service_healthy`.

The goal: a **harmony / integration-risk audit + a sequencing judgment** — surface any disharmonies or hidden issues between the change and the *existing* system, and judge whether anything should be resolved **before** applying. The design itself was explicitly out of scope (not re-litigating `nc`-vs-alternatives, `curl`-vs-stdlib, or the gate semantics).

## Finding Summary

- **The design is harmonious — but applying it is more than pasting YAML, and yes, there is something to resolve first.** Probing the real state (not assuming) surfaced three genuine integration issues and cleared one suspected one.

- **The one true fix-FIRST (and it's orthogonal to the healthcheck): commit the working tree.** The repo has **60 uncommitted changes** (27 modified + 33 untracked), including the compose work and the `api_client.py` that was already **lost and restored once** in an earlier `git checkout` incident. This is the **least-reversible** risk and the **cheapest** to fix — commit it (on a branch) before adding more change.

- **The headline correction to the apply *strategy*: stage the gate, don't hard-gate now.** The change converts startup from best-effort to **hard health gates**, which means a *single* failing healthcheck now **blocks the whole stack**. Since the gateway `nc` line is unverified against the live server and no real credentials are available to test it now, **wiring `service_healthy` immediately risks a silent startup hang**. The strictly-safer path: add the healthchecks but wire `depends_on: service_started` now (ordering + visibility, **no deadlock**), then **harden to `service_healthy` after the first successful boot proves the checks**.

- **A concrete trap to bake in, not discover: the rebuild.** The current backend image was built **without curl**; a plain `docker compose up` would reuse that stale image, the backend healthcheck (`curl`) would be missing, and the backend would never go healthy — deadlocking the stack. The Dockerfile change **requires `docker compose up --build`**.

- **You can de-risk half of it now, with no real credentials.** The **backend** gate is verifiable today (dummy `api_id/hash` satisfy the compose guard, the DB is migrated and present, `/health` runs `SELECT 1`) — so build + run the backend standalone and confirm it goes healthy. That narrows the only real first-boot unknown to **the gateway `nc` line**.

- **The fallback must be a forward edit, never a git revert.** If the stack deadlocks, the recovery is to **edit** the compose (soften the gateway edge to `service_started`) — **not** `git checkout`, which is dangerous on the 60-change uncommitted tree (the incident).

- **One suspected issue cleared:** the DB. The backend `/health` touches the DB (`SELECT 1`), and the DB is migrated (at head) and present — so that gate passes; no action.

## Finding

### Why this audit mattered

A small compose change sits on the project's biggest availability risk (the gateway), and the assistant had asserted "every gap is resolved." The valuable thing this audit did was **probe the real state instead of trusting that claim** — and the claim turned out *not* to be fully warranted: there were real integration items, and a strictly-safer apply strategy than the one proposed.

### The design is harmonious; the risk is in *applying / sequencing / validating*

Nothing in the healthcheck *design* conflicts with the existing system: the YAML coheres, the in-container reachability is fine (`nc`→127.0.0.1:8081, `curl`→localhost:8000), and the DB is ready so `/health` passes. The hidden issues are entirely about **how and in what order you apply it**, and about the project's surrounding state.

### Issue 1 (fix FIRST, orthogonal): the uncommitted pile

The working tree carries 60 uncommitted changes, and the project has *already demonstrated* it can lose work to a careless git operation (the `api_client.py` checkout incident). Piling more change onto that tree raises the stakes of the next mistake. This is the **least-reversible** risk in the whole picture — and the cheapest to neutralize: **commit the pile on a branch first**, which also gives the healthcheck edits a clean, separate commit.

### Issue 2 (the strategy correction): stage the gate

The change's real nature is "convert `depends_on` from best-effort ordering to **hard health gates**." That is correct *as an end state*, but it means the whole stack's startup now hinges on every gated healthcheck passing. The gateway `nc` line is verified to discriminate open/closed against a test listener, but **not against the live persistent server** (the `-w 1` timeout behavior), and real credentials to test it aren't available now. Wiring `service_healthy` immediately therefore gates the stack on an unverified check — a silent hang if it fails.

The strictly-safer path (which **supersedes** "hard gates now + a fallback"): add the healthchecks but wire **`depends_on: service_started`** at first apply. That delivers the launch payoff — **ordering** (the bot/backend wait for the gateway/backend container to start) and **`docker ps` visibility** — with **zero deadlock risk**. Then, after the first successful `--build` boot confirms the gateway actually reaches `healthy`, **upgrade to `service_healthy`**. The honest caveat: `service_started` waits for *started*, not *ready*, so it loses the transient-boot-error avoidance that `service_healthy` gives — but that transient is benign (the apps retry) and temporary (the harden step restores it).

### Issue 3 (bake in, don't discover): the rebuild

The current `crowdjump-backend` image was built without curl. A plain `docker compose up` reuses it, the backend healthcheck has no `curl`, the backend never goes healthy, and the stack deadlocks. The Dockerfile change **mandates `docker compose up --build`** — this is the (otherwise hidden) interface between the Dockerfile and the backend healthcheck.

### What you can verify now, and what must wait

The **backend** gate is verifiable today with no real Telegram credentials: dummy `TELEGRAM_API_ID/HASH` satisfy the compose `${...:?}` guard, the DB is migrated and present, and `/health` is a real readiness check. So build the curl image, run the backend standalone, and confirm `curl /health` goes healthy. That leaves **only the gateway `nc` line** as the genuine first-real-boot unknown — which closes on the first `--build` boot with real credentials.

### The recovery must not use git

If anything hangs, the fix is a **forward edit** — soften the gateway `depends_on` edge to `service_started`. It must explicitly **not** be a `git checkout`/revert, because reverting on the 60-change uncommitted tree risks losing work (the incident). The fallback should be written down *before* the first boot so a hang is calmly recoverable.

### The buildable pieces

The companion **`routelister.md`** lists eight typed onward routes: commit-first; the curl + rebuild discipline; the checks + `service_started` (stage-1); verify the backend gate now; the first-boot gateway confirm + harden to `service_healthy` (stage-2); the forward-edit fallback; the `start_period` hedge; and a deferred CI boot-smoke-test.

## Next Actions

### MUST

- **What:** Commit the working tree on a branch BEFORE touching the compose — protecting the 60 uncommitted changes (incl. the once-lost `api_client.py`) and giving the healthcheck edits a clean separate commit.
  - **Who:** the developer (`git`).
  - **Gate:** condition-bound — before any further edits.
  - **Why:** the least-reversible risk and the cheapest fix; the `git checkout` incident already lost work once.

- **What:** Apply the change STAGED — add curl (Dockerfile) + the gateway `nc` healthcheck + the backend `curl /health` healthcheck + `depends_on: condition: service_started` (NOT `service_healthy`) on the bot/backend edges; rebuild with `docker compose up --build`.
  - **Who:** infra (the Dockerfile + compose edits + a rebuild).
  - **Gate:** condition-bound — after the commit.
  - **Why:** delivers ordering + visibility with zero deadlock risk on the unverified gateway gate; `--build` avoids the stale-image trap.

- **What:** Verify the backend gate now (no real creds) — build the curl image, run the backend standalone with dummy `api_id/hash` + the present DB, confirm `curl /health` reports healthy.
  - **Who:** infra (a local check).
  - **Gate:** condition-bound — alongside the staged apply.
  - **Why:** narrows the first-boot unknown to just the gateway `nc` line.

- **What:** On the first real `docker compose up --build` (real `api_id/hash`), confirm the gateway reaches `healthy` (the `nc` line exits 0 against the live persistent server — closes the open item); THEN upgrade the `depends_on` edges to `condition: service_healthy`.
  - **Who:** whoever first runs the stack with real creds.
  - **Gate:** condition-bound — the validation step; the hard gate is the end state.
  - **Why:** hardens the gate only after the gated check is proven.

### COULD

- **What:** Pre-document the forward-edit fallback (soften the gateway edge to `service_started` if it hangs) — explicitly NOT a `git checkout`.
  - **Who:** a runbook note.
  - **Gate:** condition-bound — before the first boot.
  - **Why:** a recovery path that can't lose the uncommitted work.

- **What:** Set a generous gateway `start_period` (~40s) as a hedge against the unverified `nc` line; tune down after the real cold-boot is measured.
  - **Who:** infra.
  - **Gate:** condition-bound — part of the stanza.
  - **Why:** cheap insurance against a slightly-flaky check during boot.

### DEFERRED

- **What:** A CI compose-boot smoke-test (dummy creds) that asserts the stack reaches healthy — catching the rebuild-trap + YAML + gate-hang before a real deploy.
  - **Gate:** observable — revive when unattended/CI deploys exist.
  - **Why (if revived):** the automated form of the first-boot manual validation.

## Reasoning

The audit's conclusions are held with high confidence because the load-bearing facts were **probed this session**, not assumed: `git status` (60 uncommitted), `docker images` (the backend image lacks curl), `alembic current` (DB at head), and the earlier dummy-creds `docker compose config` + backend build. The critique's strongest prosecution — that `service_started` is weaker than `service_healthy` (it waits for *started*, not *ready*) — is real and was answered by refining the claim (the lost transient-avoidance is benign and temporary, restored at the harden step), not by dismissing it.

**What was rejected / superseded, and why:**

- **Hard `service_healthy` gates at first apply** was *superseded* by the staged plan — it is strictly dominated: same eventual payoff, but it gates the whole stack on an unverified check with no credentials available to test it, risking a silent hang. Staging gets the same launch value (ordering) with zero deadlock risk.
- **A `git checkout` / git-revert rollback** was killed: on the 60-change uncommitted tree, reverting risks losing work (the incident). The forward-edit fallback replaces it.
- **Re-deciding the healthcheck design** was out of scope — the user agreed the design "makes sense"; this audit is about integration.
- **Treating the uncommitted pile as out of scope** was rejected: the user asked about the harmony of "what we have," and the pile is a live, demonstrated risk — it is the single most important "resolve-first" answer.

The most important reasoning to carry: the assistant's prior "every gap is resolved" was *not* fully warranted — there were genuine integration issues (the rebuild-trap, the gate-deadlock-on-an-unverified-check) and a strictly-safer apply strategy (stage the gate). The harmony is in the *design*; the risk is in *applying, sequencing, and validating*.

## Open Questions

### Monitoring
- **The live gateway `nc` `-w` behavior** — whether `nc -w 1 ... </dev/null` exits 0 against the persistent running gateway (vs the test listener that closed). Observable on the first real-creds `--build` boot; the MUST "confirm the gateway reaches healthy" closes it, and it is the gate to `service_healthy`.

### Refinement Triggers
- **The `start_period` value** — tune after the real cold-boot is measured.
- **The CI boot-smoke-test re-opens** when unattended/CI deploys exist.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
[Context — the change set the assistant proposed for adding healthchecks: add curl to the Dockerfile; gateway nc healthcheck + backend curl /health healthcheck; depends_on long-form gating bot/backend on service_healthy; deferred follow-ups; one open = confirm the nc line against the live gateway.]

"and it makes sense. but i would like to double check the harmony of what we have and what you are suggesting and if we should resolve some hidden issues first or not"
```

</details>
