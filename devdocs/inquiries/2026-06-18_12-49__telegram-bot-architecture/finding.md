---
status: active
model: claude-opus-4-8[1m]
effort: high
---
# Finding: Telegram Bot Application Architecture

## Question

Crowdjump is a Telegram-based marketplace where task posters (**Launchers**) pay verified humans (**Jumpers**) in crypto, with completion proven by a **screen recording**. The user asked to "dive deep and refine our understanding of the Telegram bot application" around a clear principle: **the bot should be just frontend logic, and everything else should forward to our own backend — for more control and security.** It came out of a concrete problem from a prior inquiry: Telegram's public Bot API caps a bot's file download at ~20MB, which would drop large recordings. The user found the fix — **self-host a Local Bot API Server** (which raises the limit to ~2GB) — and wants "no limitations from the very beginning."

The goal: a refined bot↔backend architecture principle (the boundary, the infra, the file flow, the control/security rationale) serving control, security, no-limitations, separation-of-concerns, and future-proofing — and resolving the prior inquiry's file-cap open item.

## Finding Summary

- **The headline, discovered in the code:** the architecture the user describes **already exists, as an explicit documented invariant.** The bot is a **pure API client** — its own source says so (`main.py`: *"The bot is a pure API client; it opens no database sessions and owns no business rules"*; `api_client.py`: *"the bot owns zero business logic: every rule lives behind these calls"*). It's a separate aiogram process talking to the FastAPI backend over an HTTP seam **already secured** by a shared-secret trust bridge (`BOT_BRIDGE_SECRET`). So the user's instinct is right *and already implemented* — this inquiry **confirms the architecture, it doesn't design it.**

- **The "no limitations" goal is a planned "Stage B" the code anticipates.** The file cap is a config knob (`TG_FILE_LIMIT_MB`, commented *"raise after self-hosting"*) and the proof-submission flow notes *"Stage B (self-hosted Bot API server) only changes `TG_FILE_LIMIT_MB`."* Activating it is **three small moves**: self-host the Local Bot API Server (a Docker image + a Telegram `api_id`/`api_hash`), point aiogram's base URL at it (a config change — **identical handler code**), and raise the cap.

- **The reframe: the Local Bot API Server is our self-hosted Telegram gateway** — the single integration point for **Telegram I/O** (incoming messages + files, outgoing bot messages). It removes the file limits *and* lets files land on **our** infrastructure instead of Telegram's cloud (the control/security win). **One correction the critique forced:** the gateway is for *Telegram* I/O only — **not** the rail's crypto sends (settlement refunds, withdrawals), which are TON-chain transactions on a different rail; conflating them inflates the gateway's scope falsely.

- **The one genuinely new build is the file path.** When a recording arrives, the gateway downloads it to its own disk; the cleanest design **co-locates the gateway and the backend on a shared volume**, so the bot forwards the backend a file **reference** (a path) over the existing HTTP seam and the **backend reads the bytes directly** — a **control-plane/data-plane split** where the bot relays the *event* ("a file arrived for jump X") and never touches the bytes. The backend stores them as `bytea`-in-Postgres (per the proof-capture finding) and flips the Jump to `submitted`. (If co-location isn't possible, the fallback is the bot streaming the bytes — a known relaxation of the byte-free invariant, worse for big files.)

- **This resolves the prior inquiry's open item.** With the gateway live, the ~20MB cap is gone, so the **recording-length cap** the proof-capture finding proposed as a mitigation becomes **unnecessary** (`TG_FILE_LIMIT_MB` becomes a high sanity ceiling).

- **The deeper payoff is already banked: the backend is client-agnostic.** Because the bot is *one* frontend behind a REST API, a **Mini App or web client** could be added later with no rewrite of the domain rules — that's the future-proofing the thin-bot principle buys. (Caveat: each new frontend needs its **own auth adapter** — the bot uses the secret bridge; a Mini App would use Telegram `initData` validation — so it's domain-reuse, not zero new code.)

- **The honest caveats:** the gateway is a **single point of failure for the entire Telegram surface** (if it's down, the bot can't send or receive anything) — at launch, a single instance with auto-restart + monitoring is proportionate, with HA as a scaling step; and its file directory is **ephemeral staging** that must self-clean (delete after the backend ingests, plus a sweep for orphans) so it can't fill and crash.

