---
status: active
model: claude-opus-4-8[1m]
effort: unknown
---
# Finding: Criterion-Generation — Specificity + Honesty

## Question

From the user, diving into the load-bearing dependency of the proof-verdict design (`devdocs/inquiries/2026-06-20_02-05__proof-verdict-design/finding.md`): *"it is not possible to generate concrete steps for all [tasks] sometimes? or maybe it is? … when it is not clear the criteria should be defined in a bit meta way … if [the] LLM doesn't know concretely our criteria shouldn't guess or hallucinate, it should be honest."*

In Crowdjump, the **clarifier** (the task-consumer assistant) is supposed to generate, per posted task, the frozen "definition of done" the proof-verdict later checks the screen-recording against. The user's worry: for an obscure website, the LLM can't know the exact signup screen or URL — but it *does* know what a signup looks like in general. So when concrete detail is unknown, the criterion should be defined in a **meta (abstract) way** that's still checkable, and the generator must **never fabricate** detail it doesn't have.

## Finding Summary

- **The user is right that concrete isn't always possible — and the sharper point is that being concrete isn't always *desirable*.** Pinning an exact UI path ("click the blue button at example.com/x") is *wrong* for tasks whose interface varies by user, region, or A/B test. So "concrete everywhere" is both impossible and sometimes incorrect.

- **The resolution: concretize the *load-bearing* parts, abstract the *incidental* parts.** A task has a few load-bearing specifics (which **target** site; what **observable outcome** must occur) and a lot of incidental detail (the exact screens and clicks). The criterion should pin the load-bearing and abstract the incidental. **The "unknown signup screen" is incidental — so the criterion doesn't need it.** That mostly dissolves the worry.

- **The concreteness the LLM lacks comes from somewhere else — three parties each supply what they actually know.** The **LLM** knows the general outcome-invariant ("an account was created"). The **Launcher** knows the obscure target (they paste the URL). The **screen-recording** shows the actual UI at verdict-time. No single party needs all the concreteness.

- **Honesty must be *structural*, not "ask the LLM to be honest."** LLMs are confidently wrong, so self-reported confidence is the wrong mechanism. Instead: a concrete value may be asserted only with a **source** (cite-or-abstain — like grounded retrieval); the **Launcher confirms** the inferred parts; and the **recording** is the final check.

- **A meta criterion is not vague — it names the observable *invariant*.** "The recording shows an account-creation form filled and submitted on <target>, reaching a logged-in state" is a specific, checkable claim a general judge can verify *without* knowing the URL. The project's existing "verifiable-in-principle" gate is the floor: if there's no on-screen moment a recording could show, the task is rejected — that's the line between an acceptable meta criterion and one that's too vague.

- **The one honest caveat (from the critique): grounding makes hallucination *auditable and confirmable*, not impossible** — because the grounding check is itself an LLM judgment. The residual risk is the LLM's *parametric* "I know this site" (which is exactly the unreliable thing). So lean on the **Launcher** to supply obscure targets, and treat the LLM's "I just know it" with suspicion.

- **Good news: this is mostly a *refinement* of something already built.** The clarifier already proposes-and-asks ("Target: ⟨inferred URL⟩? — paste the link"; "Done when: ⟨candidate end-states⟩ — what's visible on screen?") and already has the verifiable-in-principle floor. The new work is the honesty calibration on top of it.

## Finding

### Why this matters

The proof-verdict's whole design rests on the criterion being a good, frozen, observable "definition of done." If the clarifier generates a *wrong* concrete criterion — a fabricated URL or a made-up button — the Jumper is later judged against specifics that were never real. That's the worst outcome: an honest worker fails the verdict for not matching a hallucination. So the question "what does the criterion-generator do when it doesn't know the concrete details?" is genuinely load-bearing, and the user's instinct to demand honesty is exactly right.

### Is concrete always possible? No — and forcing it is sometimes wrong

The first correction is subtle but important. The worry is "the LLM can't know the obscure signup screen." True — but it mostly *doesn't matter*, because the exact screen is **incidental**. Worse, if the generator *did* pin the exact screen, it would often be **wrong**: signup flows differ by user, country, device, and A/B test, so a pixel-exact criterion would fail honest Jumpers who saw a different (equally valid) screen.

