---
name: acm-international-conference-on-multimedia-retrieval
description: Use when targeting ACM International Conference on Multimedia Retrieval (ICMR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for multimedia retrieval.
---

# ACM International Conference on Multimedia Retrieval (ICMR)

## Conference positioning

ACM International Conference on Multimedia Retrieval (ICMR) is a top computer-science conference venue for image/video/audio retrieval, cross-modal search, representation learning, and multimedia indexing. It rewards a retrieval-centered multimedia paper with ranking metrics and realistic media-search baselines. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICMR / ACM International Conference on Multimedia Retrieval as the target venue.
- A manuscript in image/video/audio retrieval needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: image/video/audio retrieval, cross-modal search, representation learning, and multimedia indexing.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICMR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat ICMR as a multimedia retrieval venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: image/video/audio retrieval, cross-modal search, representation learning, and multimedia indexing.
- Distinctive fingerprint for reviewer calibration: image, video, audio, retrieval, cross-modal, search, representation, learning, multimedia, indexing, venue-specific, contribution, icmr.
- Official anchor: https://sites.google.com/view/www-acmicmr-org (ICMR Steering Committee page; `www.icmr.cc` did not answer on 2026-12-27). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ICMR when the contribution is multimedia retrieval: cross-modal search, retrieval
  benchmarks, indexing, representation, or evaluation for multimedia collections.
- Compare ACM MM for broader multimedia, SIGIR for general IR, CVPR/ICCV/ECCV for vision
  methods, and ISBI/MICCAI for biomedical imaging.

## What distinguishes this venue from its closest siblings

- **What ICMR is.** The **ACM** International Conference on **Multimedia Retrieval** — retrieval/indexing across images, video, audio.
- **Real neighbors.** ACM Multimedia (SIGMM) and SIGIR (retrieval) — not medical-imaging venues.
- **Routing.** Multimedia retrieval here; text IR to SIGIR; general multimedia to ACM MM.

## ICMR-specific routing detail

- Prefer ICMR when retrieval or indexing is the research object: cross-modal search, media representation, ranking, query formulation, multimedia benchmarks, or retrieval evaluation.
- Route biomedical image acquisition, segmentation, reconstruction, or quantitative medical/biological imaging to ISBI/MICCAI/IPMI unless the task is general multimedia retrieval.
- ICMR evidence should include ranking metrics, retrieval baselines, media collection realism, query/user assumptions, and failure analysis across image/video/audio modalities.

## Method & evidence bar

- Use current vision baselines, strong ablations, dataset-specific protocols, and qualitative examples that reveal failure modes.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- For ICMR, the evidence must support the venue-specific signature: a retrieval-centered multimedia paper with ranking metrics and realistic media-search baselines.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the visual problem and the technical insight; then prove it across datasets, metrics, and ablations.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for regular papers, ICMR 2027 (17th edition, Singapore, June 7-10, 2027): https://www.icmr2027.org/cfc (read 2026-12-27).
- Verified essentials, ICMR 2027, as of that date:
  - Long and short papers due 31 January 2027 (AoE), notification 1 April 2027.
  - Long papers at most 8 pages and short papers at most 4 pages, each plus up to 2 pages of references only; no appendices in the paper; one optional anonymized supplementary file. ACM `sigconf` two-column format.
  - Double-blind. Each submission must nominate a qualified reviewer with a CMT account, and at most 5 submissions per author count across the technical and Brave New Ideas tracks.
  - ACM proceedings, open access (APC applies outside ACM Open institutions unless waived). The conference is hybrid.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Portal: Microsoft CMT for ICMR 2027 (`cmt3.research.microsoft.com/ACMICMR2027/`).
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICMR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle multimedia retrieval papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A thin architecture tweak with marginal gains and no analysis.
- Using non-comparable baselines, private data splits, or hidden external links that violate review policy.
- Ethics, consent, or biometric/medical claims handled as boilerplate rather than as real constraints.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ICMR reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses ICMR's bar, compare against `acm-international-conference-on-multimedia` / `acm-sigir-conference-on-research-and-development-in-information-retrieval` / `european-conference-on-information-retrieval` / `acm-international-conference-on-information-and-knowledge-management` / `winter-conference-on-applications-of-computer-vision`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM International Conference on Multimedia Retrieval (ICMR)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
