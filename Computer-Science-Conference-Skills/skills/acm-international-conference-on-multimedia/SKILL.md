---
name: acm-international-conference-on-multimedia
description: Use when targeting ACM International Conference on Multimedia (ACM MM) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for multimedia.
---

# ACM International Conference on Multimedia (ACM MM)

## Conference positioning

ACM International Conference on Multimedia (ACM MM) is a top computer-science conference venue for multimedia retrieval, generation, multimodal learning, audio-video-language systems, and media applications. It rewards a multimodal or media paper where the contribution spans modalities and evaluation protocols. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ACM MM / ACM International Conference on Multimedia as the target venue.
- A manuscript in multimedia retrieval needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: multimedia retrieval, generation, multimodal learning, audio-video-language systems, and media applications.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ACM MM's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat ACM MM as a multimedia venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: multimedia retrieval, generation, multimodal learning, audio-video-language systems, and media applications.
- Distinctive fingerprint for reviewer calibration: multimedia, retrieval, generation, multimodal, learning, audio-video-language, media, applications, venue-specific, contribution, sigmm.
- Official anchor: https://www.sigmm.org/ (sponsoring SIG); the rules are on each edition's own site, `<year>.acmmm.org`. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in multimedia
  and the author can say why ACM MM reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `acm-
  international-conference-on-multimedia-retrieval` (ICMR), `computer-vision-and-pattern-
  recognition` (CVPR), `ieee-international-conference-on-acoustics-speech-and-signal-
  processing` (ICASSP), `acm-siggraph` (SIGGRAPH). Break
  ties by contribution type, evidence shape, reviewer community, and the current official CFP
  from that edition's acmmm.org site.

## What distinguishes this venue from its closest siblings

- **What ACM MM is.** **ACM Multimedia (SIGMM)** — multimedia broadly: vision **and** audio, language, multimodal systems, retrieval, and HCI, not a vision-only venue.
- **vs BMVC.** BMVC is a focused **machine-vision** conference; route multimodal/systems/media work here and pure 2D/3D vision there.
- **Routing.** Foreground the multimodal or systems contribution; a single-modality vision result usually fits a vision venue better.

## Method & evidence bar

- Use current vision baselines, strong ablations, dataset-specific protocols, and qualitative examples that reveal failure modes.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- For ACM MM, the evidence must support the venue-specific signature: a multimodal or media paper where the contribution spans modalities and evaluation protocols.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the visual problem and the technical insight; then prove it across datasets, metrics, and ablations.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for technical papers, ACM MM 2026 (34th edition, Rio de Janeiro, November 10-14, 2026; latest published call): https://2026.acmmm.org/site/cfp-guidelines.html (read for the ACM MM depth pack, whose source map was verified 2026-11-24).
- Edition status: ACM MM 2026 has met. ACM MM 2027 is 8-12 November 2027 in Hong Kong (https://2027.acmmm.org/, home page re-read 2026-12-27); no 2027 call for papers or deadlines were published.
- Verified essentials, ACM MM 2026, as of 2026-11-24:
  - 6 to 8 pages plus up to 2 pages of references only, ACM `sigconf` double column; overlength papers are desk-rejected. No appendix in the paper; optional supplement up to 50 MB.
  - Double-blind with a rebuttal; the Dataset, Open Source Software and Reproducibility tracks are not double-blind. Reviews and author responses become public on OpenReview after the process.
  - Every author needs a complete OpenReview profile, and at most 10 submissions per author count across the Technical, Brave New Ideas and Dataset tracks.
  - Open access with an APC for authors outside ACM Open institutions unless waived; on-site presentation only.
- For the full workflow install `acm-mm-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Portal: OpenReview for ACM MM 2026; confirm it again when the 2027 call opens.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ACM MM, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle multimedia papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A thin architecture tweak with marginal gains and no analysis.
- Using non-comparable baselines, private data splits, or hidden external links that violate review policy.
- Ethics, consent, or biometric/medical claims handled as boilerplate rather than as real constraints.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ACM MM reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses ACM MM's bar, compare against `computer-vision-and-pattern-recognition` / `international-conference-on-computer-vision` / `european-conference-on-computer-vision` / `winter-conference-on-applications-of-computer-vision`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM International Conference on Multimedia (ACM MM)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
