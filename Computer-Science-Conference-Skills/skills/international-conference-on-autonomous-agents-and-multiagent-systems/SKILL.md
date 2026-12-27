---
name: international-conference-on-autonomous-agents-and-multiagent-systems
description: Use when targeting International Conference on Autonomous Agents and Multiagent Systems (AAMAS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for agents and multiagent systems.
---

# International Conference on Autonomous Agents and Multiagent Systems (AAMAS)

## Conference positioning

International Conference on Autonomous Agents and Multiagent Systems (AAMAS) is a top computer-science conference venue for autonomous agents, multiagent learning, game-theoretic interaction, auctions, negotiation, and coordination. It rewards a paper where agent interaction, incentives, or decentralized decision-making is the main object. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names AAMAS / International Conference on Autonomous Agents and Multiagent Systems as the target venue.
- A manuscript in autonomous agents needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: autonomous agents, multiagent learning, game-theoretic interaction, auctions, negotiation, and coordination.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to AAMAS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat AAMAS as a agents and multiagent systems venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: autonomous agents, multiagent learning, game-theoretic interaction, auctions, negotiation, and coordination.
- Distinctive fingerprint for reviewer calibration: autonomous, agents, multiagent, learning, game-theoretic, interaction, auctions, negotiation, coordination, venue-specific, contribution, aamas-conference.
- Official anchors: IFAAMAS (ifaamas.org) and the edition's own conference site. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in agents and
  multiagent systems and the author can say why AAMAS reviewers are the primary audience, not
  merely a convenient deadline.
- Closest roster neighbors to compare before final routing: `international-conference-on-
  automated-planning-and-scheduling` (ICAPS), `international-conference-on-principles-of-
  knowledge-representation-and-reasoning` (KR), `international-conference-on-principles-and-
  practice-of-constraint-programming` (CP), `integration-of-constraint-programming-artificial-
  intelligence-and-operations-research` (CPAIOR). Break ties by contribution type, evidence
  shape, reviewer community, and the current official CFP from the edition's own
  conference site.

## AAMAS-specific routing detail

- Prefer AAMAS when the main object is agent interaction: coordination, incentives, negotiation, auctions, mechanism design, multiagent learning, planning, or decentralized decision-making.
- Route ML infrastructure, compilers, serving, or hardware-aware training systems to MLSys unless agents are the research object rather than the workload.
- The evidence should expose strategic behavior, equilibrium or coordination structure, decentralized policies, or multiagent evaluation protocols.

## Method & evidence bar

- Match evidence to the contribution: proofs for equilibrium, mechanism, or complexity claims; controlled experiments with multiagent baselines for learning and coordination claims.
- The AAMAS 2027 main-track call evaluates originality, significance, soundness, reproducibility, clarity, relevance, presentation, and command of the state of the art.
- For applied work, the same call's Innovative Applications and Societal Impact area asks for the application context, the role of agents, and evidence of benefit, feasibility, adoption, or measurable impact.
- For AAMAS, the evidence must support the venue-specific signature: a paper where agent interaction, incentives, or decentralized decision-making is the main object.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from the interaction, incentive, or coordination problem and show why single-agent or existing multiagent methods fail on it.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official author instructions, newest edition: https://warwick.ac.uk/fac/sci/dcs/aamas2027/guidelines-and-policies/instructions/ (AAMAS 2027, the 26th, Hanoi, May 3-7, 2027; read 2026-12-27). The main-track paper deadline (October 8, 2026) has passed and no AAMAS 2028 call was found.
- Verified for the AAMAS 2027 main track only:
  - At most 8 pages plus pages containing only references; an appendix inside the paper PDF counts toward the 8. LaTeX with the `aamas` class is mandatory.
  - Double-blind with a rebuttal period; each submission names a qualified author as reciprocal reviewer or declares an exemption.
  - No 2-page extended abstracts any more: papers not selected for the Proceedings are considered for the archival Findings of AAMAS 2027 unless the authors opt out.
- For the full workflow install `aamas-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: AAMAS 2027 uses OpenReview and the IFAAMAS `aamas` LaTeX class; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at AAMAS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle agents and multiagent systems papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A single-agent method with agents added only as motivation, or no comparison with multiagent baselines.
- Under the AAMAS 2027 rules, a paper may be desk-rejected for failing the reciprocal-reviewer requirement or for hallucinated citations.
- Over the page limit because an appendix was left inside the paper PDF.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving AAMAS reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses AAMAS's bar, compare against `aaai-conference-on-artificial-intelligence` / `international-joint-conference-on-artificial-intelligence` / `european-conference-on-artificial-intelligence` / `international-conference-on-automated-planning-and-scheduling`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Autonomous Agents and Multiagent Systems (AAMAS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
