---
name: international-symposium-on-distributed-autonomous-robotic-systems
description: Use when targeting International Symposium on Distributed Autonomous Robotic Systems (DARS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for multi-robot systems.
---

# International Symposium on Distributed Autonomous Robotic Systems (DARS)

## Conference positioning

International Symposium on Distributed Autonomous Robotic Systems (DARS) is a biennial, single-track symposium on distributed and multi-robot systems, with proceedings in Springer Proceedings in Advanced Robotics. It covers multi-robot coordination, swarm robotics, decentralized control, and autonomy. It rewards a multi-robot paper with scalable coordination evidence and clear autonomy assumptions. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names DARS / International Symposium on Distributed Autonomous Robotic Systems as the target venue.
- A manuscript in distributed robotics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, format, cycle-timing, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: distributed robots, multi-robot coordination, swarm robotics, decentralized control, and autonomy.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to DARS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Contribution hook to foreground: an advance in the theory, algorithms, architecture, or application of distributed autonomous robotics. The DARS 2026 topic list (https://kuralab.github.io/dars2026/, read 2026-12-28) includes swarm and modular robots, multi-robot planning, learning, and perception, distributed manipulation and decision making, human-swarm interaction, and performance metrics for multi-robot systems. Neither that page nor the call states review criteria.
- Scope vocabulary to use naturally in the abstract and introduction: distributed robots, multi-robot coordination, swarm robotics, decentralized control, and autonomy.
- Official anchor domain: kuralab.github.io/dars2026. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in multi-robot
  systems and the author can say why DARS reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `ieee-rsj-international-conference-on-intelligent-robots-and-systems` (IROS), `ieee-international-conference-on-robotics-and-automation` (ICRA), `international-conference-on-autonomous-agents-and-multiagent-systems` (AAMAS). Break ties by contribution type,
  evidence shape, reviewer community, and the current official CFP from
  kuralab.github.io/dars2026.

## DARS-specific routing detail

- Prefer DARS when the contribution is distributed autonomous robotic systems: multi-robot coordination, swarms, decentralized control, field teams, communication, or collective autonomy.
- Route general robotics results to ICRA/IROS/RSS when distributed autonomy is not central.
- DARS evidence should include team size, communication assumptions, decentralization, coordination failure modes, scalability, and real or realistic multi-robot trials.

## Method & evidence bar

- Report hardware, simulation, environment, task distribution, reset procedure, and failure cases; embodied evidence must be inspectable.
- Compare against meaningful robot-learning, planning, or control baselines under matched assumptions.
- Separate simulation gains from real-world transfer and quantify reliability, not only best-case success.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the robot task and system constraint before the algorithmic component.
- Supply video as a link in the manuscript or as an upload, not embedded in the file (2026 rule).
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Newest published call: https://kuralab.github.io/dars2026/cfp.html (read 2026-12-27). Each edition has its own site.
- **Biennial, single-track.** DARS 2026 (18th, Tokyo, October 26-29, 2026) has met; full papers closed April 24, 2026. No call for a later edition was found on 2026-12-27, so compare an annual venue if the paper cannot wait. The bullets below are **2026** rules.
- **Length and format:** 12 pages excluding references, with up to two extra pages at JPY 20,000 each; Springer Proceedings in Advanced Robotics (SPAR) style using `llncs.cls`.
- **Other tracks:** a 2-page abstract, references included, for late-breaking results and demos; these are not in the proceedings.
- The call does not state whether review is anonymous; ask the organizers.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response stage, and camera-ready requirements.
- Confirm the portal: EasyChair in 2026.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at DARS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle multi-robot systems papers and explains the technical delta.
- [ ] The paper meets the current SPAR template, page limit, and video rules, and the anonymity policy has been confirmed with the organizers.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Simulation-only evidence for a claim about real robots.
- No clear task distribution, few trials, or missing failure analysis.
- A learning curve without robot-specific insight or system integration.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving DARS reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits better elsewhere, or cannot wait for the next edition: `ieee-international-conference-on-robotics-and-automation` and `ieee-rsj-international-conference-on-intelligent-robots-and-systems` take multi-robot work every year; `international-conference-on-autonomous-agents-and-multiagent-systems` suits coordination algorithms whose claims do not depend on robots. `robotics-science-and-systems` and `conference-on-robot-learning` are not fallbacks.

Early results can go to the DARS late-breaking or demo session as a 2-page abstract, which stays out of the proceedings; in 2026 it was due (August 15) after full-paper notification (July 14).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Symposium on Distributed Autonomous Robotic Systems (DARS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] next edition and its site / CFP / SPAR template / deadline / page limit and extra-page fee / anonymity (not stated in 2026) / video rules / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
