---
name: asian-conference-on-computer-vision
description: Use when targeting Asian Conference on Computer Vision (ACCV) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer vision.
---

# Asian Conference on Computer Vision (ACCV)

## Conference positioning

Asian Conference on Computer Vision (ACCV) is the biennial conference of the Asian Federation of Computer Vision (AFCV), covering all areas of computer vision and published in Springer LNCS. It suits a CV paper with a clear technical contribution, current baselines, and careful ablations. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ACCV / Asian Conference on Computer Vision as the target venue.
- A manuscript in computer vision needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, supplement, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: "all areas of computer vision and related topics" (2026 author guidelines), methods and applications alike; they ask for no regional topic.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ACCV's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the 2026 reviewer guidelines ask whether the paper is technically sound, makes a meaningful contribution, and supports its claims with adequate evidence. They tell reviewers not to mark a paper down only because it does not beat prior work on every metric.
- Contribution hook to foreground: a new research result, with claims no wider than the evidence. A clear statement of limitations counts in the paper's favor, and a dataset claimed as a contribution should be available by camera-ready.
- Scope vocabulary to use naturally in the abstract and introduction: the vision problem itself (recognition, geometry, video, 3D vision, or vision-language), not the region.
- Official anchor domain: accv2026.org (latest edition; the older accv-conf.org address did not answer on 2026-12-27). Quote annual rules only after opening the current edition's site and author guidelines.

## Close-neighbor routing guardrail

- Use this profile for a computer-vision paper of general interest. ACCV meets only every second year,
  so first check whether an earlier deadline elsewhere suits a finished paper better.
- Closest roster neighbors: `european-conference-on-computer-vision` (ECCV) and
  `british-machine-vision-conference` (BMVC) for general vision,
  `winter-conference-on-applications-of-computer-vision` (WACV) for applications, and
  `international-conference-on-3d-vision` (3DV) for 3D work.

## What distinguishes this venue from its closest siblings

- **What ACCV is.** The **Asian Conference on Computer Vision** (Asian Federation of Computer Vision) — the regional vision venue, biennial, anchored in the Asia-Pacific community.
- **vs WACV.** WACV (IEEE/CVF) is **applications-forward and held in winter**; route applied-systems vision there and general-vision work here.
- **vs CVPR/ICCV/ECCV.** These larger conferences have the same scope and a global community; ACCV is the AFCV's own conference.

## ACCV-specific routing detail

- Prefer ACCV when the paper is computer vision and the Asian vision community/cycle is the natural fit, especially for recognition, geometry, video, 3D, or vision-language work.
- Route application-forward vision work to WACV, and biomedical imaging to ISBI/MICCAI when domain validation is central.
- ACCV evidence should include vision baselines, dataset protocol, ablations, qualitative failure cases, and clear positioning against current vision literature.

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

- Official author guidelines: https://accv2026.org/submissions/author-guidelines/ (rules below checked against its December 15, 2026 Wayback Machine copy, because the live site can refuse automated reads). ACCV is biennial: ACCV 2026, the 18th edition, met in Osaka, December 14-18, 2026. No page for the following edition was found, so there is no open ACCV deadline to plan around.
- Verified essentials for ACCV 2026 (registration July 3, paper July 5, supplement July 8, 2026):
  - Length: 14 pages in Springer LNCS style including figures and tables, plus unlimited reference-only pages; no extra page at camera-ready.
  - Review: double-blind on OpenReview; an optional one-page rebuttal PDF; the author list cannot change between submission and camera-ready.
  - LLMs must not generate the submission or replace the authors' own contribution; limited language editing or formatting help is allowed. A submission generated or substantially produced by an LLM may be desk-rejected.
  - Accepted papers appear in CVF Open Access and in Springer LNCS post-conference proceedings; at least one author must register and the paper must be presented in person.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: OpenReview in 2026 (`afcv.org/ACCV/2026/Conference`); re-check for the next edition.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ACCV, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle computer vision papers and explains the technical delta.
- [ ] The paper fits the current limit (14 LNCS pages in 2026), is anonymous and self-contained without external links, and was not generated by an LLM.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A thin architecture tweak with marginal gains and no analysis.
- Using non-comparable baselines, private data splits, or hidden external links that violate review policy.
- Ethics, consent, or biometric/medical claims handled as boilerplate rather than as real constraints.
- Over-length or non-anonymous papers, dual submission, hidden prompts, external links that extend the paper, or LLM-generated text.
- A contribution framed for a neighboring field while giving ACCV reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `winter-conference-on-applications-of-computer-vision` when the value lies in an application, `international-conference-on-3d-vision` for 3D work only.

For a sound general paper that ACCV rejects, `british-machine-vision-conference` and `international-conference-on-pattern-recognition` are the realistic next stops. CVPR, ICCV, and ECCV share ACCV's scope but are not a fallback.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Asian Conference on Computer Vision (ACCV)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] author guidelines / deadline / format / anonymity / ethics / LLM policy / supplement / one-page rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
