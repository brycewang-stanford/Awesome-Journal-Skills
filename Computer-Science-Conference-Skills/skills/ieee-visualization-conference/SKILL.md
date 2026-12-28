---
name: ieee-visualization-conference
description: Use when targeting IEEE Visualization Conference (IEEE VIS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for visualization.
---

# IEEE Visualization Conference (IEEE VIS)

## Conference positioning

IEEE VIS is the annual IEEE conference on visualization and visual analytics, with full papers in a special issue of IEEE TVCG. It rewards a visualization paper with a precise task, visual encoding rationale, and evaluation appropriate to contribution type. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names IEEE VIS / IEEE Visualization Conference as the target venue.
- A manuscript in information visualization needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, area-choice, supplemental-material, second-round, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: information visualization, scientific visualization, visual analytics, and visualization systems/evaluation.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to IEEE VIS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Choose one of six areas, since the paper is submitted to it: Theoretical & Empirical, Applications, Systems & Rendering, Representations & Interaction, Data Transformations, or Analytics & Decisions.
- Submissions are judged on scientific quality and novelty, potential impact, how far the evidence supports the findings, appropriateness of the methodology, and the research process followed (2027 call).
- Scope vocabulary to use naturally in the abstract and introduction: information visualization, scientific visualization, visual analytics, and visualization systems/evaluation.
- Official anchor domain: ieeevis.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to IEEE VIS when the central contribution is visualization: visual encoding, visual
  analytics, scientific visualization, visualization systems, or evaluation matched to the
  visualization claim.
- Do not submit generic HCI or graphics papers here. Compare EuroVis for specialist
  visualization, CHI/UIST for interaction/UI systems, and graphics venues for rendering or
  geometry.

## What distinguishes this venue from its closest siblings

- **What IEEE VIS is.** The **IEEE** visualization flagship (VIS), with full papers in **IEEE TVCG** (short papers go to the conference proceedings instead) — scientific viz, information viz, and visual analytics.
- **vs EuroVis.** EuroVis (Eurographics) is the European counterpart publishing in **CGF**; differentiate by organizing community and cycle.
- **Routing.** Same scientific scope as EuroVis; pick by audience, journal pipeline (TVCG vs CGF), and timing.

## IEEE VIS-specific routing detail

- Prefer IEEE VIS when the contribution is visualization research: visual analytics, information/scientific visualization, perception, evaluation, or visualization systems.
- Route European visualization community/cycle work to EuroVis, advanced visual interface techniques to AVI, and graphics algorithms to SIGGRAPH/Eurographics-family venues.
- IEEE VIS evidence should connect data abstraction, task analysis, visual encoding, evaluation, domain insight, and design rationale.

## Method & evidence bar

- Match the evidence to the contribution type: controlled study, field deployment, design study, rendering or data-transformation algorithm, technical system, dataset, or theory.
- For studies with people, report participants, recruitment, analysis method, consent/ethics, and limitations; for rendering, algorithm, and system papers, report performance, scalability, data sets, and visual comparison with current methods.
- For AI-supported visual analytics, evaluate both model behavior and its effect on the analysis task.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Explain who benefits, which data and tasks the visualization serves, and what visualization knowledge or technique the paper contributes.
- When the claim is about people, let the human evidence shape it; a rendering or algorithm paper does not need a user study added for form.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Current official call: https://ieeevis.org/year/2027/info/call-participation/call-for-participation/ and https://ieeevis.org/year/2027/info/call-participation/paper-submission-guidelines/ (IEEE VIS 2027; read 2026-12-27)
- Verified for IEEE VIS 2027 only (Chicago, November 7-12, 2027):
  - **Open cycle**: abstract March 21, 2027 (mandatory, with the final author list); full paper March 31; supplementary material April 7; first-round results June 6; second-round papers July 1; final notification July 15.
  - Full papers: up to 9 pages of content plus 2 for references, a supplemental-materials index, figure credits and acknowledgments; TVCG Journal Track template. Content beyond 9 pages may be desk rejected, and so may papers missing a substantial number of reference DOIs.
  - Anonymizing is optional but recommended in the first cycle; the second round is single-blind.
  - First-round outcomes are usually conditional acceptance or rejection; conditionally accepted papers go through a full revision and second review.
  - AI use is disclosed in detail in the supplemental materials at review time, including every figure generated or edited by AI, and in the acknowledgments at publication. Disclosure is optional for editing and grammar. Human-participant work is expected to state ethics clearance or exemption.
  - Short papers (https://ieeevis.org/year/2027/info/call-participation/shortpapers/): up to 4 pages plus 1 of references, due April 30, 2027; the page labels its dates preliminary.
- For the full workflow install `vis-skills`; its source map follows the same 2027 call.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, supplemental-material index, open-practices rules, second-round revision, and camera-ready requirements.
- Confirm the portal: PCS (society VGTC, conference VIS 2027), with a mandatory abstract deadline before the paper deadline.
- Check presentation, registration, and TVCG copyright forms; the TVCG Replicability Stamp is an optional step for accepted papers.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at IEEE VIS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work covers recent TVCG and IEEE VIS papers and states how this one advances on them.
- [ ] The paper satisfies the current official template and ethics requirements, gives DOIs for its references, indexes the supplemental material, and leaves time for the required second-round revision.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Underpowered or poorly matched user study for an ambitious design claim.
- Novel visualization demo without a contribution to visualization technique or knowledge.
- Ethics, accessibility, or community context handled superficially.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving IEEE VIS reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `acm-chi-conference-on-human-factors-in-computing-systems` when the finding is about people rather than visualization, `acm-symposium-on-user-interface-software-and-technology` for interaction techniques. `eurovis` is a peer with its own deadline, useful after a real revision.

**Fallback:** `ieee-pacific-visualization-symposium` for full visualization papers, the IEEE VIS short-paper track for one compact finding (its deadline can fall before full-paper decisions, as in 2027), or `international-conference-on-advanced-visual-interfaces` for interface work.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE Visualization Conference (IEEE VIS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / supplement / second-round revision / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
