---
name: international-conference-on-computer-vision
description: Use when targeting IEEE/CVF International Conference on Computer Vision (ICCV) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer vision.
---

# IEEE/CVF International Conference on Computer Vision (ICCV)

## Conference positioning

The IEEE/CVF International Conference on Computer Vision (ICCV) is a computer-vision conference held every two years, in odd years, covering recognition, geometry, video, learning, datasets, and foundation models. It rewards a vision paper with a clearly new idea and broad evaluation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICCV / IEEE/CVF International Conference on Computer Vision as the target venue.
- A manuscript in computer vision needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: computer vision across recognition, geometry, video, learning, datasets, and foundation models.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICCV's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: for ICCV 2027, papers that appeared online on or after January 11, 2027 generally count as contemporaneous, and reviewers should not penalize a missing comparison with them. Any paper that influenced yours is prior work whatever its date and must be cited and discussed.
- Scope vocabulary to use naturally in the abstract and introduction: computer vision across recognition, geometry, video, learning, datasets, and foundation models.
- Official anchor domain: iccv.thecvf.com. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Route to ICCV when the advance is in computer vision itself and is backed by strong benchmarks
  and ablations.
- Compare CVPR and ECCV by current cycle and area fit, not acronym familiarity. Applications,
  medical vision, and datasets are all listed topics in the ICCV 2027 call; prefer a narrower venue
  only when the contribution is domain validation rather than vision.

## What distinguishes this venue from its closest siblings

- **What ICCV is.** The **IEEE/CVF International Conference on Computer Vision**, held **biennially in odd years**.
- **vs ECCV.** ECCV is the **even-year** European biennial counterpart (Springer); with annual **CVPR** they form the vision big-three.
- **Routing.** WACV is applied/winter, ACCV is the biennial, even-year venue anchored in the Asia-Pacific community; ICCV takes general vision work from any region.

## ICCV-specific routing detail

- Prefer ICCV when the evidence will be complete by the March deadline of an odd year; otherwise CVPR (every year) or ECCV (even years) comes sooner.
- Route graphics or visualization claims to SIGGRAPH/EuroVis-family venues when vision is not the main object.
- ICCV evidence should make benchmark protocol, method novelty, ablations, robustness, qualitative analysis, and limits of generalization visible.

## Method & evidence bar

- Use current vision baselines, strong ablations, dataset-specific protocols, and qualitative examples that reveal failure modes.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- For ICCV, the evidence must support the venue-specific signature: a vision paper with a clearly new idea and broad evaluation.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the visual problem and the technical insight; then prove it across datasets, metrics, and ablations.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call, newest edition: https://iccv.thecvf.com/Conferences/2027/CallForPapers (ICCV 2027, Hong Kong, October 3-7, 2027; posted December 26, 2026 and read 2026-12-27). The `iccv-skills` source map, last checked 2026-12-28, covers it.
- Verified for ICCV 2027 only, deadlines AoE:
  - Paper enrollment March 4, 2027 and submission March 11, 2027, both fixed with no extension; supplementary material March 18, 2027; rebuttal May 5-12, 2027; decisions June 9, 2027.
  - Submission on OpenReview; every co-author needs an up-to-date profile, and a new one made without an institutional email can take up to two weeks to activate.
  - All authors commit to serve as reviewers or area chairs when invited; exceptions need program-chair approval. A per-author submission limit may apply, with details due by February 1, 2027.
  - The 2027 Author Guidelines page still said "not yet available", so the 2027 page limit, template, and rebuttal format are unconfirmed.
- Newest published author guidelines: https://iccv.thecvf.com/Conferences/2025/AuthorGuidelines. Verified for ICCV 2025 only, a baseline and not 2027 policy:
  - 8 pages including figures and tables, extra pages for cited references only; over-length, non-anonymous, or off-template papers are rejected without review.
  - Double-blind on OpenReview with a one-page rebuttal PDF; paper and supplementary material shared one deadline (2027 separates them).
  - Every author had to be available as a reviewer unless exempt, and authors were capped at 25 submissions.
- For the full workflow install `iccv-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: ICCV 2027 uses OpenReview; wait for its own author kit rather than reusing the 2025 one.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICCV, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle CVPR, ICCV, and ECCV papers and explains the technical delta.
- [ ] The paper follows the current author kit and is anonymized, supplement included; every co-author has an active OpenReview profile and accepts the reviewing commitment.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A thin architecture tweak with marginal gains and no analysis.
- Using non-comparable baselines, private data splits, or hidden external links that violate review policy.
- Ethics, consent, or biometric/medical claims handled as boilerplate rather than as real constraints.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- Missing credit to a contemporaneous paper that did shape the work.

## Re-routing decision

- **Peers for another deadline, not a fallback:** `computer-vision-and-pattern-recognition` and `european-conference-on-computer-vision`.
- **Better fit elsewhere:** `winter-conference-on-applications-of-computer-vision` when the application carries the paper, `international-conference-on-3d-vision` for 3D work, `medical-image-computing-and-computer-assisted-intervention` when clinical validation does.
- **Less selective general vision:** `british-machine-vision-conference`, `asian-conference-on-computer-vision` (even years), or an ICCV workshop for a result that is one study short.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE/CVF International Conference on Computer Vision (ICCV)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / reviewer duty / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
