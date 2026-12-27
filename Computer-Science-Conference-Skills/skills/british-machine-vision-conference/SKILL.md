---
name: british-machine-vision-conference
description: Use when targeting British Machine Vision Conference (BMVC) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer vision.
---

# British Machine Vision Conference (BMVC)

## Conference positioning

British Machine Vision Conference (BMVC) is a top computer-science conference venue for vision, pattern recognition, learning, and visual computing with BMVA community focus. It rewards a technically sound CV paper where the contribution is clear to specialist reviewers. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names BMVC / British Machine Vision Conference as the target venue.
- A manuscript in vision needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: vision, pattern recognition, learning, and visual computing with BMVA community focus.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to BMVC's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat BMVC as a computer vision venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: vision, pattern recognition, learning, and visual computing with BMVA community focus.
- Distinctive fingerprint for reviewer calibration: vision, pattern, recognition, learning, visual, computing, bmva, community, focus, venue-specific, contribution, bmvc.
- Official anchor domain: bmvc2027.bmva.org for the next edition (each edition has its own `bmvcYYYY.bmva.org` site). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in computer
  vision and the author can say why BMVC reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `winter-conference-on-applications-
  of-computer-vision` (WACV), `asian-conference-on-computer-vision` (ACCV), `international-
  conference-on-3d-vision` (3DV), `ieee-international-symposium-on-biomedical-imaging` (ISBI).
  Break ties by contribution type, evidence shape, reviewer community, and the current
  official CFP from bmvc2027.bmva.org.

## What distinguishes this venue from its closest siblings

- **What BMVC is.** The **British Machine Vision Conference** (BMVA) — a focused, largely single-track **machine-vision** venue in the UK.
- **vs ACM MM.** ACM Multimedia (SIGMM) spans audio/language/systems multimedia; bring vision-centric work here, multimodal/media-systems work there.
- **vs CVPR/ICCV/ECCV.** BMVC is a strong vision venue below the flagships; route by cycle and the maturity/scope of the vision contribution.

## BMVC-specific routing detail

- Prefer BMVC when the contribution is a general computer-vision or pattern-recognition result with clean baselines, ablations, and specialist CV relevance, especially when the work does not need a 3D-only audience.
- Use 3DV only when geometry, reconstruction, depth, neural rendering, scene representation, or embodied 3D perception is central to the claim; a 2D recognition or visual-learning paper with incidental depth data is usually BMVC/WACV/ACCV territory.
- Compare with WACV/ACCV for broader vision cycles, ISBI for biomedical imaging, ACM MM for multimodal media, and the CVPR/ICCV/ECCV tier when the contribution has flagship breadth and maturity.

## Method & evidence bar

- Use current vision baselines, strong ablations, dataset-specific protocols, and qualitative examples that reveal failure modes.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- For BMVC, the evidence must support the venue-specific signature: a technically sound CV paper where the contribution is clear to specialist reviewers.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the visual problem and the technical insight; then prove it across datasets, metrics, and ablations.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official pages: next edition https://bmvc2027.bmva.org/ (38th BMVC, Bath, September 13-16, 2027; all paper dates still "TBC"); latest published rules https://bmvc2026.bmva.org/calls/call-for-papers/ and https://bmvc2026.bmva.org/authors/author-guidelines/ (all read 2026-12-27).
- Verified essentials for BMVC 2026 (Lancaster, November 23-26, 2026; abstract due May 22, paper and supplement May 29, 2026):
  - Length: 14 pages in the BMVC template including figures and tables, references excluded.
  - Review: double-blind on OpenReview, at least three reviewers, with a rebuttal period; authors commit to reviewing a proportional number of papers.
  - Dual submission: no work with 20 percent or more overlap under review elsewhere; arXiv preprints are not prior publication.
  - At least one author registers and attends; BMVA publishes the proceedings and authors keep copyright.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: OpenReview in 2026; re-check for 2027.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at BMVC, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle computer vision papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A thin architecture tweak with marginal gains and no analysis.
- Using non-comparable baselines, private data splits, or hidden external links that violate review policy.
- Ethics, consent, or biometric/medical claims handled as boilerplate rather than as real constraints.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving BMVC reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses BMVC's bar, compare against `computer-vision-and-pattern-recognition` / `international-conference-on-computer-vision` / `european-conference-on-computer-vision` / `winter-conference-on-applications-of-computer-vision`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] British Machine Vision Conference (BMVC)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
