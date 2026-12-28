---
name: acm-ieee-international-conference-on-human-robot-interaction
description: Use when targeting ACM/IEEE International Conference on Human-Robot Interaction (HRI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for human-robot interaction.
---

# ACM/IEEE International Conference on Human-Robot Interaction (HRI)

## Conference positioning

The ACM/IEEE International Conference on Human-Robot Interaction (HRI) is the annual conference for basic and applied research on how people and robots interact. It rewards an HRI paper with a clear interaction contribution and, where it reports a study, sound study design. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names HRI / ACM/IEEE International Conference on Human-Robot Interaction as the target venue.
- A manuscript in human-robot interaction needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: human-robot interaction, social robotics, collaborative robots, trust, evaluation, and field studies.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to HRI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the chosen track decides the subcommittee. A new algorithm, model, or component goes to Technical, integration measured at system level to Systems, and knowledge gained from a study with people to User Studies.
- Contribution hook to foreground: one type of knowledge contribution, matched to one of the five tracks, with claims the evaluation supports. A Technical paper with no physical robot must also describe a "pathway to deployment" (2027 call).
- Scope vocabulary to use naturally in the abstract and introduction: human-robot interaction, social robotics, collaborative robots, trust, evaluation, and field studies.
- Official anchor domain: humanrobotinteraction.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Use this profile when the paper would lose its main claim if the interaction between people and
  robots were taken out.
- Closest neighbors to compare before final routing:
  `ieee-international-conference-on-robot-and-human-interactive-communication` (RO-MAN),
  `acm-chi-conference-on-human-factors-in-computing-systems` (CHI),
  `ieee-rsj-international-conference-on-intelligent-robots-and-systems` (IROS), and
  `robotics-science-and-systems` (RSS). Check the current call on humanrobotinteraction.org.

## What distinguishes HRI from its closest siblings

- **HRI vs CoRL:** choose HRI when the scientific claim depends on human behavior,
  collaboration quality, trust, explainability, teleoperation, or social/ethical interaction
  evidence; choose CoRL when the primary contribution is a learning algorithm or policy that
  can be judged without a human-study contribution.
- **HRI vs RO-MAN:** choose HRI for research that advances interaction theory,
  evaluation methods, or technical HRI systems; choose RO-MAN when the contribution is more
  communication-centric or applied. Late-breaking work also has a home at HRI itself, in its
  Late-Breaking Reports track.
- **HRI vs ICRA/IROS/RSS:** choose HRI when user evidence and interaction framing are central;
  choose the broader robotics venues when the paper's novelty is robotics hardware, planning,
  perception, control, or system performance independent of human-facing evaluation.

## Method & evidence bar

- Match the evidence to the track. For studies with human participants the 2027 call requires demographics and sampling, data collection and analysis methods, study environment, any Wizard-of-Oz setup, and the robot platform with its level of autonomy.
- Theory papers are not expected to have user studies; they need a clear, well-argued contribution to how HRI is understood.
- For Technical and Systems papers, choose an evaluation that supports the claim: the 2027 call accepts proofs, proof-of-concept demonstrations, simulation, component tests, and user studies for technical work. Where a robot or simulation is used, report the setup, reliability, and failure cases, and separate simulated from real-robot results.
- For HRI, the evidence must support the venue-specific signature: a clear interaction contribution and, where a study is reported, sound study design.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the interaction question and who it matters to, before the robot platform or algorithm.
- Optional supplements are up to three anonymized files (a 3-minute video, appendices, artifacts); they may not be used to get around the page limit (2027 call).
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official full-papers call, HRI 2027 (22nd edition, Santa Clara, March 8-12, 2027): https://humanrobotinteraction.org/2027/full-papers/ (read for the HRI depth pack, whose source map was verified 2026-12-27).
- Verified essentials, HRI 2027, as of that date:
  - The full-paper deadline has passed (abstract September 11, paper September 18, 2026). HRI 2028 is announced for Sapporo, March 13-17, 2028, but no 2028 call, deadline or format is published.
  - Five full-paper tracks, each with its own subcommittee: User Studies, Technical, Design, Theory and Methods, Systems.
  - Up to 8 pages excluding references, ACM `sigconf` double column; no appendices in the main document; longer papers are desk-rejected.
  - Double-blind, with a text-only rebuttal of up to 5000 characters; authors are asked not to post the paper online (arXiv included) until the final notification; studies with human participants need an ethical approval statement, or an explanation of why no review was conducted.
- For the full workflow install `hri-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Portal: PCS (`new.precisionconference.com`) for HRI 2027; confirm it again when the HRI 2028 call opens.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at HRI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle human-robot interaction papers and says what this one adds.
- [ ] The PDF is `sigconf`, within 8 pages plus references, fully anonymized (supplements included), and carries the ethics statement if people took part.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A robotics result with no human or interaction question.
- A user study that is underpowered, poorly matched to the claim, or missing its ethical approval statement (or the explanation of why no review was conducted).
- Simulation-only evidence for a claim about real robots.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving HRI reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `acm-chi-conference-on-human-factors-in-computing-systems` when the insight is about people and technology in general; `ieee-international-conference-on-robotics-and-automation` or `ieee-rsj-international-conference-on-intelligent-robots-and-systems` when the robot capability is the result.
- **Broader or smaller-scope options:** `ieee-international-conference-on-robot-and-human-interactive-communication`; HRI's own Short Contributions (datasets, code, replication; 4 pages in 2027); or its Late-Breaking Reports for early results. The 2027 deadlines of both HRI tracks have passed (October 1 and December 8, 2026).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM/IEEE International Conference on Human-Robot Interaction (HRI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track / author kit / deadlines / format / anonymity / ethics statement / supplements / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