## Finding

### What the inquiry found first: the architecture is already correct

The most important result is a discovery, not a design. The codebase *already implements* the architecture the user wants, and documents it as an invariant. The bot (`src/bot/`) is built with aiogram and runs as a **separate process** (`dp.start_polling`) whose only way to do anything is an HTTP client (`src/bot/api_client.py`) pointed at the FastAPI backend (`API_BASE_URL`). The bot opens no database session and contains no business rules — it renders Telegram UI, collects input, and calls the API. The seam between them is authenticated by a shared secret (`BOT_BRIDGE_SECRET`, the `/auth/telegram` trust bridge).

So "the bot is thin frontend; everything forwards to our backend" is not a thing to build — it's the project's documented design invariant. This reframes the whole inquiry from *design* to **confirm + activate**, and it dissolves the riskiest possible reading ("redesign the bot"). (This is a "the status quo is actually correct" finding, so it was tested against the obvious bias: the confirmation rests on *positive evidence* — the bot structurally *cannot* reach the database, because it holds no session — not on "it exists, so defend it.")

### Activating "Stage B": the self-hosted Telegram gateway

The user's "no limitations from the beginning" maps to a transition the code already anticipates. Telegram's public Bot API caps a bot's file *download* at ~20MB; the project even named the fix in advance — the file cap is a config knob marked *"raise after self-hosting,"* and the submit flow says *"Stage B (self-hosted Bot API server) only changes `TG_FILE_LIMIT_MB`."*

Activating Stage B is three small moves over the already-correct architecture:

1. **Self-host the Local Bot API Server** (Telegram's open-source `tdlib/telegram-bot-api`, via Docker) with a Telegram `api_id`/`api_hash`, in local mode with a file directory, on the internal network.
2. **Point aiogram's base URL at it** (a session config — `TelegramAPIServer.from_base(...)`), config-driven so dev can still use the public API. **No handler code changes** — only the base URL, which preserves the pure-API-client invariant.
3. **Raise `TG_FILE_LIMIT_MB`** to a high sanity ceiling once the server is live.

The useful reframe is that this server is **our self-hosted Telegram gateway** — the single integration point for *Telegram* I/O (incoming messages and files, outgoing bot messages and notifications). It removes the caps and, crucially, keeps the file-download path on *our* infrastructure rather than Telegram's cloud — the control and security the user asked for.

The critique caught one over-reach worth stating plainly: the gateway is for **Telegram** I/O only. It does **not** carry the rail's crypto sends (settlement refunds, withdrawals) — those are TON-chain transactions on a different rail, with nothing to do with the Telegram Bot API. (A pay-to-@username flow might touch Telegram's wallet, but the crypto *send* itself is TON.) Scoping the gateway to Telegram messages + files keeps the architecture honest.

### The one new build: the file path (a control-plane/data-plane split)

Everything except files already works as thin-bot-forwards-to-backend, because the existing forwards are JSON over HTTP. A video is not JSON, so it needs its own path — and that path is the only genuinely new code.

The clean design is a **control-plane / data-plane split**:

- **Control plane (the bot):** when a recording arrives, the bot relays the *event* — "a file arrived for jump X, here is its reference" — to the backend over the existing authed HTTP seam. The bot **never touches the file bytes**, which keeps it a true pure API client even for large media.
- **Data plane (the file):** the gateway has already written the recording to its file directory. If the gateway and the backend are **co-located on a shared volume**, the backend reads the bytes **directly** from that path — no re-streaming gigabytes through the bot or over HTTP — and stores them as `bytea`-in-Postgres (per the proof-capture finding), then flips the Jump to `submitted` and enables proof uploads.

If co-location isn't available, the fallback is the bot streaming the bytes to a backend ingest endpoint — workable, but it relaxes the byte-free invariant and is worse for big files. So **co-location is the default**, and the fallback is a documented exception.

The gateway's file directory is **ephemeral staging**, distinct from the durable `bytea` copy: the backend deletes the staging file right after a successful ingest, doesn't delete on a failed ingest (retry instead), and a periodic sweep clears any orphans — so the staging directory can't fill and crash the gateway.

### What this resolves, and the future it opens

