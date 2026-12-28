---
name: acm-siggraph-symposium-on-interactive-3d-graphics-and-games
description: Use when targeting ACM SIGGRAPH Symposium on Interactive 3D Graphics and Games (I3D) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for interactive graphics.
---

# ACM SIGGRAPH Symposium on Interactive 3D Graphics and Games (I3D)

## Conference positioning

The ACM SIGGRAPH Symposium on Interactive 3D Graphics and Games (I3D) is the annual SIGGRAPH symposium on real-time 3D graphics and human interaction: real-time rendering, games, interactive 3D systems, GPU algorithms, and visual simulation. It rewards an interactive graphics paper where real-time performance and visual quality both matter. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names I3D / ACM SIGGRAPH Symposium on Interactive 3D Graphics and Games as the target venue.
- A manuscript in real-time rendering needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, video, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: real-time rendering, games, interactive 3D systems, GPU algorithms, and visual simulation.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to I3D's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: there is no rebuttal, so the submission must answer the obvious objections itself. A paper accepted in round one still has to pass a second check of every mandatory change by the primary reviewer. Industry and non-academic submissions are welcome (2027 call).
- Scope vocabulary to use naturally in the abstract and introduction: real-time rendering, games, interactive 3D systems, GPU algorithms, and visual simulation.
- Official anchor domain: i3dsymposium.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Route to I3D when the contribution is interactive 3D graphics, real-time rendering, game
  graphics, geometry processing, or graphics systems for interactivity.
- Compare SIGGRAPH/SIGGRAPH Asia for broad graphics, SCA for animation, and IEEE VR/ISMAR for
  immersive systems.

## What distinguishes this venue from its closest siblings

- **What I3D is.** The **ACM SIGGRAPH** Symposium on **Interactive 3D Graphics and Games** — real-time rendering and interactive 3D.
- **vs IEEE VR.** IEEE VR is **virtual reality and 3D user interfaces** (perception, interaction, displays); I3D is real-time-rendering/graphics-systems-centered.
- **vs SIGGRAPH.** SIGGRAPH (ACM TOG) is the broad graphics flagship; I3D is the focused real-time/interactive venue.

## I3D-specific routing detail

- Prefer I3D when the contribution is interactive 3D graphics, real-time rendering, game graphics, simulation for interactive scenes, or systems that must run under interactive latency.
- The I3D 2027 call lists VR/AR and user studies of interactive techniques; route a study to IEEE VR when presence, immersion, or the VR/AR interface itself, not real-time graphics, is the contribution.
- I3D evidence should show frame-time or latency constraints, interactive visual quality, scene complexity, implementation details, and comparisons relevant to real-time graphics.

## Method & evidence bar

- For rendering and simulation techniques, compare with current real-time graphics baselines at matched quality or matched frame time, report hardware, resolution, and timings, and show failure modes; add ablations and dataset protocols for learned methods. For user studies of interactive techniques, which the 2027 call also lists, report participants, tasks, and analysis.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- For I3D, the evidence must support the venue-specific signature: an interactive graphics paper where real-time performance and visual quality both matter.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the visual problem and the technical insight; then prove it with results, comparisons, and measurements suited to the technique.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://i3dsymposium.org/2027/cfp.html (read 2026-12-27). I3D 2027 is May 24-26, 2027, at Cesium, Philadelphia.
- **Dates (AoE):** paper February 4, 2027; notification March 17; revisions of conditionally accepted papers April 2; camera-ready April 19.
- **Length and format:** at most 16 pages including appendices, excluding references, in the ACM small-trim journal format (`acmsmall`), not `sigconf`. A video is required for techniques involving motion or animation.
- **Review and publication:** double-blind, **no rebuttal**, with a second round checking mandatory changes. Accepted papers are published in the I3D issue of PACMCGIT (*Proceedings of the ACM on Computer Graphics and Interactive Techniques*); papers without an in-person presenter may not be published. ACM Open covers the APC for participating institutions; otherwise the 2027 rate is $500 (ACM/SIG member) or $750 (non-member).
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, video requirement, and camera-ready requirements.
- Confirm the portal: EasyChair (`conf=i3d27`) for 2027.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at I3D, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle interactive graphics papers and explains the technical delta.
- [ ] The paper is within 16 `acmsmall` pages with appendices, is anonymized, and comes with a video if the technique involves motion.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A small variation on a known graphics technique with marginal gains and no analysis.
- Missing or unfair comparisons with the closest prior graphics work, or external links that violate review policy.
- Captured or generated human likenesses used without addressing consent and data provenance.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A motion or animation technique submitted without the required video.

## Re-routing decision

- **Better fit elsewhere (more selective or a different focus):** `acm-siggraph` / `acm-siggraph-asia` when the advance matters beyond interactive use; `ieee-conference-on-virtual-reality-and-3d-user-interfaces` when the VR interface or experience is the result; `acm-siggraph-eurographics-symposium-on-computer-animation` for animation and simulation as such.
- **Other homes for solid real-time work:** `pacific-graphics` for broader graphics; High-Performance Graphics, the ACM conference on Motion, Interaction and Games (MIG), or the *Journal of Computer Graphics Techniques* (no profiles in this bundle). Early results can wait for I3D's own poster call.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGGRAPH Symposium on Interactive 3D Graphics and Games (I3D)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / video / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
