# Concept-Map Index — Telegram Bot Application Architecture

> Persistent identity-set for this inquiry's onward route-field (routelister-owned; the `_route.md` state file).
> Records ONLY the within-concept concept-map — identities + their own depth/individuation/timestamps.
> No process/control-flow state. Load → integrate → persist across runs.
> Goal: a refined bot↔backend architecture principle (thin bot + forward-to-backend + the Local Bot API Server /
> self-hosted Telegram gateway, no file limits) — resolving proof-capture's R8.

## Identity-Set

| Identity | engagement-type | own-depth | depth-signal | first-seen | last-touched |
|---|---|---|---|---|---|
| R1 · the Local Bot API Server (self-hosted Telegram gateway) | DEVELOP | not drilled | Docker `tdlib/telegram-bot-api` + api_id/hash + `--local` + a file dir; internal network; **scope = Telegram I/O ONLY, NOT the rail's TON sends** (critique E1) | 2026-06-18_13-09 | 2026-06-18_13-09 |
| R2 · the aiogram base-URL switch | DEEPEN | not drilled | `TelegramAPIServer.from_base` via the session; config-driven `TELEGRAM_API_BASE`; **identical handler code** (the invariant) | 2026-06-18_13-09 | 2026-06-18_13-09 |
| R3 · the file-cap change | DEEPEN | not drilled | raise `TG_FILE_LIMIT_MB` to a high sanity ceiling / relax `submit.py FILE_TOO_BIG`; **resolves proof-capture's R8** (length-cap unnecessary) | 2026-06-18_13-09 | 2026-06-18_13-09 |
| R4 · the file path (submit → backend ingest → bytea) | DEVELOP | not drilled | THE one new build; the **control/data-plane split** (bot relays the EVENT/reference, backend reads bytes); rests on R5; bot-streams fallback if not co-located | 2026-06-18_13-09 | 2026-06-18_13-09 |
| R5 · the co-located deployment + shared volume | DEVELOP | not drilled | the gateway file dir = a shared volume mounted into the backend; co-location is the DEFAULT (the byte-free path precondition) | 2026-06-18_13-09 | 2026-06-18_13-09 |
| R6 · confirm + document the invariant + the gateway scope | CONSOLIDATE | not drilled | the architecture is DONE (E3); document the pure-API-client invariant + the Stage-A→B transition + the client-agnostic backend + the corrected gateway scope; update tg_bot_bom.md | 2026-06-18_13-09 | 2026-06-18_13-09 |
| R7 · verify-the-invariant audit | TEST | not drilled | confirm no flow bypasses the api_client / touches bytes (the bot has no DB session — structurally enforced; the audit makes "confirm" validated not trusted) | 2026-06-18_13-09 | 2026-06-18_13-09 |
| R8 · the gateway-SPOF / availability posture | REFINE | not drilled | a SPOF for the WHOLE Telegram surface (in+out); single+auto-restart at launch, HA at scale; the Mini App (R10) can remove the gateway from uploads | 2026-06-18_13-09 | 2026-06-18_13-09 |
| R9 · the staging-dir cleanup robustness | REFINE | not drilled | delete-after-ingest + a sweep for orphans (protect the SPOF disk); distinct from proof-capture's durable-copy retention | 2026-06-18_13-09 | 2026-06-18_13-09 |
| R10 · the Mini-App alternative frontend (+ auth adapter) | PURSUE-SEED | not drilled | deferred; a drop-in frontend (domain-agnostic) but needs its OWN auth adapter (initData, not the bot bridge); de-risks the gateway SPOF for uploads; revival = if the SPOF/ops cost bites | 2026-06-18_13-09 | 2026-06-18_13-09 |

## Individuation History

- **2026-06-18_13-09 (fresh):** 10 identities individuated from the inquiry artifacts.
  - **Folds:** the critique's E1 scope-correction (gateway = Telegram I/O, NOT the rail's TON sends) → into R1's guidance + R6 (document the correct scope), not a standalone route.
  - **Splits held (lean-to-split):** R7 (verify-the-invariant audit) kept split from R6 (confirm/document) — the audit is an epistemic TEST distinct from the documentation. R4 (file path) / R5 (co-location) flagged uncertain (R5 decides R4's ingest shape).
  - **Routed to Excluded:** the backend domain logic; the proof-storage design; the verification component; the rail's TON crypto sends (the E1 correction); MTProto; re-deciding the transport.

## Invocation Log

- **2026-06-18_13-09** · mode: root / project-space (breadth) · entry: fresh · 10 identities (teleological 6 / epistemic 4) · high-priority 5 · 0 stale · 1 uncertain-individuation (R4/R5) · verdict: PROCEED.
