---
name: acm-siggraph-asia
description: Use when targeting ACM SIGGRAPH Asia (SIGGRAPH Asia) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer graphics.
---

# ACM SIGGRAPH Asia (SIGGRAPH Asia)

## Conference positioning

ACM SIGGRAPH Asia (SIGGRAPH Asia) is the ACM SIGGRAPH organization's annual late-year conference in the Asia-Pacific region, covering graphics, animation, rendering, geometry, simulation, and visual computing. It rewards a graphics paper with clear novelty and reproducible visual evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names SIGGRAPH Asia / ACM SIGGRAPH Asia as the target venue.
- A manuscript in graphics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, track-choice, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: graphics, animation, rendering, geometry, simulation, and visual computing.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to SIGGRAPH Asia's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: under the 2026 call, "the scientific excellence of the ideas is the predominant acceptance criterion". Reviewers were required only to read the paper and watch the main video (five minutes at most), so the main results belong there.
- Contribution hook to foreground: in 2026 a Journal Paper had to be complete and thoroughly tested; a Conference Paper could have shorter validation and fewer comparisons but still had to present novel research advancing computer graphics and interactive techniques.
- Official anchor domain: asia.siggraph.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in computer
  graphics and the author can say why SIGGRAPH Asia reviewers are the primary
  audience, not merely a convenient deadline.
- Closest roster neighbors to compare before final routing: `acm-siggraph` (SIGGRAPH), `eurographics` (Eurographics), `pacific-graphics` (Pacific Graphics),
  `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` (I3D). Break ties by contribution type, evidence shape,
  reviewer community, and the current official CFP from asia.siggraph.org.

## What distinguishes this venue from its closest siblings

- **Host rotation.** Held **across rotating Asia-Pacific cities** (Kuala Lumpur 2026, Tokyo 2027; Sydney hosted in 2023) in **November/December** under **ACM SIGGRAPH**.
- **Publication model.** Journal Papers form the SIGGRAPH Asia issue of ***ACM Transactions on Graphics* (TOG)**, mirroring the summer SIGGRAPH issue; Conference Papers appear in the SIGGRAPH Asia Conference Proceedings. The 2026 call let authors choose Journal-only or dual-track submission.
- **vs SIGGRAPH (North America).** Same family and acceptance bar, different region and season — route by **where and when**, not prestige.

## SIGGRAPH Asia-specific routing detail

- Prefer SIGGRAPH Asia when the manuscript targets the SIGGRAPH/TOG standard and the late-year Asia-Pacific cycle suits its timing or audience.
- Route to SIGGRAPH for the summer North American cycle and to vision venues when recognition metrics are the main contribution.
- A SIGGRAPH Asia paper should avoid fallback framing; make the graphics advance, evidence package, and cycle-specific submission plan explicit.

## Method & evidence bar

- Compare with current graphics baselines and show failure modes; add ablations and dataset protocols for learned methods, and timings plus error, convergence, or stability measures for rendering, geometry, and simulation.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the visual problem and the technical insight; then prove it with results, comparisons, and measurements suited to the technique.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Newest published call: https://asia.siggraph.org/2026/submissions/technical-papers/ (read 2026-12-27). Series page: https://asia.siggraph.org/
- **Edition status:** SIGGRAPH Asia 2026 (Kuala Lumpur, December 1-4, 2026) has met; its paper deadline was May 12, 2026. SIGGRAPH Asia 2027 returns to Tokyo (November 30-December 3, 2027); no 2027 Technical Papers call was found. The bullets below are **2026** rules.
- **Length:** Journal-only submissions had no limit; dual-track submissions at most 7 pages excluding references, plus at most two figures-only pages. SIGGRAPH 2027 has since moved to a single track with a nine-page Conference cap, so do not assume the 2026 rule carries over.
- **Review and format:** double-blind, four full reviews, 1,000-word plain-text rebuttal; `acmtog` double-column; generative-AI use that creates new content must be disclosed; one author presents in person.
- `siggraph-skills` covers the shared SIGGRAPH / TOG workflow.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: Linklings in 2026.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at SIGGRAPH Asia, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle computer graphics papers and explains the technical delta.
- [ ] The submission meets the current official rules on template, track and page limits, anonymity, and generative-AI disclosure.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A small variation on a known graphics technique with marginal gains and no analysis.
- Missing or unfair comparisons with the closest prior graphics work, or external links that violate review policy.
- Captured or generated human likenesses used without addressing consent and data provenance.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving SIGGRAPH Asia reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits but was rejected, `acm-siggraph` is a peer with the same bar for another cycle, not a fallback. Realistic fallbacks are `pacific-graphics` and `eurographics` for general graphics, `acm-siggraph-eurographics-symposium-on-computer-animation` for animation and simulation, and `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` for real-time work. Route to a vision venue such as `computer-vision-and-pattern-recognition` only when recognition benchmarks carry the claim; that is a better fit, not an easier one.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGGRAPH Asia (SIGGRAPH Asia)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / video and supplement / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
