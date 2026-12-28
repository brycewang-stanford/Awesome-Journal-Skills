---
name: international-conference-on-automated-planning-and-scheduling
description: Use when targeting International Conference on Automated Planning and Scheduling (ICAPS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for planning and scheduling.
---

# International Conference on Automated Planning and Scheduling (ICAPS)

## Conference positioning

ICAPS is the annual conference on the theory, algorithms, and applications of planning and scheduling. It covers automated planning, scheduling, search, temporal reasoning, and decision processes. It rewards a planning paper with formal problem structure and empirical or theoretical planner evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICAPS / International Conference on Automated Planning and Scheduling as the target venue.
- A manuscript in automated planning needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, experiment-reporting, author-response, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: automated planning, scheduling, search, temporal reasoning, and decision processes.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICAPS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat ICAPS as automated planning and scheduling: search spaces, temporal/resource constraints, planners, heuristics, and benchmark domains are central. It is not a generic AI venue for any algorithmic paper.
- Contribution hook to foreground: a substantive contribution to planning or scheduling, explained in the abstract and introduction if the link is not obvious. The 2027 call names seven kinds: theoretical, algorithmic, modeling, position, tool, empirical/benchmark, and application papers.
- Official anchor domain: icaps-conference.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in planning and
  scheduling and the author can say why ICAPS reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `international-conference-on-principles-and-practice-of-constraint-programming` (CP), `integration-of-constraint-programming-artificial-intelligence-and-operations-research` (CPAIOR), `international-conference-on-principles-of-knowledge-representation-and-reasoning` (KR), `international-conference-on-autonomous-agents-and-multiagent-systems` (AAMAS). Break ties by contribution
  type, evidence shape, reviewer community, and the current official CFP from
  icaps-conference.org.

## ICAPS-specific routing detail

- Prefer ICAPS when the reusable contribution is a planner, scheduler, search heuristic, temporal/resource model, benchmark domain, or decision-process formulation, and the evidence shows planning/scheduling behavior rather than generic predictive accuracy.
- A planner evaluated on large operational data still belongs at ICAPS if the algorithmic insight is about search, constraints, schedules, or temporal plans.
- Compare with CPAIOR for hybrid AI/OR optimization, AAMAS for multi-agent planning, KR for representation/reasoning depth, and AAAI/IJCAI when the planning contribution is part of a broader AI method.

## Method & evidence bar

- Compare against current strong planners, schedulers, or solvers on the same domains and time limits, and explain exactly what changes in the model, heuristic, search, or learning component.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document domains and instances, planner settings, time and memory limits, coverage, plan quality, and failure cases; for theory papers give full proofs, and add training data and hyperparameters when a component is learned.
- For ICAPS, the evidence must support the venue-specific signature: a planning paper with formal problem structure and empirical or theoretical planner evidence.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call, newest edition: https://icaps27.icaps-conference.org/calls/cfp/ (ICAPS 2027, the 37th, Columbia, South Carolina, June 27 - July 2, 2027; read 2026-12-27). Its paper deadline (December 14, 2026) has passed; for later editions start from https://icaps-conference.org/.
- Verified for ICAPS 2027 only:
  - Long papers 8 pages, short papers 4 pages, plus pages for references; AAAI-27 author kit but ICAPS page limits; over-length papers are rejected without review.
  - Double-blind, one review round with an author response (February 19-23, 2027); notification March 19, 2027.
  - Reinforcement learning or other sequential decision making with no planning or search component is out of scope; a separate "Planning Under a Different Name" track takes work rooted in neighboring AI communities.
  - Reciprocal reviewing (at least one qualified author on the PC/SPC, or a self-nomination by the abstract deadline), at most 10 submissions per author, and in-person presentation.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: ICAPS 2027 uses EasyChair; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICAPS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle planning and scheduling papers and explains the technical delta.
- [ ] The paper satisfies the template, page-limit, and anonymity rules, and the main text gives hardware, time and memory limits, instance selection, and planner versions.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Reinforcement learning or other sequential decision making with no planning or search component (out of scope in the ICAPS 2027 call; compare the ML flagships instead).
- Missing planner baselines, hand-picked domains, or experiments that cannot be reproduced.
- Coverage or runtime gains with no explanation of why the method works.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ICAPS reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere, not easier: `aaai-conference-on-artificial-intelligence` / `international-joint-conference-on-artificial-intelligence` when planning is one part of a broader AI method, `international-conference-on-autonomous-agents-and-multiagent-systems` when the agents' interaction is the point.

If the paper falls short at ICAPS, compare `integration-of-constraint-programming-artificial-intelligence-and-operations-research` for scheduling and optimization work, or `european-conference-on-artificial-intelligence` for a broader AI readership. A complete result of narrow scope can be an ICAPS short paper, judged by the same standards.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Automated Planning and Scheduling (ICAPS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track / author kit / deadline / format / anonymity / experiment reporting / reciprocal reviewing / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