So the goal is not "be as concrete as possible." It's: **pin the load-bearing, abstract the incidental.** A task has:
- **Load-bearing specifics** — which *target* (which site/page), and what *observable outcome* must occur. These determine whether the task was actually done.
- **Incidental detail** — the exact screens, buttons, and clicks. These vary and don't matter to the verdict.

The criterion concretizes the first and abstracts the second.

### Where the missing concreteness actually comes from

Here's the move that dissolves the user's worry. The concreteness the LLM lacks is not missing — it's held by **other participants**, and each supplies the part they know:

- The **LLM** knows the **outcome-invariant** — what "a signup" *is* in general ("an account-creation form is filled and submitted, reaching a logged-in state"). It knows this without knowing the specific site.
- The **Launcher** knows the **target** — it's *their* task, so they can paste the obscure URL. The clarifier already asks them to.
- The **recording** shows the **actual UI** — the real screen appears in the proof itself, at verdict-time.

So for "sign up to an obscure site," the LLM never needs the screen: it supplies the outcome-invariant, the Launcher supplies the target, and the recording supplies the UI when the verdict runs. The criterion can be honest and complete even though no single party knows everything.

### How honesty is actually enforced (the structural part)

The user said the generator "shouldn't guess or hallucinate — it should be honest." The trap is implementing that as *"instruct the LLM to be honest and trust its confidence."* That fails, because LLMs are systematically **confidently wrong** — the moment it matters (an obscure site), the model may *feel* sure and *be* wrong.

So honesty is built **structurally**, in three layers:

1. **Cite-or-abstain.** A concrete value may be asserted only when it has a **source** — either a span of the Launcher's task text, or a genuinely-known referent. If there's no source, the generator **abstains** to the meta invariant rather than guessing. (This is exactly how grounded/retrieval-based generation avoids hallucination: cite it or don't claim it.)

2. **The Launcher confirms.** The criterion is proposed back to the Launcher with the inferred parts marked (the clarifier already uses a `⟨inferred⟩?` placeholder convention). The Launcher confirms, corrects, or supplies the missing specific — catching a wrong inference.

3. **The recording is the final check.** Anything still abstract is grounded by the proof at verdict-time.

**The honest limit (from the critique):** this makes hallucination **auditable and confirmable, not impossible** — because the grounding check ("is this value sourced?") is *itself* an LLM judgment. The residual risk is the LLM's **parametric** "I know this site" — precisely the unreliable thing. So the two grounding sources are **not equal**: a citation to the Launcher's text is strong; "the model just knows it" is weak. For obscure targets, **require the Launcher to supply or confirm the target** rather than trusting the LLM's recall.

### What a "meta" criterion is — and isn't

A meta criterion is **not vague**. It names the **observable invariant** — a concrete on-screen outcome — while abstracting the path to it:

> *"The recording shows an account-creation form filled and submitted on <target>, reaching a logged-in/confirmed state."*

A general judge (human or, later, an AI) can verify that from the recording **without** knowing the site's URL. What's abstracted is the incidental UI path; what's kept is the observable outcome.

The line between an acceptable meta criterion and a too-vague one is the project's existing **verifiable-in-principle gate**: *is there an on-screen moment a recording could show?* "A signup happened on <target>" passes (there's a visible success state). "Engagement occurred" fails (nothing observable) → the task is rejected or reshaped at post-time, before anyone works.

### The caveats that keep it honest

- **Meta is the honest *floor*, not the goal.** A meta criterion is looser, so it shifts more work onto the verdict's judgment — the very thing the frozen-criterion design tried to minimize. So keep meta to the *genuinely incidental*, and ground the load-bearing wherever possible (lean on the Launcher).
- **Don't under-specify the load-bearing — it becomes gameable.** "Show a signup" could be faked with a throwaway account or a signup on the *wrong* page. The invariant must pin the **right target** and a **genuine** outcome, not just *a* signup.
- **Represent calibration *per slot*.** A single criterion can have a concrete target (confirmed by the Launcher) *and* a meta action-path at the same time — so "the criterion is X% concrete" is the wrong model; each part carries its own level. At launch this can be honest prose with the inferred parts marked; the fully-structured per-slot object is a later graduation.

## Next Actions

### MUST

