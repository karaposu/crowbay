# Branch: Telegram Bot Application Architecture

## Source Input

The user's raw request, preserved verbatim (also in `articulate_simple.md`'s `## User Input`):

```text
How to Bypass the Limit. If your application depends on reliably receiving large video recordings, you have two primary workarounds to prevent these files from being dropped. 1. Run a Local Telegram Bot API Server (Recommended) — Telegram provides an open-source version of the Bot API server that you can host on your own infrastructure. Increased Limits: running a local server completely removes the 20MB restriction (download 2GB, upload 2GB). Local Network Speed: files are transferred directly to your local server. Setup: via Docker or compile from the Telegram Bot API GitHub repo; change your bot library's base URL from https://telegram.org to your local server's URL. 2. Use a Telegram Client Framework (MTProto) — log in with a standard Telegram account (userbot) instead of a bot token; download up to 2GB (4GB with Premium); Telethon/Pyrogram/GramJS. [research excerpt: the local Bot API server acts as a middleware proxy between Telegram's main servers and your backend — user sends video → Telegram pushes it to your local Bot API server → it saves to your disk → notifies your backend via webhook/polling → getFile points to the local file path; identical bot code, only the base URL changes. MTProto is different: bypasses the Bot API entirely, logs in as a user account, streams files into memory, no separate server, but users must DM a user account (not a bot Start button) and Telegram is strict about userbot spam.]

based on this Local Bot API Server doesnt have limitations. and this is what i wanted from the very begining to not have limiattions.

lets dive deep and better refine our understanding of telegram bot application. tg bot part should be just a frontend logic and everything else should be forwarding to our own backend. this allows us have more control and security.
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** Item A — "Refine the Telegram bot application architecture (thin bot + forward-to-backend + Local Bot API Server, for control + security)"
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Item A (literal-statement):** "Based on the research that a Local Bot API Server removes the file-size limitations (which is what I wanted from the beginning), let's dive deep and refine our understanding of the Telegram bot application: the bot part should be just frontend logic, and everything else should forward to our own backend — this gives us more control and security."

**What KIND of ask this is (MQ1, verdict-axis — preserved as ambiguities):**
- `deliverable kind`: **articulate/establish the architecture principle** (bot = thin-frontend; forward-everything-to-backend; Local-Bot-API-Server) **vs** **decide the open sub-questions** (Local Bot API Server vs MTProto; webhook vs long-polling; *where* the frontend/backend boundary sits; how it retrofits the existing bot) **vs** **a build/migration plan** **vs** **a control/security rationale**.
- `"telegram bot application architecture" scope`: the **file-handling** (the local server removing the 20MB cap) **vs** the **thin-bot principle** (bot = frontend; everything forwards) **vs** the **infra** (the Local Bot API Server, Docker, the base-URL change) **vs** the **control/security posture** **vs** all.

**What action-endpoint is plausible (MQ3, intent-axis WHAT — preserved as ambiguities):**
- an **architecture-principle articulation** **vs** an **infra decision** (Local Bot API Server vs MTProto) **vs** a **build/migration plan** **vs** a **control/security-rationale map**;
- `which part`: the **file-handling** **vs** the **thin-bot principle** **vs** the **infra** **vs** the **security posture**;
- `what "thin frontend, everything forwards to backend" precisely means` (**load-bearing sub-ambiguity**): the **bot as a separate thin process** relaying Telegram updates to the FastAPI backend (a webhook/relay seam) **vs** the **bot library in-process** with handlers that immediately delegate to services (thin handlers, one process) **vs** a **Mini App / web frontend** POSTing to the backend (a different "frontend" entirely) — materially different architectures.

## Goal

**Deliverable shape (Deconstruct):** a **refined architecture understanding/principle of the Telegram bot application** — an **architecture principle** (bot = thin frontend; everything forwards to our backend), the **frontend/backend boundary** (the seam's shape), the **Local-Bot-API-Server infra decision** (self-hosted, no limits; the base-URL change; webhook vs polling; Docker), the **file/update flow** (user → Telegram → local API server → our backend), and the **control/security rationale**. Bounds: the Telegram-surface ↔ backend *architecture*; **serves** the whole project (every bot interaction — the clarifier, proof-upload, payments-UX); **resolves** the proof-capture finding's **R8** (the `getFile` ~20MB cap) via the local server; **excludes** the backend domain logic, the proof-storage design, and re-litigating the chosen transport.

**What motivations a good answer might serve (MultiDepth WHY-axis — preserved as ambiguities):**
- `control` — owning the pipeline: with the Local Bot API Server, files + updates flow through *our* infrastructure (not Telegram's cloud), so we control the data and the processing.
- `security` — the data (recordings, user data) lands on *our* infra rather than a third party's; the Telegram surface (the bot token) is isolated from the backend's domain logic, shrinking the attack surface.
- `no-limitations` — the explicit driver: remove the 20MB cap (and other Bot-API limits) *from the very beginning* (the recording-length cap the proof-capture inquiry proposed becomes unnecessary).
- `separation-of-concerns / maintainability` — a thin bot keeps the Telegram-specific code isolated; the backend stays framework-agnostic (the same backend can serve a web/Mini-App client — echoing the "bot + web clients" pattern).
- `future-proofing` — a clean bot↔backend seam lets the surface evolve (Mini App, web, other messengers) without rewriting the backend.

**Context a good answer needs (MQ2, context-need — preserved as ambiguities):**
- `verdict`: the existing **bot** (`src/bot/` — the Telegram surface running the clarifier flow + handlers; which framework?); the **backend** (FastAPI + SQLAlchemy services + routers); the **proof-capture finding** (`devdocs/inquiries/2026-06-17_09-26__proof-capture-storage/`) whose **R8 (`getFile` ~20MB cap)** this resolves; the **rail finding's "bot + web clients"** + the operator-runbook; the settled frame.
- `kinds`: whether the deliverable is a written architecture principle/spec, a resolved decision-set (local-API vs MTProto; webhook vs polling), or an architecture diagram + the thin/thick boundary + a migration.
- `stance`: the transport — the **Local Bot API Server** (the user's chosen direction: self-hosted, no limits, identical bot code) vs the **public Bot API** (capped) vs **MTProto** (userbot, no server, but user-account constraints); and the **thin-bot** principle (the surface owns no domain logic).

**Negative spec — what would explicitly fail (MQ4, boundary-axis):**
- the **backend DOMAIN logic** (the clarifier, the verification, the money loop) — the bot *forwards* to it, it does not *own* it; this inquiry is the bot↔backend *architecture*, not the domain logic;
- the **proof-storage design** (the prior proof-capture inquiry — the Proof model / bytea / retention) — this inquiry resolves only the *transport* (the getFile cap via the local server), not the storage;
- **re-litigating** the Local-Bot-API-Server choice as undecided — the user has *chosen* it; the articulation positions MTProto as the considered-and-rejected alternative, not an open contest;
- **re-deciding** the launch stance / the settled frame.

## Considered Articulations

The downstream pipeline operates over this set, not over one chosen reading.

- **Item A — "Refine the Telegram bot application architecture":**
  1. **Architecture-principle articulation (literal):** establish the principle — the Telegram bot is thin frontend logic; everything forwards to our own backend; the Local Bot API Server removes file limits — and what that buys (control + security).
  2. **Frontend/backend-boundary decision:** define precisely *where* "bot frontend" ends and "our backend" begins (a thin relay process forwarding updates · in-process thin handlers delegating to services · a Mini App POSTing to the backend) — the seam's shape is the deliverable.
  3. **Infra decision (Local Bot API Server vs MTProto):** justify the transport — the Local Bot API Server (self-hosted, no limits, identical bot code, bot UX preserved) over MTProto (userbot, no server, but user-account/spam constraints), and the webhook-vs-polling + Docker setup.
  4. **Control/security-rationale map:** articulate WHY thin-bot + own-backend + local-API yields control + security (data on our infra, isolated surface, smaller attack surface, no third-party limits).
  5. **Build/migration plan:** stand up the Local Bot API Server (Docker), point the bot's base URL at it, refactor the existing bot toward thin-frontend-forwards-to-backend — interfaces + dependency order.
  6. **Minimal-throwaway:** state the leanest version (run the Local Bot API Server, point the bot at it, keep handlers thin/delegating to backend services) and name precisely when the architecture needs more (MTProto, scaling, a separate relay process).

## Scope Check

**Question covers goal.** The question (refine the Telegram bot application architecture — thin bot + forward-to-backend + the Local Bot API Server, for control + security) maps onto the deliverable bounds (a refined bot↔backend architecture principle + the boundary + the infra + the rationale, serving the whole project, resolving proof-capture's R8).

**Specific-vs-pattern check:** the input is prompted by a *specific* issue (the proof-capture getFile cap) but explicitly asks for the *broader pattern* ("refine our understanding of telegram bot application [architecture]" as a general principle). Read as the **broader architecture principle**, with the proof-capture getFile-cap resolution as one concrete instance the principle settles — not scoped to only the file-handling.

**Two open axes preserved (not resolved here):**
- **deliverable-shape** — principle-articulation vs boundary-decision vs infra-decision vs control/security-rationale vs migration-plan vs minimal-throwaway;
- **the frontend/backend boundary sub-decision** — a thin relay *process* forwarding updates to the backend vs in-process thin *handlers* delegating to services vs a *Mini App* POSTing to the backend (which "frontend" and what seam-shape).
