---
name: eurographics
description: Use when targeting Eurographics Annual Conference (Eurographics) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer graphics.
---

# Eurographics Annual Conference (Eurographics)

## Conference positioning

Eurographics Annual Conference (Eurographics) is the annual conference of the European Association for Computer Graphics, open to authors everywhere, on computer graphics and related areas. It rewards a graphics paper with strong specialist contribution and polished visual demonstrations. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names Eurographics / Eurographics Annual Conference as the target venue.
- A manuscript in computer graphics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: rendering, modeling, animation, geometry processing, simulation, fabrication, computational imaging, visualization, VR/AR, and interaction; the 2027 call names no regional limit.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to Eurographics's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: authors are expected to cite relevant peer-reviewed work, state how the paper differs from it, and compare results where that applies. Recent arXiv-only work needs no comparison, but whatever inspired the paper must be cited.
- Contribution hook to foreground: a new method or algorithm for graphics; the 2027 call also welcomes new datasets and benchmarks, and original perceptual or experimental studies that advance the field.
- Scope vocabulary to use naturally in the abstract and introduction: rendering, geometry processing, visualization, simulation, and interaction.
- Official anchor domain: www.eg.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile when the paper contributes to computer graphics itself, not only when it uses rendered
  images or 3D data.
- Closest roster neighbors: `pacific-graphics` (Pacific Graphics), `acm-siggraph` (SIGGRAPH),
  `acm-siggraph-asia` (SIGGRAPH Asia), and, for real-time work,
  `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` (I3D).

## What distinguishes this venue from its closest siblings

- **What Eurographics is.** The annual conference of the **European Association for Computer Graphics (EG)**; archival papers appear in **Computer Graphics Forum (CGF)**.
- **vs Pacific Graphics.** PG is the **Asia-Pacific** graphics conference; its journal track also appears in CGF, and it has a separate conference-paper track. Route by cycle and audience.
- **vs SIGGRAPH/SIGGRAPH Asia.** Those publish some papers in ACM TOG and others in conference proceedings (SIGGRAPH 2027 has one submission track and the committee decides; the SIGGRAPH Asia 2026 call let authors choose Journal-only or dual-track, and its 2027 rules are not posted); Eurographics full papers all go to CGF.

## Eurographics-specific routing detail

- Prefer Eurographics when the paper is a CGF-style graphics contribution in rendering, geometry, simulation, visualization, or visual computing.
- Route to Pacific Graphics when the same CGF-style contribution fits an Asia-Pacific cycle/community better; route to SIGGRAPH/SIGGRAPH Asia when ACM TOG or their conference proceedings are the better outlet.
- Eurographics evidence should emphasize specialist graphics novelty, comparative visuals, mathematical or system grounding, and clear positioning against recent CGF/EG work.

## Method & evidence bar

- Use current graphics baselines, ablations, timings, and visual comparisons that reveal failure modes; the 2027 call says papers with little connection to the computer-graphics literature may be desk-rejected.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the visual problem and the technical insight; then prove it across scenes, models, or datasets with timings, error measures, and ablations.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://eg2027.isti.cnr.it/call-for-papers/ (Eurographics 2027 full papers, read 2026-12-27); author instructions: https://srmv2.eg.org/COMFy/Conference/EG_2027/Instruction (read the same day).
- Verified essentials, Eurographics 2027 (48th edition, Lucca, May 10-14, 2027), as of that date:
  - The full-paper deadline has passed (abstract September 25, paper October 1, 2026). Watch for the 2028 full-paper call; short papers (due January 22, 2027), posters and other tracks have their own calls.
  - Submission through the Eurographics SRMv2 system; double-blind, five reviews, rebuttal without new results, then a second round for conditionally accepted papers.
  - No maximum length. The author instructions recommend up to 10 pages in CGF style including images and excluding references, and warn that needlessly long papers can score lower.
  - Accepted full papers appear in a special issue of Computer Graphics Forum; gold open access costs an extra fee. Any generative-AI use goes in the AI Use Declaration Statement. At least one author must present in person.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at Eurographics, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle computer graphics papers and explains the technical delta.
- [ ] The paper is anonymous, no longer than its content needs, and formatted for CGF; any generative-AI use is ready for the AI Use Declaration Statement.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A small variation on a known technique with marginal gains and no analysis.
- Little or no engagement with the computer-graphics literature (named in the 2027 call as a possible desk rejection).
- Cherry-picked images or video with no comparison to current methods at matched quality or time.
- Dual submission or anonymity violations, including listing the submission on a project page or promoting it publicly while it is under review.
- A contribution framed for a neighboring field while giving Eurographics reviewers too little technical or empirical substance.

## Re-routing decision

For a CGF-style paper that Eurographics rejects, `pacific-graphics` is the closest next stop. By topic, consider `acm-siggraph-eurographics-symposium-on-computer-animation` for animation and simulation, `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` for real-time rendering, or `eurovis` for visualization. A smaller result can go to the Eurographics short-paper program (2027 deadline: January 22).

SIGGRAPH and SIGGRAPH Asia are not a fallback. A vision venue fits only when the contribution is recognition or learning on images. For a paper that another venue has rejected, the Eurographics call encourages a cover letter on its review history.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Eurographics Annual Conference (Eurographics)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author instructions / deadline / format / anonymity and publicity rules / AI Use Declaration / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