- **What:** Add the **load-bearing vs incidental classification** to criterion-generation — concretize the target + observable outcome, abstract the UI path — and the **cite-or-abstain rule**: assert a concrete specific only with a source (the Launcher's text or a known referent); otherwise abstain to the observable invariant.
  - **Who:** the clarifier (criterion-generation).
  - **Gate:** the core of the honesty mechanism; do it when building criterion-generation.
  - **Why:** it operationalizes "concretize the load-bearing, abstract the incidental, never fabricate."

- **What:** **Lean on the Launcher to ground obscure targets** — refine the existing target-confirmation step to *require* the Launcher to supply/confirm a target the LLM can't ground, rather than trusting the model's parametric recall.
  - **Who:** the clarifier (the existing propose-and-confirm loop).
  - **Gate:** alongside cite-or-abstain.
  - **Why:** the LLM's "I know this site" is the residual hallucination surface; the Launcher is the reliable source for their own obscure target.

### COULD

- **What:** Carry an explicit **specificity level + provenance per slot** on the criterion (concrete/meta + where it came from).
  - **Who:** the clarifier + the proof-verdict.
  - **Gate:** when the verdict consumes the level programmatically.
  - **Why:** the verdict judges concrete slots strictly and meta slots by the invariant; provenance makes the inferred parts auditable.
  - **Depends-on:** MUST item "cite-or-abstain + classification." GATED — launch with honest prose-marked inferred parts first.

- **What:** **Validate grounding-reliability** — measure how often the LLM's "this is grounded / I know this site" is actually wrong, across a real task spread.
  - **Who:** the user + the clarifier's evaluation.
  - **Gate:** before relying on known-referent (parametric) grounding.
  - **Why:** the whole mechanism's trust rests on grounding being more reliable than raw correctness; quantify the residual surface.
  - **Depends-on:** MUST item "cite-or-abstain." GATED.

### DEFERRED

- **What:** Per-target knowledge **accretion** (the platform accumulates concrete knowledge of a target across tasks → cold-start-meta becomes warm-concrete).
  - **Gate:** revived when a target recurs enough to accumulate (volume).
  - **Why (if revived):** a frequently-seen target becomes concretely known even if no single LLM knew it.

## Reasoning

- **The "concrete-isn't-always-possible" instinct SURVIVED and was sharpened:** not only is concrete sometimes impossible, over-concretizing the incidental UI is *wrong* (variable interfaces). The reframe — concretize load-bearing, abstract incidental — is what makes the user's instinct rigorous.

- **"Honesty = instruct the LLM to be honest" was KILLED** on structural grounds: LLMs are confidently wrong, so self-reported confidence can't be the mechanism. It was replaced by structural honesty (cite-or-abstain + Launcher-confirm + recording).

- **Cite-or-abstain SURVIVED but was REFINED:** the strongest objection — the grounding check is *itself* an LLM judgment — holds. So grounding makes hallucination *auditable and confirmable*, not impossible; the Launcher-confirm and the recording are the real guarantees, and the LLM's parametric "I know it" is the residual risk (lean on the Launcher).

- **Minimal-invariant SURVIVED but was REFINED:** abstract the incidental, but keep the load-bearing concrete and non-gameable (a real outcome on the right target).

## Open Questions

### Research Frontiers
- **How reliable is the LLM's grounding self-judgment?** The mechanism's trust rests on "cite-or-abstain" being more reliable than raw correctness — measurable only once it runs against a real task spread. This is the empirical crux.

### Refinement Triggers
- If grounding-reliability proves weak for known-referent (parametric) sources, tighten the rule to *Launcher-text-only* grounding for concrete specifics (everything else meta + confirm).

## Source Input

<details>
<summary>Raw user input for this finding</summary>

```text
the clarifier criterion-generation , lets dive deep but i think it is not possible to generate concrete steps for all steps sometimes? or maybe it is?  and this is load beaering. LLM must have knowledge regarding what is expected, but when it is not clear the criteria should be defined in a bit meta way this helps LLM to validate it still.

for example , probably there are better examples, task requires sign up to not so popular webpage, our LLM cant know the exact signup screen , or the sign up url, but our LLM knows what sign up looks like in general, So if LLM doesnt know concretely our criteria shouldnt guess or hallicinate, it should be honest.
```

</details>
