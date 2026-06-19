# Route-Map — Telegram Bot Application Architecture

## User Input

territory: `/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/` (this inquiry's artifacts — `_branch.md` + the six discipline outputs). goal: "a refined bot↔backend architecture principle (the bot is thin frontend; everything forwards to our own backend; the Local Bot API Server / self-hosted Telegram gateway, no file limits) — the boundary, the infra, the file-flow, the control/security rationale — serving control / security / no-limitations / separation-of-concerns / future-proofing; resolving proof-capture's R8." Save the route-map to `…/routelister.md`; the index lives at `…/_route.md` (fresh — created this run).

---

## Map Header

- **Mode:** root / project-space (breadth) · **Entry:** fresh
- **Identities enumerated:** 10 · **High-priority:** 5 · **Excluded:** 6
- **At-a-glance:** the onward field is **6 build/activate-routes** (DEVELOP/DEEPEN/CONSOLIDATE — the gateway, the base-URL switch, the cap change, the file path, the co-located deployment, the confirm/document) and **4 sharpen-routes** (TEST/REFINE/PURSUE-SEED — verify-the-invariant, the gateway-SPOF posture, the staging cleanup, the Mini-App alternative). **The architecture already exists** (a pure-API-client aiogram bot → authed HTTP seam → FastAPI), so most routes are *activate*, not *design*. Critical path: **R1+R5 → R2+R3 → R4** (the gateway + shared volume → point the bot + raise the cap → build the file path). The one new build is **R4 (the file path)**; the one load-bearing audit is **R7 (verify-the-invariant)**.

---

## Route Index

| # | Direction | grain | kind | engagement-type | Priority | Conf |
|---|---|---|---|---|---|---|
| R1 | the Local Bot API Server (our self-hosted Telegram gateway) | project-space | teleological | DEVELOP | HIGH | HIGH |
| R2 | the aiogram base-URL switch (point the bot at the gateway) | project-space | teleological | DEEPEN | HIGH | HIGH |
| R3 | the file-cap change (raise `TG_FILE_LIMIT_MB`) | project-space | teleological | DEEPEN | MED-HIGH | HIGH |
| R4 | the file path (submit → backend ingest → bytea; the bot relays the event, never bytes) | project-space | teleological | DEVELOP | HIGH | MED |
| R5 | the co-located deployment + shared volume | project-space | teleological | DEVELOP | HIGH | MED |
| R6 | confirm + document the pure-API-client invariant + the gateway scope | project-space | epistemic | CONSOLIDATE | MED | HIGH |
| R7 | verify-the-invariant (no flow bypasses the api_client / touches bytes) | project-space | epistemic | TEST | HIGH | HIGH |
| R8 | the gateway-SPOF / availability posture | project-space | epistemic | REFINE | MED | MED |
| R9 | the staging-dir cleanup robustness | project-space | epistemic | REFINE | MED | MED |
| R10 | the Mini-App alternative frontend (+ its auth adapter) | project-space | teleological | PURSUE-SEED | LOW | LOW |

---

## Per-Route Records

### R1 — the Local Bot API Server (our self-hosted Telegram gateway)
- **Goal:** the bot architecture · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** self-host the Local Bot API Server (`tdlib/telegram-bot-api`) via Docker — with a Telegram `api_id`/`api_hash`, `--local` mode, and a file directory — on the internal network; the cap is gone (~2GB).
- **WHY:** decomposition's P1; innovation's E1 — **our self-hosted Telegram gateway**, the single Telegram integration point that removes the file limits ("no limitations from the beginning").
- **Priority:** HIGH · **Confidence:** HIGH (a known Docker image)
- **Guidance Mode:** compact
  - · "scope = **Telegram I/O only** (incoming messages + files + outgoing bot messages/notifications) — NOT the rail's TON crypto sends (those are a different rail)" (the critique's E1 correction)
  - · "keep it on the internal network; it's the new operational surface (see R8)" (security + the SPOF)

### R2 — the aiogram base-URL switch (point the bot at the gateway)
- **Goal:** the bot architecture · **grain:** project-space · **kind:** teleological · **engagement-type:** DEEPEN
- **Movement:** point the aiogram `Bot` session at the local server (`AiohttpSession(api=TelegramAPIServer.from_base("http://<gateway>:8081"))`); make it config-driven (`TELEGRAM_API_BASE`, default = public API for dev).
- **WHY:** decomposition's P2; the activation switch — **identical handler code, only the base URL changes** (the invariant).
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "NO handler/flow code changes — only the session base URL (preserves the pure-API-client invariant)" (the airtight-invariant rule)

### R3 — the file-cap change (raise `TG_FILE_LIMIT_MB`)
- **Goal:** the bot architecture · **grain:** project-space · **kind:** teleological · **engagement-type:** DEEPEN
- **Movement:** once R1+R2 are live, raise `TG_FILE_LIMIT_MB` to a high **sanity ceiling** (e.g. 500MB) / relax the `submit.py` `FILE_TOO_BIG` guard; update the `texts.SUBMIT_ASK_FILE` hint.
- **WHY:** decomposition's P3; **resolves proof-capture's R8** — the recording-length cap becomes unnecessary.
- **Priority:** MED-HIGH · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "keep a *sane* ceiling (not literally unlimited) to bound abuse + disk" (the open flag)

### R4 — the file path (submit → backend ingest → bytea; the bot relays the event, never bytes)
- **Goal:** the bot architecture · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** build the one new piece — on a received recording, the `submit.py` handler forwards a file **reference** (the gateway's local path) to a **backend ingest endpoint** over the authed seam; the **backend reads the bytes from the shared dir** + stores them (bytea-in-Postgres, proof-capture) + flips the Jump to `submitted`; enable `PROOF_UPLOAD_ENABLED`.
- **WHY:** decomposition's P4; innovation's E2 — the **control-plane/data-plane split** (the bot relays the *event*; files are the *data plane*; the bot never touches the bytes).
- **Priority:** HIGH · **Confidence:** MED (rests on co-location — R5)
- **Guidance Mode:** compact
  - · "the bot forwards a file REFERENCE; the BACKEND reads the bytes — the bot never streams bytes (the airtight thin-bot invariant)" (critique E2)
  - · "fallback if NOT co-located: the bot streams the bytes to the ingest endpoint — a known invariant-relaxation, worse for big files" (the no-co-location case)
  - **Meaning-gaps:**
    - the ingest endpoint's shape (path-handoff vs streamed-bytes) — high — decided by R5 (co-location)
    - the bytea store + the Jump flip — mid — the proof-capture seam

### R5 — the co-located deployment + shared volume
- **Goal:** the bot architecture · **grain:** project-space · **kind:** teleological · **engagement-type:** DEVELOP
- **Movement:** co-locate the gateway + the backend (a docker-compose with the gateway's file dir as a **shared volume** mounted into the backend) so the backend reads the file from disk; the bot can be a separate process pointed at both.
- **WHY:** decomposition's P5; the precondition for the byte-free file path (R4) — without it, the bot-streams fallback applies.
- **Priority:** HIGH · **Confidence:** MED (a deployment-topology choice)
- **Guidance Mode:** compact
  - · "the shared volume is the coupling between the gateway (R1) and the backend ingest (R4); co-location is the DEFAULT" (critique — co-location-default)

### R6 — confirm + document the pure-API-client invariant + the gateway scope
- **Goal:** the bot architecture · **grain:** project-space · **kind:** epistemic · **engagement-type:** CONSOLIDATE
- **Movement:** confirm + document the architecture as the invariant — the bot is a pure API client (no domain logic; authed `BOT_BRIDGE_SECRET` seam); the Stage-A→B transition; the **client-agnostic backend** (the bot is *one* frontend); the **gateway's correct scope** (Telegram I/O, not the rail's TON sends). Update `tg_bot_bom.md`.
- **WHY:** innovation's E3 — the architecture is **DONE**; the deliverable is a confirmation + documentation, not a redesign.
- **Priority:** MED · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "document the gateway = Telegram I/O ONLY (the E1 correction) + the client-agnostic-backend principle" (the corrected scope + the future-proofing)

### R7 — verify-the-invariant (no flow bypasses the api_client / touches bytes)
- **Goal:** the bot architecture · **grain:** project-space · **kind:** epistemic · **engagement-type:** TEST
- **Movement:** audit the bot flows to confirm the invariant is actually enforced — no handler opens a DB session, reaches a service directly, or handles file bytes inline (the `submit.py` cap logic is fine; the file path must keep the bot byte-free).
- **WHY:** the critique's E3 refine — "confirm" must be *validated*, not just trusted from the docstrings (the invariant is structurally enforced — the bot has no DB session — but a quick audit makes it certain).
- **Priority:** HIGH · **Confidence:** HIGH
- **Guidance Mode:** compact
  - · "grep the flows: no `db`/`services`/`session` imports; no inline byte reads in R4's path" (the structural check)

### R8 — the gateway-SPOF / availability posture
- **Goal:** the bot architecture · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFINE
- **Movement:** decide the availability posture for the gateway — a SPOF for the **entire** Telegram surface (in + out); at launch a single instance + auto-restart (Docker restart policy + a healthcheck) + monitoring; HA at scale.
- **WHY:** the critique's E6 — if the gateway is down, the bot can't receive OR send anything; honest about the availability dependency.
- **Priority:** MED · **Confidence:** MED
- **Guidance Mode:** compact
  - · "single instance + auto-restart at launch (proportionate to low volume); HA is the scaling graduation; the Mini App (R10) can remove the gateway from the upload path if it bites" (the SPOF posture)

### R9 — the staging-dir cleanup robustness
- **Goal:** the bot architecture · **grain:** project-space · **kind:** epistemic · **engagement-type:** REFINE
- **Movement:** make the gateway's file dir (ephemeral staging) self-cleaning — the backend deletes the staging file right after a successful ingest; don't delete on a failed ingest (retry); a periodic sweep for orphaned staging files.
- **WHY:** innovation's E5 + the critique — the staging dir must not fill (it would crash the gateway SPOF); distinct from proof-capture's durable-copy retention.
- **Priority:** MED · **Confidence:** MED
- **Guidance Mode:** compact
  - · "delete-after-ingest + a sweep for orphans; the durable copy is bytea (proof-capture's retention is separate)" (the staging lifecycle)

### R10 — the Mini-App alternative frontend (+ its auth adapter)
- **Goal:** the bot architecture · **grain:** project-space · **kind:** teleological · **engagement-type:** PURSUE-SEED
- **Movement:** develop the surfaced-but-deferred alternative — a Telegram Mini App / web frontend that POSTs directly to the backend (bypassing the Bot API + the gateway for uploads), with its own auth adapter (Mini App `initData` validation, not the bot bridge).
- **WHY:** innovation's E7 + the critique — the client-agnostic backend supports a drop-in frontend (domain-level), but each frontend needs its OWN auth adapter; the Mini App also **de-risks the gateway SPOF** for uploads.
- **Priority:** LOW · **Confidence:** LOW (deferred)
- **Guidance Mode:** compact
  - · "revival trigger: if the gateway's availability/ops cost bites, OR a richer web upload UX is wanted — the Mini App removes the gateway from the upload path" (critique E7)
  - · "the DOMAIN API is reusable; the AUTH is a new adapter (initData), not zero new code" (critique E4)

---

## Excluded (candidate-concepts considered + rejected, with reasons)

| Candidate | Why excluded |
|---|---|
| **The backend DOMAIN logic** (the clarifier, the verification, the money loop) | `_branch` NOT-list — the bot *forwards* to it; the backend *owns* the rules. This inquiry is the bot↔backend *architecture*, not the domain. |
| **The proof-storage design** (the `Proof` model / bytea / retention) | proof-capture's concept; this inquiry *delivers the bytes to it* (R4), it doesn't design the storage. |
| **The verification component** | downstream — consumes the *submitted* proof; out of scope. |
| **The rail's TON crypto sends** (settlement refunds, withdrawals) | **NOT Telegram I/O** — the gateway has no role there (the critique's E1 correction); a different rail entirely. |
| **MTProto / a userbot** | the rejected alternative — loses the bot Start-button UX + carries spam-ban risk (sensemaking eliminated). |
| **Re-deciding the transport / the launch stance** | the user chose the Local Bot API Server; settled. |

---

## Telemetry

- **Mode:** root / project-space (breadth) · **Entry:** fresh (created `_route.md` this run)
- **Identities enumerated:** 10 · **Routes by kind:** teleological 6 (R1–R5, R10) / epistemic 4 (R6–R9) · **High-priority:** 5 (R1, R2, R4, R5, R7)
- **Engagement-type distribution:** DEVELOP 4 · DEEPEN 2 · CONSOLIDATE 1 · TEST 1 · REFINE 2 · (PURSUE-SEED 1 — R10 counted under teleological)
- **Individuations made:** folded the E1 scope-correction (gateway = Telegram I/O, not the rail's TON sends) into R1's guidance + R6 (document the correct scope) rather than a standalone route; kept R7 (verify-the-invariant) split from R6 (confirm/document) — the audit is an epistemic TEST distinct from the documentation; kept R10 (Mini App) as a deferred PURSUE-SEED.
- **Uncertain individuations flagged:** R4 (the file path) vs R5 (co-location) — R5 is the precondition that decides R4's ingest shape; review on a depth run if inseparable.
- **Stale entries:** none (fresh).
- **Convergence:** swept at identity resolution; a second sweep yielded no new goal-relevant identities. Frontier flags: none.
- **Failure modes checked** — LAYER 1: Over-merge (guarded — R7 split from R6) · Under-coverage (all 6 pieces + the critique's 1 correction + 5 caveats covered) · Wrong-grain (identities, not manifestations) · Goal-loss (every route biased to the bot-architecture goal) · Type-misassignment (each verb partitioned by kind + checked) · Index-drift (fresh) — none fired. LAYER 2: Selection-creep (no winner chosen — Priority attributive) · Process-coupling (no control-flow routes — the critical path R1+R5→R2+R3→R4 is a header signal, not a route) · Description-collapse (prescriptive directions) · Manifestation-dump (one route per identity) — none fired.
- **Self-assessment verdict: PROCEED** — the onward route-field is enumerated, typed, and guided; ready for the consumer.
