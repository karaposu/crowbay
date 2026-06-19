# Surfacing — Telegram Bot Application Architecture

## User Input

`/Users/ns/Desktop/projects/crowboy/devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/_branch.md`

Purpose (from `_branch.md` Goal): surface the design elements of the **Telegram bot application architecture** (the bot is thin frontend; everything forwards to our own backend; the Local Bot API Server, no file limits) across current-architecture / thin-bot-principle / file-handling / local-API-infra / bot↔backend-seam / control-security / boundary-shape / graduations / proof-capture-connection, serving **control / security / no-limitations / separation-of-concerns / future-proofing**.

## Mode + Entry

- **Mode:** `possibility` (candidate design elements; **grounded in the verified current codebase** — aiogram bot + httpx `ApiClient` + FastAPI). **Entry:** `signal-first`. **Territory:** `abstract-bounded` (the bot↔backend architecture + the Telegram/local-API substrate + the existing code). Boundary-discovery **skipped**.
- **Relevance key:** `core` = load-bearing for the architecture principle · `sub` = a sub-piece · `side` = adjacent/deferrable · `umbrella` = a cross-cutting pivot.

---

## Traversal Trace

| # | Region | Item id | Relevance | Conf | Step note |
|---|---|---|---|---|---|
| 1 | R1 current | `A-API-CLIENT` (`src/bot/api_client.py` — an httpx `ApiClient`; the bot **already forwards to the backend over HTTP**) | umbrella | HIGH | **THE key finding — the user's principle is already realized** |
| 2 | R1 current | `A-AIOGRAM` (the bot is **aiogram v3** — Bot/Dispatcher/Router/FSM) | core | HIGH | the framework; base-URL is switchable on the `Bot`/session |
| 3 | R1 current | `A-FASTAPI-BACKEND` (`src/app.py` FastAPI + `src/routers/` — the backend the bot calls) | core | HIGH | the "own backend" already exists, separate |
| 4 | R1 current | `A-SEPARATE-PROCESSES` (bot = a polling process; backend = uvicorn FastAPI; an HTTP seam between them) | core | HIGH | the thin/thick split is already a process boundary |
| 5 | R1 current | `A-API-BASE-URL` (`API_BASE_URL = http://localhost:8000` — the bot→backend pointer in config) | core | HIGH | the existing seam config |
| 6 | R1 current | `A-POLLING` (`dp.start_polling` — long-polling, not webhook today) | core | MED | webhook is a later graduation |
| 7 | R1 current | `A-SUBMIT-FLOW` (`src/bot/flows/submit.py` — the proof-submission flow, where the recording arrives) | core | HIGH | the file-handling touch-point |
| 8 | R2 thin-bot | `T-ALREADY-THIN` (the bot owns **no domain logic** — it renders Telegram UI + calls the API; the "thin frontend" principle is **REALIZED**) | umbrella | HIGH | **the inquiry is confirm + complete, not design-from-scratch** |
| 9 | R2 thin-bot | `T-NO-DB-IN-BOT` (the bot does not import the DB/services — it goes through the FastAPI API) | core | HIGH | the clean separation already holds |
| 10 | R2 thin-bot | `T-BOT-JOB` (the bot's remaining job: render keyboards/texts, collect input, call the API, show results) | core | HIGH | what "frontend logic" precisely is here |
| 11 | R3 file-path | `F-VIDEO-NOT-JSON` (the thin-HTTP-forward works for *data*; a **video is not JSON** — files need a different path across the seam) | core | HIGH | **the actual gap** (the rest already works) |
| 12 | R3 file-path | `F-FILE-ID-CAP` (the bot gets a `file_id`; downloading it via the **public** Bot API is capped at 20MB — proof-capture's R8) | core | HIGH | the problem the local server solves |
| 13 | R3 file-path | `F-LOCAL-SERVER-TO-DISK` (the **Local Bot API Server downloads the file to LOCAL DISK**; `getFile` returns a local file *path*, not a 20MB-capped download) | umbrella | HIGH | the mechanism of the fix |
| 14 | R3 file-path | `F-SHARED-VOLUME` (the local-API-server's file directory is **shared with / readable by the backend** — the file is already on our disk) | core | HIGH | how the file reaches the backend without a re-download |
| 15 | R3 file-path | `F-BACKEND-READS-LOCAL` (the backend reads the file from the local path, then stores it — bytea-in-Postgres per proof-capture) | core | HIGH | closes the path into the Proof record |
| 16 | R4 local-API | `I-BASE-URL-SWITCH` (point aiogram's `Bot` at the local server's URL — **identical bot code, only the base URL changes**) | core | HIGH | the one code change |
| 17 | R4 local-API | `I-DOCKER` (run the Local Bot API Server via **Docker** — `aiogram/telegram-bot-api` / `tdlib/telegram-bot-api`) | core | HIGH | the infra unit |
| 18 | R4 local-API | `I-API-ID-HASH` (the local server needs a Telegram **`api_id` + `api_hash`** from my.telegram.org — a real setup step) | sub | HIGH | a concrete prerequisite |
| 19 | R4 local-API | `I-NO-LIMITS` (download/upload up to **2GB**; the 20MB cap is gone — "no limitations from the beginning") | core | HIGH | the user's explicit driver |
| 20 | R4 local-API | `I-LOCAL-MIGRATE-FLAG` (`--local` mode + the file directory; the deployment co-locates the server + the backend) | sub | MED | the local-mode config detail |
| 21 | R5 seam | `S-HTTP-API` (the existing seam — the bot calls FastAPI routers over httpx; **the architecture's spine**) | core | HIGH | already there |
| 22 | R5 seam | `S-FILE-REF-CROSSES` (how a file crosses the seam: the bot passes the **local file path** (or `file_id`) to the backend, which reads the shared disk) | core | HIGH | the file-specific seam extension |
| 23 | R5 seam | `S-AUTH-INTERNAL` (the bot↔backend HTTP should be **internal-only / authenticated** — a bot-shaped client of the API) | sub | MED | securing the seam |
| 24 | R6 control-sec | `C-DATA-ON-OUR-INFRA` (files land on **our local disk**, not Telegram's cloud — the control win) | core | HIGH | the "more control" payoff |
| 25 | R6 control-sec | `C-TOKEN-ISOLATED` (the bot token + the Telegram surface are isolated from the backend domain logic — a smaller attack surface) | core | MED | the "more security" payoff |
| 26 | R6 control-sec | `C-NO-THIRD-PARTY-DEP` (no reliance on Telegram's cloud download path / its limits — fewer external failure modes) | sub | MED | resilience |
| 27 | R7 boundary | `B-CURRENT-SEPARATE-HTTP` (the EXISTING shape: a **separate bot process → FastAPI over HTTP** — this IS the user's "thin bot, forward to backend") | umbrella | HIGH | **the boundary axis — already resolved in code** |
| 28 | R7 boundary | `B-MINI-APP` (a Telegram **Mini App** / web frontend POSTing the recording **directly** to the backend — bypasses the Bot API entirely for uploads) | core | HIGH | the alternative file-upload path (no local server needed for uploads) |
| 29 | R7 boundary | `B-IN-PROCESS` (bot handlers *inside* the backend process, delegating to services) | side | HIGH | **rejected** — the project is already separate-process; this would be a step back |
| 30 | R8 graduation | `G-WEBHOOK` (graduate long-polling → webhook when scaling / latency matters) | sub | MED | a later infra step |
| 31 | R8 graduation | `G-MTPROTO` (the **rejected** alternative — userbot, no bot Start-button UX, spam-ban risk) | side | HIGH | considered + rejected (bot UX matters) |
| 32 | R9 proof | `P-RESOLVES-R8` (this **resolves proof-capture's R8** — the local server removes the getFile cap) | core | HIGH | the concrete cross-inquiry payoff |
| 33 | R9 proof | `P-LENGTH-CAP-UNNEEDED` (the **recording-length cap** proof-capture proposed becomes **unnecessary** — no 20MB limit) | core | HIGH | the direct consequence |

---

## State Summary

- **Territory echo:** the Telegram bot application architecture — the (already-existing) current shape, the thin-bot principle, the file-handling gap, the Local Bot API Server infra, the bot↔backend seam, control/security, the boundary-shape options, graduations, the proof-capture connection.
- **Purpose echo:** a refined bot↔backend architecture principle serving control / security / no-limitations / separation-of-concerns / future-proofing.

**Coverage map (per region · aggregate relevance):**
- R1 current — confirmed · core + umbrella (**the architecture is ALREADY thin-bot → httpx → FastAPI**)
- R2 thin-bot — confirmed · umbrella (**the principle is realized, not to-be-built**)
- R3 file-path — confirmed · core-dominant (**the only real gap**)
- R4 local-API — confirmed · core (the base-URL switch + Docker + api_id/hash)
- R5 seam — confirmed · core (HTTP API + the file-reference extension)
- R6 control-sec — confirmed · core (data on our infra + isolated token)
- R7 boundary — confirmed · umbrella (**already separate-process-HTTP**; the Mini App is the upload alternative)
- R8 graduation — confirmed · sub + side (webhook; MTProto rejected)
- R9 proof — confirmed · core (resolves R8; the length-cap becomes unnecessary)

**Confirmed out-of-scope (relevant-but-bounded-out):** the backend domain logic (the clarifier, verification, money loop — the bot forwards to it); the proof-storage design (the Proof model / bytea / retention — the prior inquiry); re-litigating the Local-Bot-API-Server choice (the user chose it); re-deciding the launch stance.

**Concept-names list:** 33 items — 8 current-architecture (anchors), 3 thin-bot, 5 file-path, 5 local-API, 3 seam, 3 control-security, 3 boundary, 2 graduation, 2 proof.

**Recency distribution:** the R1 anchors are grounded in existing code (no per-item mtime captured this pass) → `{source: none, value: null}` for all 33 (possibility-mode design elements + verified-anchors). `{all-regions: {no-mtime-count: 33, total-items: 33}}`.

**Frontier flags (the design pivots for sensemaking):**
- **The principle is already realized** (`A-API-CLIENT` + `T-ALREADY-THIN` + `B-CURRENT-SEPARATE-HTTP`) — the bot is *already* a thin aiogram process forwarding to FastAPI over HTTP. The inquiry is **confirm the architecture + close the one gap (files)**, not design-from-scratch. Sensemaking must reframe around this.
- **The only gap is the file path** (`F-VIDEO-NOT-JSON` → `F-LOCAL-SERVER-TO-DISK` → `F-SHARED-VOLUME` → `F-BACKEND-READS-LOCAL`) — JSON forwards already work; a video needs the local server to land the bytes on our disk for the backend to read.
- **The Local Bot API Server slots in via the base-URL switch** (`I-BASE-URL-SWITCH`, identical code) — the minimal, low-risk change that removes the cap.
- **The boundary-shape axis is effectively settled** (`B-CURRENT-SEPARATE-HTTP`) — the project is already separate-process-HTTP; the live sub-choice is only **for the recording upload**: the local Bot API server (file via Telegram → local disk) vs a **Mini App direct POST** (`B-MINI-APP`, bypasses the Bot API). Both achieve "no limits"; they differ in path + UX.
- **Resolves proof-capture's R8** (`P-RESOLVES-R8` + `P-LENGTH-CAP-UNNEEDED`) — the local server removes the getFile cap, so the recording-length cap that finding proposed is no longer needed.
- **Control/security is real but needs the seam secured** (`C-DATA-ON-OUR-INFRA` + `S-AUTH-INTERNAL`) — files on our disk + an isolated token, *if* the bot↔backend HTTP is internal/authed.

**Workspace-populated status:** `{populated: true, populated-at: 2026-06-18_12-5x, extent: 33 design elements across 9 regions, all tagged}`.

---

## Telemetry

- Mode: `possibility` (codebase-grounded) · entry: `signal-first` · sub-phase fired: no
- Cycles: 9 (one per region) · items enumerated: 33 · tagged — core 22, sub 6, side 3, umbrella 2 (+ the umbrella overlaps)
- Convergence: territory swept at design-element granularity; the current-architecture anchors verified in code; no item filtered at uncertain-relevance; rejections: none at HIGH-confidence
- Workspace-overload trigger: not fired
- Failure modes checked: Missed-relevance · Surfaced-irrelevance · Over-coverage · Territory-mis-binding · Workspace-overload · Artifact-under-specification · Workspace-artifact-desync · Recency-Equates-Idleness · Recency-Bias-Filter — none fired
- `items_with_mtime`: 0 · `items_without_mtime`: 33
- **Self-assessment verdict: PROCEED**

## Frontier (open for downstream)

- **The reframe:** the thin-bot-forwards-to-backend architecture **already exists** (aiogram → httpx `ApiClient` → FastAPI, separate processes) — the inquiry confirms it + closes the **file-path** gap, rather than designing it.
- **The file path** (video → local Bot API server → local disk → backend reads → bytea-in-Postgres) — the load-bearing mechanism; resolves proof-capture's R8.
- **The local Bot API server** (base-URL switch, Docker, api_id/hash, the shared file volume) — the one infra addition.
- **The upload-path sub-choice** (local Bot API server vs a Mini App direct POST) — both remove limits; differ in path + UX; the live decision.
- **Securing the seam** (the bot↔backend HTTP internal/authed) — the precondition for the control/security payoff to be real.
- The anchors to verify deeper (sensemaking): the exact aiogram base-URL/session API; whether the bot + backend deploy co-located (for the shared file volume); the `submit.py` current flow.
