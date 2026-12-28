---
name: pacific-graphics
description: Use when targeting Pacific Graphics (Pacific Graphics) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer graphics.
---

# Pacific Graphics (Pacific Graphics)

## Conference positioning

Pacific Graphics (PG) is the annual Pacific Conference on Computer Graphics and Applications, run by the Asia Graphics Association. It covers modeling, rendering, animation, imaging, geometric computing, and visualization. It rewards a visual computing paper with specialist novelty and clear comparative demonstrations. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names Pacific Graphics / PG as the target venue.
- A manuscript in graphics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, track-choice, anonymity, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: modeling, rendering, animation, imaging, geometric computing, visualization, human-computer interaction, and graphics systems; the 2026 call names no regional limit.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to Pacific Graphics reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat Pacific Graphics as a computer-graphics venue held in the Asia-Pacific region and open to authors everywhere. A good submission foregrounds graphics technique and comparative visuals, not only broad multimedia or HCI claims.
- Contribution hook to foreground: novel, unpublished graphics research with evidence that matches the track. Journal Papers need comprehensive support; the 2026 call accepts less comprehensive evidence for Conference Papers, but not less novelty.
- Scope vocabulary to use naturally in the abstract and introduction: modeling, rendering, animation, imaging, geometric computing, and visualization; the region is not a scope term.
- Official anchor: the per-edition site (https://pacificgraphics2026.github.io/ for 2026). The previously listed pg2026.nccu.edu.tw is not the 2026 site. Quote annual rules only after opening the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in computer
  graphics and the author can say why Pacific Graphics reviewers are the primary audience, not
  merely a convenient deadline.
- Closest roster neighbors to compare before final routing: `acm-siggraph-asia` (SIGGRAPH Asia),
  `eurographics` (Eurographics), `acm-siggraph-symposium-on-interactive-3d-graphics-and-games`
  (I3D), `ieee-pacific-visualization-symposium` (PacificVis). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  the edition site.

## What distinguishes this venue from its closest siblings

- **What Pacific Graphics is.** The **Pacific Conference on Computer Graphics and Applications** — the annual flagship of the **Asia Graphics Association**. It has two tracks: **Journal Papers** in a special issue of **Computer Graphics Forum (CGF)**, and **Conference Papers** in the PG proceedings in the Eurographics digital library.
- **vs Eurographics.** Eurographics is the **European** CGF conference; PG's journal track also appears in CGF, with a different region and cycle.
- **vs SIGGRAPH Asia.** SIGGRAPH Asia is larger and publishes in ACM TOG and its own conference proceedings; PG's journal track goes to CGF instead.

## Pacific Graphics-specific routing detail

- Prefer Pacific Graphics when the manuscript is a focused graphics contribution with CGF-style evidence in graphics, rendering, geometry, visualization, or animation.
- Route to Eurographics when its CGF cycle fits better, to SIGGRAPH Asia when ACM TOG or its conference proceedings are the better outlet, and to vision venues when recognition benchmarks dominate.
- Pacific Graphics evidence should make the graphics technique and comparative demonstrations explicit; the authors' region is not a criterion.

## Method & evidence bar

- Use current graphics baselines, ablations, timings, and visual comparisons that reveal failure modes.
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

- Official call: https://pacificgraphics2026.github.io/cfp.html (read 2026-12-27). It covers PG 2026, the 34th edition (Singapore, October 6-9, 2026), which has met; no 2027 call was found.
- **Length, 2026 baseline:** recommended, not capped: 10-12 pages for Journal Papers; 7-8 pages for Conference Papers, not counting bibliography and figure-only pages.
- **Tracks:** authors chose Journal only or both tracks; one deadline, committee, and review process served both.
- **Review:** doubly anonymous on the Eurographics SRM system, with a rebuttal period. The abstract was due June 1 and the paper June 8, 2026; title, abstract, and author list were fixed at the abstract deadline.
- **Licensing:** Conference Papers used the Eurographics CC BY license; Journal Paper authors signed a separate agreement with Wiley.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: PG 2026 used the Eurographics SRM system.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at Pacific Graphics, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle computer graphics papers and explains the technical delta.
- [ ] The paper meets the current template, track-specific length guidance, and doubly anonymous rules, and the title, abstract, and author list were final at abstract registration.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A small variation on a known technique with marginal gains and no analysis.
- Cherry-picked images or video with no comparison to current methods at matched quality or time.
- Hidden or identity-revealing external links that violate the doubly anonymous review.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving Pacific Graphics reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits better elsewhere: `acm-siggraph-eurographics-symposium-on-computer-animation` for animation, `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` for real-time graphics, `ieee-pacific-visualization-symposium` for visualization, `computer-vision-and-pattern-recognition` when recognition benchmarks carry the claim. `eurographics` and `acm-siggraph-asia` are not fallbacks.

The realistic fallback is inside PG: tick both tracks at submission, so that a paper short of the journal bar is still considered for the Conference track. Late-breaking or ongoing work can go to the poster session (at most 2 pages, anonymized), but the 2026 poster deadline (July 15) fell before paper decisions (August 4), so it does not catch a rejected paper.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Pacific Graphics (PG)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track choice / template / abstract and paper deadlines / recommended length / anonymity / rebuttal period / license form by track / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
