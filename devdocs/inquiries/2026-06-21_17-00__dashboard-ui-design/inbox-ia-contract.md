# Inbox IA contract — the triage-index / typed-detail boundary (R2, sharpened)

> The durable form of route **R2** (epistemic / REFINE) from `routelister.md`. It sharpens the load-bearing Inbox boundary stated in `finding.md` §2b into a precise, buildable contract, grounded in the **real** worklist row schemas (`src/schemas/admin.py`). Pinned as a CI invariant by `src/tests/test_inbox_triage_contract.py`.

## The boundary in one sentence

The Inbox is a **triage-only unified INDEX** — one oldest-first list the operator scans to answer *"what needs me?"* — **client-composed** over the three typed `/admin/worklist/*` fetches; the moment you open a row you are in that lane's **typed detail pane**, where the real affordances and actions live. The merge is a **view** concern, **never a new merged endpoint**.

## Why this exact boundary (the two failures it avoids)

A plain build gets the Inbox wrong in two opposite ways:

1. **N bespoke pages** — a separate Verdicts page, Extractions page, Releases page, each its own screen. The operator has no single "what needs me?" surface and tab-hops to find the oldest waiting item.
2. **A merged-queue endpoint** — a new `GET /admin/worklist` that unions the three feeds server-side. This resurrects exactly the coupling the structural-surface finding (`devdocs/inquiries/2026-06-21_11-49__admin-dashboard-structural-surface/finding.md`) rejected: a heterogeneous union type, a combined query, and the loss of each lane's typed shape.

The boundary threads between them: **unify the INDEX (client-side, triage-only), keep the DETAIL typed (per-lane).**

## The triage projection (grounded in the real schemas)

The client fetches each typed endpoint and projects every row to one common **triage shape** — `{ kind, ref, subject, summary, parked_at }`. The projection is the whole trick: the typed rows have *different field names* for the same triage roles, so the index normalizes them.

| Lane — typed endpoint (row schema) | `kind` | `subject` ← | `parked_at` (age) ← | `ref` (deep-link) ← |
|---|---|---|---|---|
| `/admin/worklist/verdicts` (`VerdictQueueRow`) | `"verdict"` | `task_desc` | **`submitted_at`** | `jump_id` → `/inbox/verdicts/{jump_id}` |
| `/admin/worklist/releases` (`ReleaseQueueRow`) | `"release"` | `task_desc` | **`verified_at`** | `jump_id` → `/inbox/releases/{jump_id}` |
| `/admin/worklist/extractions` (`ExtractionQueueRow`) | `"extraction"` | `email` (or `telegram_handle`) | **`earliest_uploaded_at`** | `user_id` → `/inbox/extractions/{user_id}` |
| *(forward)* `/admin/worklist/disputes` | `"dispute"` | task/parties | `opened_at` | `dispute_id` → `/inbox/disputes/{id}` |

- **`summary`** is a one-line derived string for the row (e.g. verdict → `"{task_desc} · earn {you_earn}"`; release → `"release {you_earn} to jumper #{jumper_id}"`; extraction → `"{pending_proofs} proof(s) to extract"`). Derived in the client from the typed fields — not a new backend field.
- **`kind`** is set by the client from *which endpoint it called* — no discriminator field is needed on the row (the client already knows the type because it fetched that lane).

**Verified against today's schemas:** every one of the three typed rows already carries an age timestamp, a subject source, and a ref id (see the table). So the triage index is **buildable today with zero backend change and zero merged endpoint** — the composition is purely the client's.

## Index behavior

- **Sort: one type-agnostic order — `parked_at`, oldest-first.** Every parked decision has an age; oldest-first is the triage order (the thing that has waited longest needs attention first). The three endpoints already return oldest-first within their lane (per their docstrings); the client merges the three oldest-first streams into one.
- **Lanes are filters, not pages.** Verdicts / Extractions / Releases (/ Disputes) are `kind` filters over the *one* index, plus an "all" view. Not separate routes.
- **Each row shows only triage fields:** a `kind` chip, the subject, the one-line summary, a relative age ("2h"), and it links to the typed detail at `ref`.
- **Badges are the same counts.** The per-lane counts are the `pending_verdicts` / `pending_extractions` / releases counters the Board already exposes as busyness (`SystemOverview.busyness`) — one source, shown as both Board busyness and Inbox lane badges.

## The two load-bearing rules (the compact guidance, made precise)

1. **Act in the typed detail, never from the merged list.** The index row carries only the triage shape — it deliberately *cannot* host an action (a common row can't carry a recording player, a per-user proof list, or an amount-confirm). Opening a row loads that lane's **typed detail pane**, which fetches the typed row + its affordances: the **recording player** + criterion checklist (verdict), the **per-user proof viewer** (extraction — metadata only; encrypted KYC bytes stay withheld), the **amount + confirm** (release). Acting from the list would force a lossy lowest-common-denominator row and the wrong action surface.

2. **One type-agnostic sort = `parked_at` oldest-first.** (Above.)

## Known bound (named honestly)

The endpoints are paginated. A *globally* exact oldest-first order across three independently-paginated feeds needs either over-fetching or a unified cursor. **At current (points) scale this is a non-issue:** fetch the first page of each lane (already oldest-first) and merge — correct and sufficient for an inbox that should trend toward zero. A true unified-cursor merge is a **scale graduation** (revive when any single lane routinely exceeds one page of un-cleared items), *not* a reason to build a merged endpoint — the graduation is still client-side paging logic over the typed endpoints.

## What this contract does NOT change

- No new endpoint. No change to the three typed row schemas. No server-side merge/projection (the route is explicit: **client-composed**).
- The typed endpoints remain the source of truth and the detail panes' data source.
