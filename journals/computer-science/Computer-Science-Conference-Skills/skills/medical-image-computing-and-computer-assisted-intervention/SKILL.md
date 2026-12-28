---
name: medical-image-computing-and-computer-assisted-intervention
description: Use when targeting International Conference on Medical Image Computing and Computer Assisted Intervention (MICCAI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for medical imaging AI.
---

# International Conference on Medical Image Computing and Computer Assisted Intervention (MICCAI)

## Conference positioning

International Conference on Medical Image Computing and Computer Assisted Intervention (MICCAI) is the annual conference of the MICCAI Society, covering medical image analysis, image-guided intervention, computational anatomy, and clinical AI validation. It rewards a medical imaging paper with clinical-task grounding, robust validation, and careful claims about utility. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names MICCAI / International Conference on Medical Image Computing and Computer Assisted Intervention as the target venue.
- A manuscript in medical image analysis needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: medical image analysis, image-guided intervention, computational anatomy, and clinical AI validation.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to MICCAI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: say which of the call's two kinds the paper is. A methodological work must show innovation over the state of the art, and proof-of-concept validation can be enough; an application study shows the clinical value of existing techniques and is assessed on experimental design, soundness, and prior similar studies.
- Contribution hook: reviewers are asked whether the topic is clinically significant, whether the data reflect the range of patients and disease, and whether results carry uncertainty measures and proper statistics. High clinical impact may outweigh modest methodological novelty (https://conferences.miccai.org/2027/en/REVIEWER-GUIDELINES.html).
- Scope vocabulary to use naturally in the abstract and introduction: medical image analysis, image-guided intervention, computational anatomy, and clinical AI validation.
- Official anchor domains: www.miccai.org (the MICCAI Society) and conferences.miccai.org (the edition sites that carry the call). Quote annual rules only after opening the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the medical imaging or intervention problem shapes the method or the evaluation, not when a medical dataset is one more benchmark.
- Closest neighbors to compare: `ieee-international-symposium-on-biomedical-imaging` (ISBI), `machine-learning-for-health` (ML4H), `conference-on-health-inference-and-learning` (CHIL), `computer-vision-and-pattern-recognition` (CVPR).

## Method & evidence bar

- Use current vision baselines, strong ablations, dataset-specific protocols, and qualitative examples that reveal failure modes.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- For MICCAI, the evidence must support the venue-specific signature: a medical imaging paper with clinical-task grounding, robust validation, and careful claims about utility.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the clinical or imaging problem and the technical insight; then prove it across datasets, metrics, and ablations.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put every result in the main paper: the 2027 supplement takes video only, not proofs or extra results.

## Official-cycle checklist

- Official author guidelines: https://conferences.miccai.org/2027/en/PAPER-SUBMISSION-GUIDELINES.html (read 2026-12-27). MICCAI 2027, the 30th edition, is in Auckland, New Zealand, September 27 - October 1, 2027.
- **Dates (23:59 Pacific):** intention-to-submit February 11, 2027 (required, with title, abstract, author list, domain conflicts, and subject areas); full paper and supplement February 25; reviews and early decisions May 6; rebuttal May 7-13; final decisions June 11.
- **Length:** up to 8 pages of text, figures, tables, conclusion, and acknowledgments, plus up to 2 pages of references, in the unmodified MICCAI 2027 template; declare the origin and license of all data. Overlength or altered layout is desk-rejected.
- **Supplement:** video files only. No PDF appendix, proofs, or extra results; the one PDF exception is an anonymized copy of your own cited, unpublished paper.
- **Review:** double-blind on CMT. At least one qualified author must review, and each reviewer can represent only one paper (an Area Chair, up to three). A designated reviewer without a recent MICCAI invitation must apply by February 11, 2027; a paper with no reviewing author and no exemption is desk-rejected. Rebuttals may not add new results (https://conferences.miccai.org/2027/en/THE-MICCAI-REVIEW-PROCESS.html). Unverifiable references or hidden text also mean desk rejection.
- Accepted papers are presented in person; reviews and rebuttals of accepted papers are published.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: CMT, for both the intention-to-submit and the full paper.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at MICCAI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle medical imaging AI papers and explains the technical delta.
- [ ] The paper is anonymous and inside the page limits, states the origin and license of all data, has a qualified reviewing author or an exemption, and leaves nothing essential to the video-only supplement.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A thin architecture tweak with marginal gains and no analysis.
- Using non-comparable baselines, private data splits, or hidden external links that violate review policy.
- Ethics, consent, data-license, or clinical claims handled as boilerplate rather than as real constraints.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving MICCAI reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `computer-vision-and-pattern-recognition` when the advance is in vision and medicine only supplies the data, `machine-learning-for-health` or `conference-on-health-inference-and-learning` for clinical machine learning beyond imaging.
- **Sound but short of MICCAI's bar:** `ieee-international-symposium-on-biomedical-imaging` (ISBI, four-page papers), MIDL (outside this bundle) for deep learning on medical images, or a MICCAI satellite workshop for early or narrow results.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Medical Image Computing and Computer Assisted Intervention (MICCAI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / video-only supplement / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
