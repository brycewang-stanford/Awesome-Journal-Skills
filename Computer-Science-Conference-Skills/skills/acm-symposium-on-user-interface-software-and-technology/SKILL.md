---
name: acm-symposium-on-user-interface-software-and-technology
description: Use when targeting ACM Symposium on User Interface Software and Technology (UIST) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for UI systems.
---

# ACM Symposium on User Interface Software and Technology (UIST)

## Conference positioning

ACM Symposium on User Interface Software and Technology (UIST) is a top computer-science conference venue for interactive techniques, input, prototyping tools, AR/VR interaction, fabrication, and UI engineering. It rewards a UI paper where the technical interaction system is novel and demonstrated through convincing usage. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names UIST / ACM Symposium on User Interface Software and Technology as the target venue.
- A manuscript in interactive techniques needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: interactive techniques, input, prototyping tools, AR/VR interaction, fabrication, and UI engineering.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to UIST's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat UIST as a UI systems venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: interactive techniques, input, prototyping tools, AR/VR interaction, fabrication, and UI engineering.
- Distinctive fingerprint for reviewer calibration: interactive, techniques, input, prototyping, tools, interaction, fabrication, engineering, venue-specific, contribution, uist.
- Official anchor domain: uist.acm.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in UI systems
  and the author can say why UIST reviewers are the primary audience, not merely a convenient
  deadline.
- Closest roster neighbors to compare before final routing: `acm-chi-conference-on-human-factors-in-computing-
  systems` (CHI), `acm-conference-on-designing-interactive-systems` (DIS), `acm-interactive-
  surfaces-and-spaces` (ISS), `acm-international-conference-on-tangible-embedded-and-embodied-
  interaction` (TEI), `acm-symposium-on-virtual-reality-software-and-technology` (VRST).
  Break ties by contribution type, evidence shape, reviewer community, and the current
  official CFP from uist.acm.org.

## Method & evidence bar

- Build the prototype far enough that the interaction technique or tool can be shown working and its central claim tested.
- Match the evaluation to the claim: technical measurement, comparison with an existing technique, demonstration of what the tool enables, or a user study. The Author Guide does not require a user study.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For UIST, the evidence must support the venue-specific signature: a UI paper where the technical interaction system is novel and demonstrated through convincing usage.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from the interaction limitation and show what users or developers cannot do with existing techniques.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official calls: https://uist.acm.org/2026/cfp/ and https://uist.acm.org/2026/author-guide/ (UIST 2026, Detroit, November 2-5, 2026, now past); next edition https://uist.acm.org/2027/ (Vienna, October 26-29, 2027). Source: the `uist-skills` depth pack's official source map, verified 2026-11-24; pages re-read 2026-12-27.
- Verified essentials, as of 2026-12-27:
  - UIST 2027 Papers deadlines: abstract March 31, full paper April 7, supplementary materials April 9, 2027. The pages at `/2027/cfp/` and `/2027/author-guide/` carry a 2027 title but still hold the UIST 2026 text and dates, so the limits below are UIST 2026 rules.
  - Length: 10 pages standard or 5 pages short in two-column `acmart` `[sigconf,review,anonymous]`, excluding references and appendices; acknowledgements count; over-length is a desk reject.
  - Review: anonymous submission through PCS; rebuttal of at most 5,000 characters. User studies are not required, but every claim needs evidence.
  - AI tools: the 2026 call asks authors to avoid generating content with AI agents such as LLMs; editing and checking the author's own text is allowed.
  - Fees: ACM open access; authors outside ACM Open institutions paid a subsidised 2026 APC of $250 (ACM/SIG member) or $350 (non-member).
- For the full workflow install `uist-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: the current ACM PCS/Precision Conference author guide and contribution-type policy.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at UIST, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle UI systems papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A claimed interaction capability that the prototype, video figure, or evaluation does not demonstrate.
- No positioning against the closest prior interaction techniques, devices, or toolkits.
- Reliance on appendices or supplementary material for content the main paper needs.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving UIST reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses UIST's bar, compare against `acm-chi-conference-on-human-factors-in-computing-systems` / `acm-conference-on-designing-interactive-systems` / `acm-international-conference-on-tangible-embedded-and-embodied-interaction` / `ieee-conference-on-virtual-reality-and-3d-user-interfaces`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Symposium on User Interface Software and Technology (UIST)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
