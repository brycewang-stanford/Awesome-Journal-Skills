---
name: ieee-international-conference-on-robot-and-human-interactive-communication
description: Use when targeting IEEE International Conference on Robot and Human Interactive Communication (RO-MAN) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for human-robot communication.
---

# IEEE International Conference on Robot and Human Interactive Communication (RO-MAN)

## Conference positioning

IEEE International Conference on Robot and Human Interactive Communication (RO-MAN) is an annual IEEE conference on human-robot interaction, in its 36th edition in 2027. It covers robot-human communication, social behavior, assistive robotics, interaction design, and evaluation. It rewards a robot-interaction paper where communication behavior and human evidence are central. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names RO-MAN / IEEE International Conference on Robot and Human Interactive Communication as the target venue.
- A manuscript in robot-human communication needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, page-limit, human-study, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: robot-human communication, social behavior, assistive robotics, interaction design, and evaluation.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to RO-MAN's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Contribution hook to foreground: what the work shows about people and robots interacting. The 2027 theme is "Ethical, Affective, and Transparent HRI Across Cultures" (official home page, Wayback snapshot of 2026-12-24). An event listing (https://www.beri.net/events/ro-man-2027, read 2026-12-28) gives three matching topic groups: ethical, cultural, and human-centred; affective, social, and multimodal; and transparent, adaptive, and trustworthy robotics. Confirm the groups on the official site.
- Scope vocabulary to use naturally in the abstract and introduction: robot-human communication, social behavior, assistive robotics, interaction design, and evaluation.
- Official anchor domain: ro-man2027.ca for the 2027 edition (each edition has its own site). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in human-robot
  communication and the author can say why RO-MAN reviewers are the primary audience, not
  merely a convenient deadline.
- Closest roster neighbors to compare before final routing:
  `acm-ieee-international-conference-on-human-robot-interaction` (HRI),
  `ieee-rsj-international-conference-on-intelligent-robots-and-systems` (IROS). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  ro-man2027.ca.

## What distinguishes this venue from its closest siblings

- **What RO-MAN is.** The **IEEE** International Conference on **Robot and Human Interactive Communication** (36th edition in 2027) — social and cognitive human–robot interaction, dialogue, trust, and interaction studies.
- **vs ACM/IEEE HRI.** HRI is the other major HRI venue; differentiate by community and cycle, and send pure perception/control to ICRA/IROS.

## RO-MAN-specific routing detail

- Prefer RO-MAN when the contribution depends on human-robot communication, social signals, dialogue, trust calibration, assistive interaction, user study design, or interaction behavior.
- Route general robotics control/perception to ICRA/IROS/RSS when human interaction is not central.
- RO-MAN evidence should include participant protocol, interaction measures, robot behavior, communication failure cases, and ethical handling of human-subject context.

## Method & evidence bar

- Report hardware, simulation, environment, task distribution, reset procedure, and failure cases; embodied evidence must be inspectable.
- Compare against a meaningful interaction condition or control group; for a technical contribution, use robot-learning, planning, or control baselines under matched assumptions.
- Separate simulation gains from real-world transfer and quantify reliability, not only best-case success.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the interaction problem and who takes part in it before the algorithmic component.
- Use video or supplementary material only as allowed by the current anonymous-review policy.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://ro-man2027.ca/call-for-papers/ . The site refuses automated reads; read 2026-12-27 through a search rendering of the call and a Wayback snapshot of the home page (2026-12-24).
- Verified essentials for RO-MAN 2027 (University of Waterloo, Canada, August 23-27, 2027, hybrid), as of that date:
  - Regular and special-session papers are due March 5, 2027, with no extension; notification May 7. Late-breaking reports are due June 1. The same event listing also shows a "paper final submission deadline" of March 19, which the official home page does not mention; check the call before relying on it.
  - Review is now double-anonymized, and a paper that breaks anonymity is desk rejected. RO-MAN 2026 was single-blind, so do not reuse 2026 advice about author names.
  - Initial submission 6-8 pages including references; final version 6 pages, plus up to 2 at $100 each.
  - The call points to separate guidelines on anonymization and on large language models; their text was not read.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response stage, and camera-ready requirements.
- Review workflow and portal: PaperCept, with at least two reviewers per paper. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at RO-MAN, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle human-robot communication papers and explains the technical delta.
- [ ] The paper meets the current template, page limits, double-anonymization guidelines, LLM guidelines, and human-study ethics requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Simulation-only evidence for a claim about real robots.
- No clear task distribution, few trials, or missing failure analysis.
- A technical result that does not show what it changes in human-robot interaction.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving RO-MAN reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits better elsewhere: `acm-ieee-international-conference-on-human-robot-interaction` when the advance in HRI knowledge is broad and strongly evidenced, `ieee-international-conference-on-robotics-and-automation` or `ieee-rsj-international-conference-on-intelligent-robots-and-systems` when perception, planning, or control carries the paper. HRI and `robotics-science-and-systems` are not fallbacks.

If a study is still small or preliminary, use RO-MAN's late-breaking reports: the 2027 deadline (June 1) falls after paper notification (May 7).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Conference on Robot and Human Interactive Communication (RO-MAN)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / template / deadline / initial and final page limits / anonymization guidelines / LLM guidelines / human-study ethics / extra-page fee / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
