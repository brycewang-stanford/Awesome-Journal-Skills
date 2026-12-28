---
name: winter-conference-on-applications-of-computer-vision
description: Use when targeting IEEE/CVF Winter Conference on Applications of Computer Vision (WACV) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer vision applications.
---

# IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)

## Conference positioning

WACV is the annual IEEE/CVF winter conference on practical applications of computer vision and on innovative vision algorithms, datasets, and evaluation. It rewards a CV paper with solid validation and a real application or a clear algorithmic advance. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names WACV / IEEE/CVF Winter Conference on Applications of Computer Vision as the target venue.
- A manuscript in applied computer vision needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, track-choice, anonymity, Round 1 rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: applied computer vision, datasets, systems, and methods with practical evaluation.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to WACV's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: reviewers are told to welcome novel, brave applications even if they were not tested on many datasets, and to treat missing state-of-the-art accuracy as no reason for rejection by itself (2027 guidelines).
- Contribution hook to foreground: the test of the chosen track. Applications papers are judged on "systems-level innovation, novelty of the domain and comparative assessment"; Algorithms papers on algorithmic novelty and measured comparison with current alternatives; Evaluations & Datasets papers on whether they are scientifically correct and advance a part of vision.
- Scope vocabulary to use naturally in the abstract and introduction: applied computer vision, datasets, systems, and methods with practical evaluation.
- Official anchor domain: wacv.thecvf.com. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is in applied computer
  vision or practical vision algorithms and the author can say why WACV reviewers are the primary audience, not
  merely a convenient deadline.
- Closest roster neighbors to compare before final routing:
  `international-conference-on-computer-vision` (ICCV), `european-conference-on-computer-vision`
  (ECCV), `asian-conference-on-computer-vision` (ACCV), `british-machine-vision-conference`
  (BMVC). Break ties by contribution type, evidence shape, reviewer community, and the current
  official CFP from wacv.thecvf.com.

## What distinguishes this venue from its closest siblings

- **What WACV is.** The **IEEE/CVF Winter Conference on Applications of Computer Vision** — **applications-forward**, held in **winter**, with separate Applications and Algorithms tracks, joined in 2027 by an Evaluations & Datasets track.
- **vs ACCV.** ACCV is a biennial **general-vision** venue anchored in the Asia-Pacific community; choose WACV for applied/deployment-oriented contributions.
- **vs CVPR/ICCV/ECCV.** Same IEEE/CVF family as CVPR/ICCV; WACV rewards applied robustness and real-world systems rather than only headline novelty.

## WACV-specific routing detail

- Prefer WACV when the contribution is application-oriented computer vision with strong empirical evaluation, practical tasks, datasets, or systems, or an algorithm paper for its Algorithms track, which is judged on algorithmic novelty.
- Route Asian community/cycle fit to ACCV, flagship vision contributions to CVPR/ICCV/ECCV, and graphics/visualization results to SIGGRAPH/EuroVis-family venues when vision is not the core.
- WACV evidence should make application setting, deployment assumptions, dataset realism, baselines, and failure analysis visible.

## Method & evidence bar

- Use current vision baselines, strong ablations, dataset-specific protocols, and qualitative examples that reveal failure modes.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the visual problem and the technical insight; then prove it across datasets, metrics, and ablations.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official author guidelines, newest edition: https://wacv.thecvf.com/Conferences/2027/AuthorGuides (WACV 2027, Florida, January 4-8, 2027; rules verified 2026-12-27 in the WACV depth pack's source map). Both 2027 rounds are decided and no WACV 2028 page was published.
- Verified for WACV 2027 only:
  - At most 8 pages including figures and tables; extra pages for cited references only. Overlength, off-template, or non-anonymous papers are rejected without review.
  - Two rounds: Round 1 ends in accept, revise and resubmit, or reject; a Round 1 reject may not return in Round 2. A revised paper needs a one-page rebuttal, and new Round 2 papers get none.
  - The optional supplement was due two days after the paper and may not add new datasets or an improved method.
  - Each accepted paper needs an in-person author registration.
- For the full workflow install `wacv-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, Round 1 rebuttal format, and camera-ready requirements.
- Confirm the review workflow and portal: WACV 2027 used OpenReview, with a separate group per round, and double-blind review.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at WACV, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle computer vision applications papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, and human-data ethics requirements; a revised Round 1 paper includes its one-page rebuttal.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A thin architecture tweak with marginal gains and no analysis.
- Using non-comparable baselines, private data splits, or hidden external links that violate review policy.
- Ethics, consent, or biometric/medical claims handled as boilerplate rather than as real constraints.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving WACV reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `international-conference-on-3d-vision` for 3D work, `medical-image-computing-and-computer-assisted-intervention` when clinical validation carries the claim. CVPR, ICCV, and ECCV are more selective, not a fallback.

**If the paper misses WACV's bar:** `british-machine-vision-conference` or `asian-conference-on-computer-vision` for an algorithm paper whose application is secondary, `international-conference-on-pattern-recognition` for sound work of smaller scope, or a vision workshop.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / round / track / format / anonymity / ethics / AI-use / supplement / Round 1 rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
