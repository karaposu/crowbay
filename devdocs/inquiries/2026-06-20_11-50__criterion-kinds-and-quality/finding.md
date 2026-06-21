---
status: active
model: claude-opus-4-8[1m]
effort: unknown
refines: devdocs/inquiries/2026-06-20_11-15__criterion-specificity-honesty/finding.md
---
# Finding: Criterion Kinds + Quality

## Changes from Prior
**Prior path:** `devdocs/inquiries/2026-06-20_11-15__criterion-specificity-honesty/finding.md` (and `devdocs/inquiries/2026-06-20_02-05__proof-verdict-design/finding.md`)
**Revision trigger:** new evidence — the user's "comments relevant, not generic" example surfaced a criterion kind (Quality) and a reason-to-abstract (intrinsic-meta) the prior findings didn't cover.
**What's preserved:** every prior spine — the verdict checks a recording against a frozen observable criterion; honesty is structural; concretize-load-bearing/abstract-incidental.
**What's changed:** "meta" splits into epistemic vs intrinsic; the authority/automation swap is per-kind; the criterion slot gains a `kind` (and a `route`).
**What's new:** the criterion-KIND typology (9 kinds, 3 axes); a 3-route verdict; an anti-gaming reputation subsystem.
**Migration:** no prior commitment is invalidated (see the Inherited Commitments Re-test) — the prior findings stand; this one extends them.

## Question

From the user, after confirming the State/Count/Quality criterion-kinds table and the epistemic-vs-intrinsic-meta distinction: *"these are correct, lets dive deep into this deeper and expand our understanding coverage and how it relates to what we built so far, if anything needs to be adjusted or not."*

So: **expand the criterion-kinds model** (are there more kinds than State/Count/Quality?), and **reconcile it** with the two designs already produced — the proof-verdict design (the verdict checks a recording against a frozen criterion) and the criterion-generation-honesty design (concretize the load-bearing, abstract the incidental, never hallucinate). The pointed sub-question: **does anything in those prior designs need adjusting?**

## Finding Summary

- **The criterion kinds expand to nine, organized by three axes** — *what* is checked (the KIND), *how* it's checked (the CHECK-MODE: mechanical / semantic / negative), and *why* it's abstract when it is (the META-REASON: epistemic vs intrinsic). The user's three (State, Count, Quality) sit inside a fuller set that also includes Threshold, Existence, Sequence, Identity, Match, and Negative.

- **The key new clarity: "meta" was two different things, and we'd conflated them.** *Epistemic-meta* = the concrete answer exists, the generator just doesn't know it (the obscure-site UI) — the recording fills it in. *Intrinsic-meta* = there is no fixed concrete answer (the "right" comment depends on each post) — it can only be a rubric the recording is judged against. They need different honesty mechanisms and the recording plays a different role in each.

- **The "how it's checked" axis is what drives the engineering.** Mechanical kinds (a filled heart, a count) are cheap and automate first. Semantic kinds (a relevant comment, a matching translation) need a judge against a rubric and automate last. The Negative kind (no bot, no fake account) is hardest of all.

- **The big reconciliation verdict: nothing in the prior designs breaks.** Of nine inherited commitments, three HOLD unchanged, six REFINE/EXTEND, and zero BREAK. The kinds *supply the typology the prior findings were implicitly assuming* (their examples were all the easy State / epistemic-meta case).

- **The one genuinely new piece: anti-gaming is a reputation system, not a per-proof check.** You cannot prove a negative ("this Jumper didn't use a bot") from one recording. So the Negative kind is handled at the *Jumper* level — a trust score, sampling, and anomaly flags — plus positive observable proxies where they exist. This is additive (it doesn't break "the recording is the proof"; it adds a third way to verify).

- **Right-sizing for where we actually are: at launch, the kinds are a *criterion-writing* win, not machinery to build.** They help the clarifier write checkable criteria and give the operator a mental model. The full 3-route verdict dispatcher and the reputation subsystem are the *scale* graduation, built when one operator judging a few capped tasks becomes a bottleneck.

## Finding

### Why this matters

The proof-verdict's whole design rests on a good "definition of done." The earlier work nailed the case where "done" is an observable state the generator might not know concretely (the obscure signup). But the user's "like 3 posts and leave *relevant, non-generic* comments" example showed a different beast: a criterion that is a **quality judgment**, which no amount of knowledge can pre-specify. That raised the real question — is our criterion model complete, and do the two designs we built still hold once we account for it?

### The three axes

A completion criterion is best understood along three independent axes.

**Axis 1 — the KIND (what is checked).** Nine kinds, with a real Crowdjump example each:
- **State** — an observable end-state ("now following X", "the post is liked").
- **Count** — N occurrences ("3 recent posts").
- **Threshold** — a measurable quantity ("watched ≥30s", "rated ≥4 stars").
- **Existence** — a deliverable exists ("a review posted at this page").
- **Sequence** — actions in order ("completed the checkout flow").
- **Identity** — done from the Jumper's own account (not someone else's).
- **Match** — the output corresponds to a given context ("the comment is about *this* post"; "the translation matches the source").
- **Quality** — the output meets a bar ("relevant, not generic"; "thoughtful").
- **Negative** — something did *not* happen ("no bot", "not a fake account", "not spam").

