---
name: acm-siggraph-eurographics-symposium-on-computer-animation
description: Use when targeting ACM SIGGRAPH/Eurographics Symposium on Computer Animation (SCA) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer animation.
---

# ACM SIGGRAPH/Eurographics Symposium on Computer Animation (SCA)

## Conference positioning

SCA is the annual symposium on computer animation run by ACM SIGGRAPH and Eurographics, covering character motion, physics-based simulation, control, crowds, and deformable models. It rewards an animation paper whose contribution is demonstrated by motion quality and technical mechanism. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names SCA / ACM SIGGRAPH/Eurographics Symposium on Computer Animation as the target venue.
- A manuscript in animation needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, supplementary-video, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: animation, character motion, physics-based simulation, control, crowds, and deformable models.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to SCA's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Contribution to show: an advance in computer animation, which the 2026 call defines broadly as "computation dealing with time-varying phenomena"; papers are reviewed for technical quality, novelty, significance, and clarity.
- Scope vocabulary to use naturally in the abstract and introduction: animation, character motion, physics-based simulation, control, crowds, and deformable models.
- Official anchor domain: computeranimation.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in computer
  animation and the author can say why SCA reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `acm-siggraph`
  (SIGGRAPH), `acm-siggraph-asia` (SIGGRAPH Asia), `eurographics` (Eurographics),
  `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` (I3D). Break ties by contribution
  type, evidence shape, reviewer community, and the current official CFP from
  computeranimation.org.

## SCA-specific routing detail

- Prefer SCA when the contribution is computer animation: character motion, physical simulation for animation, motion control, performance capture, animation systems, or artist-facing animation tools.
- Route real-time 3D rendering to I3D, immersive-interface studies to IEEE VR/ISMAR, and flagship graphics papers to SIGGRAPH/SIGGRAPH Asia.
- SCA evidence should show animation quality, controllability, physical or perceptual plausibility, artist/user workflow, and comparisons to animation baselines.

## Method & evidence bar

- Keep the animation claim in front: motion synthesis, simulation fidelity, character
  control, contact handling, deformation, crowd behavior, animation editing, or
  perceptual motion quality. If the novelty is a general learning algorithm, route away
  from SCA even if the system renders animated examples.
- Compare against current strong animation baselines and explain exactly what changes in the model, solver, controller, data, or authoring workflow.
- Isolate the claimed mechanism with ablations or controlled scene comparisons, and show the motion in video; do not rely on aggregate metrics alone.
- For learned methods, document data, compute, and model selection; for simulation, report time step, resolution, solver settings, and timings; show failure cases for both.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://computeranimation.org/instructions.html (read 2026-12-27). The site still shows **SCA 2026** (25th edition, Barcelona, July 8-10, 2026, already held); no SCA 2027 call is posted there.
- **Publication:** accepted full papers appear in the journal *Computer Graphics Forum* (2026: Volume 45, Issue 8), not in an ACM proceedings volume; they pass a second round of revision and review first. Posters (two pages, single-blind) go to the proceedings.
- **Length:** no strict maximum in 2026; up to 10 pages excluding references recommended, and needless length may lower scores. Eurographics LaTeX template; supplementary files up to 500 MB.
- **Review:** dual-anonymous with a rebuttal period (May 12-19 in 2026, after an April 17 paper deadline), following SIGGRAPH's anonymity policy; Eurographics rules on AI and LLM use apply, with possible desk rejection.
- The 2026 call also invited experimental and benchmark evaluations of existing methods, judged on design and insight rather than algorithmic novelty, and listed promising approaches that do not yet reach state-of-the-art performance as welcome.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, code/data expectations, rebuttal format, and camera-ready requirements.
- Confirm the portal: the Eurographics SRMv2 system in 2026.
- Check whether accepted papers require in-person presentation or separate registration, and which copyright form the journal uses.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at SCA, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle computer animation papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, AI-use, and supplementary-file requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Motion-quality or controllability claims backed only by still frames or a metric table.
- Missing animation baselines, or scenes, data, and parameters too thinly described to reproduce.
- Physical-accuracy or perceptual claims without a matching validation or study.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving SCA reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` for real-time rendering and interaction, `eurographics` for graphics beyond animation. `acm-siggraph` and `acm-siggraph-asia` are more selective: a step up, not a fallback.

**Broader or smaller:** `pacific-graphics` for general graphics, or ACM Motion, Interaction and Games (MIG, not in this roster), whose 2026 call covered character animation and took short papers of 4-6 pages (https://mig.siggraph.org/2026/papers.htm, read 2026-12-28; its deadline has passed). SCA's own two-page poster track suits early results.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGGRAPH/Eurographics Symposium on Computer Animation (SCA)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / supplementary video / rebuttal / second revision round
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
