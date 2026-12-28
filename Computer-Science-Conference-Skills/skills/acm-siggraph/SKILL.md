---
name: acm-siggraph
description: Use when targeting ACM SIGGRAPH (SIGGRAPH) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer graphics.
---

# ACM SIGGRAPH (SIGGRAPH)

## Conference positioning

ACM SIGGRAPH is the annual conference on computer graphics and interactive techniques organized by the ACM special interest group of the same name; its technical papers cover rendering, animation, simulation, geometry, imaging, and interaction. It rewards a graphics paper with a clear technical advance plus visual, mathematical, or system evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names SIGGRAPH / ACM SIGGRAPH as the target venue.
- A manuscript in computer graphics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: computer graphics, rendering, animation, simulation, geometry, interaction, and visual computing.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to SIGGRAPH's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: every submission is reviewed against the Journal (TOG) standard. A paper rejected at that level can still become a Conference Paper only if its main weakness is insufficient validation or comparisons and it is within the nine-page limit, so weak novelty has no second route.
- Contribution hook: the 2027 call expects every work "to be novel and advance the state of the art". A Journal Paper is also extensively tested and complete; a Conference Paper may carry lighter validation but needs important new ideas.
- Scope vocabulary to use naturally in the abstract and introduction: computer graphics, rendering, animation, simulation, geometry, interaction, and visual computing.
- Official anchor domain: www.siggraph.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the central contribution is a graphics or interactive technique, not a vision or HCI result with attractive images.
- Closest neighbors to compare: `acm-siggraph-asia` (SIGGRAPH Asia), `eurographics` (Eurographics), `acm-siggraph-eurographics-symposium-on-computer-animation` (SCA), `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` (I3D).

## What distinguishes this venue from its closest siblings

- **Publication model.** Accepted papers appear either as Journal Papers in a **special summer issue of *ACM Transactions on Graphics* (TOG)** or as Conference Papers in the SIGGRAPH Conference Proceedings; the meeting is **ACM**-run and held in **North America**. Since SIGGRAPH 2027 there is **one submission track**: authors no longer choose Journal-only or dual-track, and the committee decides the outcome.
- **vs SIGGRAPH Asia.** The Asian counterpart runs late in the year across rotating Asia-Pacific host cities at the same bar — choose by **region and submission window**, never prestige.
- **Scope.** Rendering, geometry processing, animation, physical simulation, imaging, and graphics systems.

## SIGGRAPH-specific routing detail

- Prefer SIGGRAPH when the result fits the summer North American SIGGRAPH/TOG rhythm and needs the flagship graphics audience around rendering, geometry, animation, simulation, imaging, or graphics systems.
- Route to SIGGRAPH Asia when the same bar and community fit but the late-year Asia-Pacific cycle is strategically better; route to CVPR/ICCV/ECCV when recognition/vision benchmarks dominate.
- A SIGGRAPH paper should make visual quality, technical novelty, reproducibility, and production-aware evaluation visible in the main figures.

## Method & evidence bar

- Compare with current graphics baselines and show failure modes; add ablations and dataset protocols for learned methods, and timings plus error, convergence, or stability measures for rendering, geometry, and simulation.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- For SIGGRAPH, the evidence must support the venue-specific signature: a graphics paper with a clear technical advance plus visual, mathematical, or system evidence.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the visual problem and the technical insight; then prove it with results, comparisons, and measurements suited to the technique.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://s2027.siggraph.org/program/technical-papers/ (read 2026-12-27). SIGGRAPH 2027 is in Anaheim, California, August 8-12, 2027.
- **Dates (22:00 UTC):** submission form and final author list January 21, 2027; paper January 28; uploads, conflicts, and every co-author's commitment to review January 29. A missing conflict entry or review commitment is a desk-reject condition.
- **Length:** no page limit. Only submissions of **at most nine pages** excluding references (figures and tables count, no appendices in the main document) can also be accepted as a Conference Paper. This replaces the 2026 rule of 7 pages plus two figures-only pages.
- **Review and format:** double-blind, at least four full reviews, 1,000-word plain-text rebuttal (March 8-15, 2027); `acmtog` double-column, `acmart` 2.21 or higher; generative-AI use that creates new content must be disclosed. ACM Open covers the APC for participating institutions; otherwise the call gives $500 (ACM/SIG member) or $750 (non-member) for 2027 conferences. ACM's price list (seen only in a search rendering, 2026-12-27) returns journal articles to $1,300 / $1,800 in 2027, and the call does not say which rate a Journal (TOG) paper pays, so ask before budgeting.
- For the full workflow install `siggraph-skills`; its source map (verified 2026-12-27) follows the same 2027 call.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: Linklings, reached from the Technical Papers page.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at SIGGRAPH, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent computer graphics papers and explains the technical delta.
- [ ] Conflicts and every co-author's review commitment are entered, paper and supplement are anonymous, and generative-AI content is disclosed.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A small variation on a known graphics technique with marginal gains and no analysis.
- Missing or unfair comparisons with the closest prior graphics work, or external links that violate review policy.
- Captured or generated human likenesses used without addressing consent and data provenance.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving SIGGRAPH reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `computer-vision-and-pattern-recognition` when recognition benchmarks carry the claim, `acm-symposium-on-user-interface-software-and-technology` when the interaction technique is the novelty.
- **Same bar, later cycle:** `acm-siggraph-asia`, after the reviewers' points are fixed. It is not a fallback.
- **Narrower contribution:** `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` for real-time work, `acm-siggraph-eurographics-symposium-on-computer-animation` for animation and simulation, `pacific-graphics` or `eurographics` for a solid specialist result.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGGRAPH (SIGGRAPH)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / supplement / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