Activating the gateway **resolves the proof-capture inquiry's open file-cap item**: with the ~20MB cap gone, the **recording-length cap** that finding proposed as a mitigation is no longer needed — `TG_FILE_LIMIT_MB` simply becomes a high sanity ceiling.

And the architecture's deeper payoff is already banked. Because the backend is **client-agnostic** — the bot is just one frontend behind a REST API — a **Mini App or web client** could be added later with no rewrite of the domain rules. That is the future-proofing the thin-bot principle buys. The one honest caveat: each new frontend needs its **own auth adapter** (the bot uses the secret bridge; a Mini App would validate Telegram `initData`), so it's domain-reuse, not zero new code. The Mini App is also a way to *remove* the gateway from the upload path entirely (a direct browser upload to the backend), which is worth keeping in mind if the gateway's operational cost ever bites.

### The operational reality

The gateway is **one new operational surface**, and honestly a real availability dependency: it is a **single point of failure for the entire Telegram surface** — if it's down, the bot can neither receive nor send anything, not just files. At launch (low volume) a single instance with an auto-restart policy and a healthcheck is proportionate; high-availability is the scaling graduation.

### The buildable pieces

Six pieces, of which two carry the work (the gateway and the file path) and the rest are config + a doc, because the architecture already exists: the **Local Bot API Server** (the gateway), the **base-URL switch**, the **cap change**, the **file path** (the one new build), the **co-located deployment**, and **confirm + document** the invariant. The companion route-map (`routelister.md`, in this inquiry's folder) lists these plus the sharpening routes as 10 typed onward routes.

## Next Actions

### MUST

- **What:** Stand up the Local Bot API Server (the self-hosted Telegram gateway) — `tdlib/telegram-bot-api` via Docker, with a Telegram `api_id`/`api_hash`, local mode + a file directory, on the internal network. Scope it to **Telegram I/O only** (messages + files), not the rail's crypto sends.
  - **Who:** infra/backend (a Docker service).
  - **Gate:** condition-bound — the substrate the file path needs.
  - **Why:** removes the file caps ("no limitations") and keeps files on our infrastructure (control/security).

- **What:** Co-locate the gateway + backend on a shared volume, and point aiogram's base URL at the gateway (config-driven `TELEGRAM_API_BASE`) — with **no handler code changes**.
  - **Who:** backend (deployment + a config + the session wiring in `main.py`).
  - **Gate:** condition-bound — the byte-free file path's precondition; co-location is the default.
  - **Why:** lets the backend read files from disk (the byte-free split) and activates the gateway with the invariant intact.

- **What:** Build the file path — the bot forwards a file **reference** to a backend ingest endpoint; the backend reads the bytes from the shared dir, stores them as `bytea`-in-Postgres, flips the Jump to `submitted`, enables `PROOF_UPLOAD_ENABLED`; raise `TG_FILE_LIMIT_MB` to a sanity ceiling. (Fallback: the bot streams bytes if not co-located.)
  - **Who:** backend (the submit-handler reference-forward + the ingest+read+store+flip endpoint).
  - **Gate:** condition-bound — after the gateway + shared volume exist.
  - **Why:** the one new build; closes the proof-upload gap and resolves the proof-capture file-cap item (the length-cap becomes unnecessary).

- **What:** Run the verify-the-invariant audit — confirm no bot flow opens a DB session, reaches a service directly, or handles file bytes inline (the file path must keep the bot byte-free).
  - **Who:** a quick code audit (grep the flows).
  - **Gate:** condition-bound — before relying on "the architecture is already correct."
  - **Why:** makes "confirm" *validated*, not just trusted from the docstrings (the invariant is structurally enforced — the bot has no DB session — but the audit makes it certain).

### COULD

- **What:** Confirm + document the architecture as the invariant — the pure-API-client bot, the Stage-A→B transition, the **client-agnostic backend** principle, and the **corrected gateway scope** (Telegram I/O, not the rail's TON sends). Update `tg_bot_bom.md`.
  - **Who:** a doc update.
  - **Gate:** condition-bound — alongside the activation.
  - **Why:** records the invariant + the corrected scope so future work doesn't re-derive or re-conflate it.

- **What:** Set the gateway operational posture — a single instance + an auto-restart policy + a healthcheck + monitoring at launch; and the staging-dir cleanup (delete-after-ingest + a sweep for orphans).
  - **Who:** infra/backend.
  - **Gate:** condition-bound — before real traffic.
  - **Why:** the gateway is a SPOF for the whole Telegram surface, and its staging dir must self-clean so it can't fill.

### DEFERRED

- **What:** A Telegram Mini App (or web) frontend, with its own auth adapter (`initData` validation), uploading directly to the backend.
  - **Gate:** observable — revive if the gateway's availability/operational cost bites, or a richer web upload UX is wanted (the Mini App removes the gateway from the upload path).
  - **Why (if revived):** a drop-in additional frontend the client-agnostic backend already supports, and a way to de-risk the gateway dependency for uploads.

## Reasoning

The headline architecture — confirm the (code-verified) pure-API-client architecture and activate the Local Bot API Server as the self-hosted Telegram gateway — survived critique as the grounded core, and three independent generative lines converging on the gateway reframe (the API-gateway/reverse-proxy pattern, "our private Telegram gateway," and "all Telegram I/O behind one server") plus an independent inversion+constraint reaching the control-plane/data-plane split is the main reason confidence is high. The critique's defense was decisive: strip away the one over-reach and the caveats, and the core stands — confirm the architecture, activate the gateway (Docker + base-URL + the file-path endpoint), the bot relays events while the backend reads files from the shared dir → `bytea`. It is grounded in the code and a low-risk activation, not a rewrite.

**What was rejected, and why:**

- **Designing the bot architecture from scratch** was killed by the code: the bot is already a pure API client (it has no database session; its only path to anything is the HTTP client). There is nothing to design — only to confirm and activate.

- **MTProto (a userbot)** was rejected: it would lose the bot's Start-button UX and carries spam-ban risk for automated user accounts. The Local Bot API Server keeps the bot identity and the existing flow with identical code.

- **The bot streaming file bytes to the backend as the *primary* path** was rejected: it would violate the pure-API-client invariant (the bot handling bytes) and re-stream gigabytes. The shared-volume read (the backend reads the gateway's disk) keeps the bot byte-free; streaming is the no-co-location fallback only.

- **The bot owning domain logic** was rejected (it never has): the backend owns the rules; the bot forwards.

**The correction the critique forced** is the most important reasoning to carry: the innovation's gateway reframe over-reached by claiming the gateway also serves "the rail's sends." Those are TON-chain crypto transactions on a different rail — not Telegram I/O — so the gateway has no role there. The gateway's scope is Telegram messages + files; correcting this keeps the architecture's boundaries accurate. The other movements are caveats, not corrections: co-location is the default (the fallback relaxes the byte-free invariant); "confirm" gets a verify step; a Mini App needs its own auth adapter; the gateway is a SPOF for the whole Telegram surface; the staging dir must self-clean.

## Open Questions

### Monitoring
- **The gateway availability budget** — how much downtime of the whole Telegram surface is acceptable, and when high-availability (multiple gateway instances) becomes necessary. Observable once real traffic flows; at launch a single instance + auto-restart is the posture.

### Refinement Triggers
- **The Mini App alternative re-opens** if the gateway's availability or operational cost bites — a direct browser upload to the backend removes the gateway from the upload path.
- **The `TG_FILE_LIMIT_MB` sanity ceiling** — a high value (e.g. 500MB) is kept rather than truly unlimited to bound abuse/disk; revisit if recordings legitimately exceed it.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
[Research the user supplied:] Run a Local Telegram Bot API Server (Recommended) — host the open-source Bot API server on your own infra; it removes the 20MB restriction (download 2GB, upload 2GB); change your bot library's base URL from telegram.org to your local server. The local server acts as a middleware proxy: user sends video → Telegram pushes it to your local Bot API server → it saves to your disk → notifies your backend → getFile points to the local file path; identical bot code, only the base URL changes. (MTProto is the other option but logs in as a user account, no bot Start button, spam-ban risk.)

based on this Local Bot API Server doesnt have limitations. and this is what i wanted from the very begining to not have limiattions.

lets dive deep and better refine our understanding of telegram bot application. tg bot part should be just a frontend logic and everything else should be forwarding to our own backend. this allows us have more control and security.
```

</details>
