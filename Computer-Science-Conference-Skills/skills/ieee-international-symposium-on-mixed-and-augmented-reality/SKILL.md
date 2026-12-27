---
name: ieee-international-symposium-on-mixed-and-augmented-reality
description: Use when targeting IEEE International Symposium on Mixed and Augmented Reality (ISMAR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for mixed and augmented reality.
---

# IEEE International Symposium on Mixed and Augmented Reality (ISMAR)

## Conference positioning

IEEE International Symposium on Mixed and Augmented Reality (ISMAR) is a top computer-science conference venue for AR/MR systems, tracking, perception, interaction, displays, and immersive computing. It rewards an AR/MR paper with system evidence, user or perceptual validation, and deployment constraints. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ISMAR / IEEE International Symposium on Mixed and Augmented Reality as the target venue.
- A manuscript in AR/MR systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: AR/MR systems, tracking, perception, interaction, displays, and immersive computing.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ISMAR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat ISMAR as a mixed and augmented reality venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: AR/MR systems, tracking, perception, interaction, displays, and immersive computing.
- Distinctive fingerprint for reviewer calibration: tracking, perception, interaction, displays, immersive, computing, venue-specific, contribution, mixed, augmented, reality, ismar.
- Official anchor domain: ismar.net for the series; each call is on www.ieeeismar.net. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in mixed and
  augmented reality and the author can say why ISMAR reviewers are the primary audience, not
  merely a convenient deadline.
- Closest roster neighbors to compare before final routing: `ieee-conference-on-virtual-reality-
  and-3d-user-interfaces` (IEEE VR), `acm-symposium-on-virtual-reality-software-and-technology`
  (VRST), `acm-symposium-on-user-interface-software-and-technology` (UIST). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  www.ieeeismar.net.

## Method & evidence bar

- Clone-audit guardrail: ISMAR should not be treated as a vision, medical-imaging,
  or generic interface venue merely because cameras or displays appear in the
  system. Keep ISMAR only when AR, MR or VR is the research object (the 2027 call covers all three):
  tracking in situated environments, registration error, spatial perception,
  display/latency constraints, embodied interaction, or user performance inside
  an immersive workflow. If the novelty is segmentation, diagnosis, or a static
  image benchmark, compare MICCAI/CVPR/ISBI instead.
- Use current vision baselines, strong ablations, dataset-specific protocols, and qualitative examples that reveal failure modes.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- For ISMAR, the evidence must support the venue-specific signature: an AR/MR paper with system evidence, user or perceptual validation, and deployment constraints.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the visual problem and the technical insight; then prove it across datasets, metrics, and ablations.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://www.ieeeismar.net/2027/call-for-papers/ (read 2026-12-27); series home: https://ismar.net/
- Verified essentials for ISMAR 2027 (26th edition, Kobe, Japan, October 11-15, 2027), as of that date; the call marks its dates as tentative and says an extended version will follow:
  - Abstract due March 8 and paper March 15, 2027 (AoE).
  - One deadline and one review process for both IEEE TVCG journal papers and conference papers.
  - 4-9 pages plus 2 pages for references, anonymized, in the IEEE VGTC conference format; do not use the TVCG journal template.
  - ISMAR 2026 rules, to re-check for 2027: rebuttal before decisions, disclosure of generative AI use in the acknowledgments, ethics approval and informed consent reported for studies with participants, and a senior author who reviews at least three papers.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: PCS (Precision Conference) in 2026; re-check for 2027.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ISMAR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle mixed and augmented reality papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A thin architecture tweak with marginal gains and no analysis.
- Using non-comparable baselines, private data splits, or hidden external links that violate review policy.
- Ethics, consent, or biometric/medical claims handled as boilerplate rather than as real constraints.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ISMAR reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses ISMAR's bar, compare against `ieee-conference-on-virtual-reality-and-3d-user-interfaces` / `acm-symposium-on-virtual-reality-software-and-technology` / `acm-chi-conference-on-human-factors-in-computing-systems` / `computer-vision-and-pattern-recognition` (vision methods). Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Symposium on Mixed and Augmented Reality (ISMAR)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
