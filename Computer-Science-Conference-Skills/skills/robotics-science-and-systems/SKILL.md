---
name: robotics-science-and-systems
description: "Use when targeting Robotics: Science and Systems (RSS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for robotics flagship."
---

# Robotics: Science and Systems (RSS)

## Conference positioning

Robotics: Science and Systems (RSS) is a top computer-science conference venue for robotics science, algorithms, perception, manipulation, control, learning, and theory for robots. It rewards a robotics paper with concentrated scientific novelty and rigorous embodied evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names RSS / Robotics: Science and Systems as the target venue.
- A manuscript in robotics science needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: robotics science, algorithms, perception, manipulation, control, learning, and theory for robots.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to RSS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as embodied-systems researchers. Hardware, simulation, task distributions, and failure rates matter more than a clean curve alone.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: robotics science, algorithms, perception, manipulation, control, learning, and theory for robots.
- Distinctive fingerprint for reviewer calibration: robotics, algorithms, perception, manipulation, control, learning, theory, robots, venue-specific, contribution, flagship, roboticsconference.
- Official anchor domain: roboticsconference.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in robotics
  flagship and the author can say why RSS reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `ieee-international-conference-on-
  robotics-and-automation` (ICRA), `ieee-rsj-international-conference-on-intelligent-robots-
  and-systems` (IROS), `acm-ieee-international-conference-on-human-robot-interaction` (HRI),
  `ieee-international-conference-on-robot-and-human-interactive-communication` (RO-MAN). Break
  ties by contribution type, evidence shape, reviewer community, and the current official CFP
  from roboticsconference.org.

## What distinguishes this venue from its closest siblings

- **Format.** **Single-track and highly selective**, foundations/algorithmic-model forward — the deliberate contrast to the larger multi-track IEEE robotics venues **ICRA** (IEEE RAS) and **IROS** (IEEE/RSJ).
- **Center of gravity.** Conceptual and algorithmic robotics contributions where the model or analysis is the result; hardware is evidence, not the headline.
- **Routing.** Integrated-system or application breadth usually fits ICRA/IROS better; reserve RSS for results whose generality a single-track audience will reward.

## Method & evidence bar

- Report hardware, simulation, environment, task distribution, reset procedure, and failure cases; embodied evidence must be inspectable.
- Compare against meaningful robot-learning, planning, or control baselines under matched assumptions.
- Separate simulation gains from real-world transfer and quantify reliability, not only best-case success.
- For RSS, the evidence must support the venue-specific signature: a robotics paper with concentrated scientific novelty and rigorous embodied evidence.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the robot task and system constraint before the algorithmic component.
- Use video or supplementary material only as allowed by the current anonymous-review policy.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://roboticsconference.org/information/cfp/ (re-read 2026-12-27; the `rss-skills` source map has more detail).
- **RSS 2027 (Athens, July 6-11, 2027) is closed to new papers:** the Stage 1 Extended Abstract was due December 4, 2026. No later edition's call was found.
- **New two-stage process:** Stage 1 is a semi-complete paper of at most 5 content pages plus 1 page of references, with no supplement. Papers that pass get a rebuttal (due February 12, 2027); those that pass again on February 26 get an Extension Charter and submit a final paper of at most 8 pages excluding references by April 16, 2027.
- **Review:** anonymized submissions on OpenReview, with no links to external websites; even anonymous links are discouraged and are not reviewed at Stage 1. Reviews of accepted papers are published with reviewer names. Hallucinated references may be desk-rejected; disclosing AI use is encouraged, not mandatory.
- Proceedings are free online at https://www.roboticsproceedings.org/. For the full workflow install `rss-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: OpenReview; every author needs an account.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at RSS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle robotics flagship papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Simulation-only evidence for a claim about real robots.
- No clear task distribution, few trials, or missing failure analysis.
- A learning curve without robot-specific insight or system integration.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving RSS reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses RSS's bar, compare against `ieee-international-conference-on-robotics-and-automation` / `ieee-rsj-international-conference-on-intelligent-robots-and-systems` / `conference-on-robot-learning` / `acm-ieee-international-conference-on-human-robot-interaction`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Robotics: Science and Systems (RSS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
