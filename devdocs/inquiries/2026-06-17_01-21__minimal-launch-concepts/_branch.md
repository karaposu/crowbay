# Branch: Minimal Launch Concepts

## Source Input

The user's raw request, preserved verbatim (also in `articulate_simple.md`'s `## User Input`):

```text
what are 10 concepts we should implement for minimal launch?

validation can be human made , we would need a way to access video recordings and task data and check manually still tho

usdt transfer and also toncoin (telegram coin ) are  good options. maybe toncoin also known as gram with new name is better maybe?

and for other concepts try to come up alternatives with smaller simpler scopes

list them
```

## Articulation Reference

- **File:** `devdocs/inquiries/2026-06-17_01-21__minimal-launch-concepts/articulate_simple.md`
- **Itemize count:** 1
- **Per-item identifiers:** Item A — "List 10 concepts to implement for a minimal launch"
- **Verdict:** HIGH-PROCEED
- **Flagged conditions (if any):** none

## Question

**Item A (literal-statement):** "What are 10 concepts we should implement for a minimal launch? Validation can be human-made (but we'd need a way to access video recordings and task data and check manually still). USDT transfer and Toncoin (the Telegram coin, also known as Gram under its new name) are good options — maybe Toncoin is better. For the other concepts, try to come up with alternatives with smaller, simpler scopes. List them."

**What KIND of ask this is (MQ1, verdict-axis — preserved as ambiguities):**
- `selection-vs-generation`: pick the 10 most important from Crowdjump's existing/planned roadmap **vs** invent 10 net-new concepts **vs** re-scope already-planned components into minimal forms.
- `"concepts" = what unit`: backend components **vs** user-facing features **vs** operational processes / policies (the 10 may be heterogeneous).
- `"minimal launch" = which bar`: smallest set that can go live with real users **vs** a polished v1 **vs** a closed demo.
- `"we should implement" = which scope`: only the **not-yet-built** pieces **vs** a full inventory that re-counts already-built ones.

**What action-endpoint is plausible (MQ3, intent-axis WHAT — preserved as ambiguities):**
- produce a **prioritized build backlog** (ordered next-to-build) **vs** a **gap inventory** (built-vs-unbuilt) **vs** a **scoped decision list** (commit to these 10 + reduced forms);
- each concept standalone **vs** each concept **paired with a smaller/simpler alternative** (the statement explicitly asks for the latter);
- ordering by priority / by dependency / unordered.

## Goal

**Deliverable shape (Deconstruct):** a **LIST of 10 launch concepts**, each (at least the non-pinned ones) **paired with a smaller/simpler-scope alternative** — a lean build-backlog where **verification is pinned to manual/human review** (with access to recordings + task data) and **payments are pinned to USDT + TON**. Bounds: Crowdjump's minimal-launch surface, weighted toward the not-yet-built gaps (payments/escrow, verification), but able to name must-haves that already exist.

**What motivations a good answer might serve (MultiDepth WHY-axis — preserved as ambiguities):**
- `ship-fast` — get to a live launch quickly (stop building, start running);
- `minimize-build-effort/risk` — avoid building the hard things now (AI verification, complex payments); use cheap manual/lean equivalents;
- `de-risk-money/regulatory-exposure` — keep money rails and trust mechanisms simple and controllable to limit legal/financial blast radius at launch;
- `planning-scaffold` — a concrete checklist to drive the next build sprint / decide in-vs-out.

**Context a good answer needs (MQ2, context-need — preserved as ambiguities):**
- `verdict`: which components already EXIST vs remain (payments/escrow + AI verification are the unbuilt gaps; backbone/matching/clarifier/notifications/phone-verify are done);
- `kinds`: what counts as one "concept" — shippable component, user feature, ops workflow, or policy/legal artifact;
- `stance`: the launch posture — real-money public launch vs closed/invite beta vs dev-demo — which sets the floor for "minimal."

**Negative spec — what would explicitly fail (MQ4, boundary-axis):**
- including **automated / AI verification** in the launch set (validation is explicitly human-made for launch);
- proposing **complex / multi-rail / fiat payments** (scoped to USDT + TON only; single-rail-vs-both left open);
- proposing **large-scope / complete** versions of concepts where a leaner alternative exists;
- (residual, ambiguous) whether already-built polished components count toward "the 10."

## Considered Articulations

The downstream pipeline operates over this set, not over one chosen reading.

- **Item A — "List 10 concepts to implement for a minimal launch":**
  1. **Literal / reduced-scope:** list the 10 things Crowdjump still needs to go live as a minimal real-money launch — each in reduced-scope form — with AI verification down to manual human review (access to recordings + task data) and payments down to USDT + TON.
  2. **Prioritized backlog:** a prioritized backlog of the 10 highest-value not-yet-built capabilities for minimal launch, each paired with a simpler MVP alternative; manual verification + USDT/TON as pinned scopes.
  3. **Gap inventory:** the 10 must-have concepts for *any* launch — built and unbuilt — marking which exist, with a simpler-scope option for each unbuilt one; verification manual, payments USDT/TON.
  4. **Scoped decision:** name the 10 concepts to commit to, each scoped to its simplest launchable form, payments = USDT/TON (leaning TON), verification = manual.
  5. **Closed-beta experiment:** 10 launch concepts framed as the smallest possible experiments (closed-beta floor) — manual review, a single simple crypto rail — to validate the marketplace before building anything hard.

## Scope Check

**Question covers goal.** The question (list 10 minimal-launch concepts, each with a simpler alternative, verification manual, payments USDT/TON) maps onto the deliverable bounds (a lean scoped build-backlog for Crowdjump's launch surface).

**Specific-vs-pattern check:** the statement names a specific number ("10 concepts"). Read as the **broader pattern** — "the minimal set of concepts Crowdjump needs to launch" — delivered at roughly the requested size (~10). The exact count is a soft target, not a hard constraint; if the honest minimal set is 8 or 12, the pipeline should say so rather than pad or truncate to hit exactly 10. Both readings (exactly-10 vs the-minimal-set-sized-near-10) are compatible with the deliverable; the pipeline carries both.

**Two open axes preserved (not resolved here):**
- **launch-stance** — real-money public launch vs closed/invite beta (sets how much escrow/refund/KYC rigor the 10 must carry);
- **selection-vs-generation** — choose-from-roadmap vs invent-new vs rescope-planned.