**Axis 2 — the CHECK-MODE (how it's verified).** This is the axis that matters for building:
- **Mechanical** (State, Count, Threshold, Existence, Sequence, Identity) — an observable fact; checked cheaply; automates first.
- **Semantic** (Match, Quality) — a judgment against a rubric or against context; needs a capable judge; automates last.
- **Negative** — proving an absence; the hardest; the recording alone usually can't do it.

**Axis 3 — the META-REASON (why a criterion is abstract, when it is).**
- **Epistemic-meta** — the concrete answer exists; the generator just doesn't know it (the obscure UI). The *recording fills it in*.
- **Intrinsic-meta** — there is no fixed concrete answer; it depends on each instance. It can only be a *rubric the recording is judged against*.

The axes relate cleanly: **the semantic kinds (Match, Quality) are the intrinsic-meta ones**, and **epistemic-meta floats free** — it can attach to any kind whose concrete detail happens to be unknown.

### Two kinds of meta need two kinds of honesty

This is the sharpest correction to the prior honesty finding, which treated "meta" as one thing.
- For **epistemic-meta**, honesty is **cite-or-abstain** — assert a concrete value only with a source, else abstract; the recording later *supplies* the concrete.
- For **intrinsic-meta**, honesty is a **checkable rubric** — operationalized with anchor examples (PASS: "love how you caught the sunset over the harbor"; FAIL: "nice 🔥") — and the recording is *judged against* it, not filled in by it.

### The verdict is a three-route dispatcher

Once each criterion slot carries its kind, the verdict isn't one operation — it **routes each slot**:
- **Mechanical → auto-check** (a filled heart is a near-pixel check; the first thing to automate).
- **Semantic → rubric-judge** (apply the rubric — a human at launch, an AI later; the rubric the generator wrote can be the very prompt the AI judge runs).
- **Negative → reputation** (see below).

So nine kinds collapse, at the verdict, to **three routes** plus a kind→route map. A single task is *partially* automatable — the "3 likes" auto-checked while the "relevant comment" is rubric-judged.

### Filling the gap: anti-gaming is reputation, not per-proof

The Negative kind exposed the one real hole: **you cannot prove "no bot was used" from a recording.** The fix is what every trust-and-safety system does — handle it at the **actor level, not the item level**:
- A **Jumper reputation/trust score** that rises with clean verdicts and gates payouts.
- **Sampling and anomaly flags** (unusual velocity, device signals, duplicate faces).
- **Positive observable proxies** where they exist — "no bot" becomes "the recording shows natural human interaction"; "not a fake account" becomes "the account shows age and history."

Two honest limits: reputation has a **cold-start** problem (a brand-new account has no history — exactly when fraud is easiest), so new/low-reputation Jumpers get **low caps + heavier sampling** (which is why the capped/invite launch stance matters); and reputation only *manages* gaming, never *eliminates* it.

### Does anything in the prior designs need adjusting? (the synthesis verdict)

**No prior commitment breaks.** The kinds *extend* both designs. The one genuinely new build is the reputation/anti-gaming subsystem — additive, not contradictory. The per-commitment re-test is below. The practical adjustments are small: add a `kind` (and a `route`) to the criterion slot; tag checklist items by kind; split "meta" into epistemic vs intrinsic in the generation logic; and recognize that authority/automation moves per-kind (mechanical first, semantic last, negative via reputation).

## Inherited Commitments Re-test

**From the proof-verdict design** (`devdocs/inquiries/2026-06-20_02-05__proof-verdict-design/finding.md`):
- **Commitment:** the verdict checks a recording against a frozen observable criterion. **RE-TESTED — confirmed (HOLD).** The kind changes *how* you check (per-kind dispatch), not *that* you check against the frozen criterion.
- **Commitment:** basis ⟂ authority. **RE-TESTED — confirmed (HOLD).** The kind is a property of the basis; the orthogonality is untouched.
- **Commitment:** the authority is swappable (operator → AI). **RE-TESTED — confirmed but frame revised (REFINE → per-kind).** The swap is not all-at-once: mechanical kinds automate first, semantic last, negative via reputation. The capability-envelope grows kind-by-kind.
- **Commitment:** the criterion form ladders statement → checklist. **RE-TESTED — confirmed + extended (HOLD+EXTEND).** Each checklist item now carries a `kind`, and the verdict checks each per its kind.

**From the criterion-generation-honesty design** (`devdocs/inquiries/2026-06-20_11-15__criterion-specificity-honesty/finding.md`):
- **Commitment:** the criterion is a per-slot object `{value, level, provenance}`. **RE-TESTED — confirmed + extended (REFINE).** Add `kind` (and a verification `route`): `{value, level, provenance, kind, route}`.
- **Commitment:** concretize the load-bearing, abstract the incidental. **RE-TESTED — confirmed for mechanical, extended for semantic (HOLD+EXTEND).** For semantic (intrinsic-meta) kinds you can't concretize the value — instead "concretize" means *make the rubric checkable*.
- **Commitment:** honesty via cite-or-abstain. **RE-TESTED — confirmed but kind-dependent (REFINE).** Cite-or-abstain is for factual/epistemic specifics; for intrinsic-meta (quality) honesty is *express a checkable rubric*.
- **Commitment:** meta = the observable invariant the recording fills in. **RE-TESTED — confirmed but split (REFINE).** "Meta" splits into epistemic (recording *fills*) vs intrinsic (recording is *judged against* a rubric).
- **Commitment:** the recording supplies the concreteness the LLM lacks. **RE-TESTED — confirmed but two roles (REFINE).** For epistemic-meta the recording *supplies* the concrete; for intrinsic-meta it is the *subject judged*, not a supplier.

**Tally:** 3 HOLD · 6 REFINE/EXTEND · **0 BREAK** (+ 1 new additive subsystem: reputation/anti-gaming).

## Next Actions

### MUST
- **What:** Adopt the **criterion-kind vocabulary** in criterion-generation — the clarifier writes each criterion slot tagged by kind, and the kinds steer it toward *checkable* criteria (generalizing the existing "transform to a checkable proxy" move).
  - **Who:** the clarifier.
  - **Gate:** the launch-relevant win — improves criterion quality with no new machinery.
  - **Why:** better, more verifiable criteria at post-time; the operator gets a clear mental model.

### COULD
- **What:** Generate **semantic criteria as rubrics with anchor exemplars** (a pass example + a fail example).
  - **Who:** the clarifier.
  - **Gate:** when quality/match criteria appear in real tasks.
  - **Why:** makes a semantic verdict reproducible across judges; the human applies the rubric at launch, an AI later.
  - **Depends-on:** MUST item "adopt the kind vocabulary." GATED.

- **What:** Fold this reconciliation into the two prior findings (the meta-split + per-kind authority + the slot's `kind`/`route`).
  - **Who:** documentation.
  - **Gate:** housekeeping, anytime.
  - **Why:** keeps the prior designs consistent with the kinds model (the user's "what adjusts" question, made durable).

### DEFERRED
- **What:** The **3-route verdict dispatcher** + the **Jumper-reputation / anti-gaming subsystem** (trust score, sampling, anomaly flags, cold-start caps).
  - **Gate:** revived at scale — when one operator judging a few capped tasks becomes a bottleneck, or when real fraud appears.
  - **Why (if revived):** automates the mechanical kinds, routes the semantic to a judge, and fills the negative-kind gap at the Jumper level. It is the scale graduation, not a launch build.

## Reasoning

- **The "nothing breaks" verdict SURVIVED a deliberate attempt to find a break.** The strongest break-candidate — the Negative kind versus "the recording is the proof" — turned out to *extend* the proof-verdict's already-deferred "per-task proof modality" route rather than contradict the verdict-vs-criterion spine.
- **"0 BREAK" was REFINED to be honest:** it is correct, but it includes one non-trivial new subsystem (reputation), not just tweaks.
- **"Reputation fills the gap" was REFINED:** reputation has cold-start and circularity limits, so it *manages* anti-gaming (with caps + sampling + proxies for new accounts), it doesn't eliminate it.
- **The whole elaboration was RIGHT-SIZED:** at launch the kinds are a criterion-writing + mental-model win; the dispatcher and reputation system are the scale graduation — building them now would be premature for a manual, capped launch.

## Open Questions

### Research Frontiers
- The empirical rate of **new-account fraud** sets how heavy the cold-start sampling/caps must be — measurable only once the loop runs with real Jumpers.
- **Kind-tag reliability**: a slot whose kind is mis-tagged at generation would make the verdict mis-dispatch (judge a quality bar as a mechanical fact). Worth measuring before the dispatcher is built.

### Refinement Triggers
- If real tasks are dominated by semantic/quality criteria, the rubric engine (anchors + write-then-run) moves from COULD to MUST sooner.

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
[the user confirmed the State/Count/Quality criterion-kinds table + the epistemic-meta vs intrinsic-meta distinction are correct] these are correct, lets dive deep into this deeper and expand our understanding coverage and how it relates to what we built so far, if anything needs to be adjusted or not.
```

</details>
