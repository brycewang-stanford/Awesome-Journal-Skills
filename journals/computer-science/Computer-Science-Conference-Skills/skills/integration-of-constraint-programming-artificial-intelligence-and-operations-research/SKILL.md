---
name: integration-of-constraint-programming-artificial-intelligence-and-operations-research
description: Use when targeting Integration of Constraint Programming, Artificial Intelligence, and Operations Research (CPAIOR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for AI/OR optimization.
---

# Integration of Constraint Programming, Artificial Intelligence, and Operations Research (CPAIOR)

## Conference positioning

CPAIOR is the annual conference on integrating constraint programming (CP), artificial intelligence, and operations research (OR), published in Springer LNCS. It covers scheduling, optimization, and hybrid AI/OR methods. It rewards a hybrid optimization paper that needs both modeling and algorithmic-performance credibility. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CPAIOR / Integration of Constraint Programming, Artificial Intelligence, and Operations Research as the target venue.
- A manuscript in constraint programming needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, paper-length, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: constraint programming, operations research, scheduling, optimization, and hybrid AI/OR methods.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CPAIOR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: long and short papers face the same quality criteria, but the 2027 call encourages short papers for promising, novel work whose practical or theoretical relevance is not yet fully established. Choose the length by the maturity of the result.
- Contribution hook to foreground: integration: a compelling new technique for a complex, practical problem, or new theoretical insight and understanding across CP, AI, and OR (2027 call). In a single-area paper, say what the other two communities gain.
- Scope vocabulary to use naturally in the abstract and introduction: constraint programming, operations research, scheduling, optimization, and hybrid AI/OR methods.
- Official anchor domain: cpaior.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in AI/OR
  optimization and the author can say why CPAIOR reviewers are the primary audience, not
  merely a convenient deadline.
- Closest roster neighbors to compare before final routing: `international-conference-on-principles-and-practice-of-constraint-programming` (CP), `international-conference-on-automated-planning-and-scheduling` (ICAPS), `international-conference-on-theory-and-applications-of-satisfiability-testing` (SAT). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  cpaior.org.

## CPAIOR-specific routing detail

- Prefer CPAIOR when the manuscript's real contribution is hybrid optimization: constraint models, search, decomposition, scheduling, routing, solver integration, or AI/OR methods that must be judged by modeling quality and algorithmic performance.
- An applied problem, such as hospital scheduling or resource allocation, belongs at CPAIOR when the optimizer is the reusable advance or the paper reports real experience with CP, AI, or OR techniques.
- Compare against CP for constraint-programming depth, ICAPS for planning/scheduling structure, AAAI/IJCAI for broader AI methods, and operations-research journals when proofs, exact algorithms, or industrial-scale optimization dominate the paper.

## Method & evidence bar

- Compare against current strong solvers and published methods on the same instances, hardware, and time limits, and explain exactly what changes in the model, propagation, search, decomposition, or learning component.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document instance sources, solver versions and settings, time and memory limits, optimality gaps, and failure cases; add training data and hyperparameters when a component is learned.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://sites.google.com/view/cpaior2027/call-for-papers (read 2026-12-27); series home: https://cpaior.org/
- Verified for CPAIOR 2027 only (24th edition, Toulouse, June 1-4, 2027):
  - The regular-paper deadline has passed (extended to December 14, 2026). Extended abstracts of one to two pages, for posters and not formally published, are open until March 25, 2027.
  - Long papers up to 15 pages and short papers up to 8, both excluding references; Springer LNCS format and proceedings.
  - **Single-blind**: author names are visible to reviewers. There is a rebuttal phase (January 26-29, 2027).
  - Single-area CP, AI or OR papers are welcome if relevant to the other communities, as are application and experience reports. Generative AI cannot be a co-author or a cited source.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, code and instance links, rebuttal dates, and camera-ready requirements.
- Portal: OpenReview for CPAIOR 2027, with submissions and reviews kept private. No supplementary files can be uploaded, but the paper may link to them. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CPAIOR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle AI/OR optimization papers and explains the technical delta.
- [ ] The paper satisfies the current LNCS format, single-blind author block, and AI-use rules, and links any code or instances from the text, since no supplement can be uploaded.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Faster runs on a few hand-picked instances, with no explanation of why the method works.
- Missing solver baselines, undisclosed solver settings, or experiments that cannot be reproduced.
- An application paper that shows neither why the real-world problem is hard nor what the CP, AI, or OR technique contributed. Application papers as such are welcome: the CPAIOR 2027 call strongly encourages applications and experience reports.
- Formatting or dual-submission violations under the current-year policy (CPAIOR 2027 is single-blind, so author names stay on the paper).
- A contribution framed for a neighboring field while giving CPAIOR reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere, not easier:** `international-conference-on-principles-and-practice-of-constraint-programming` for constraint-programming depth, `international-conference-on-automated-planning-and-scheduling` for planning, `aaai-conference-on-artificial-intelligence` or `international-joint-conference-on-artificial-intelligence` for a result of interest across AI, and an operations-research journal for long proofs or an extensive computational study.

**If the paper misses CPAIOR's bar:** a CPAIOR extended abstract, which is a poster and leaves the full paper free for another venue, a CP or ICAPS workshop, or LION (learning and intelligent optimization, no profile here).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Integration of Constraint Programming, Artificial Intelligence, and Operations Research (CPAIOR)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / single-blind author block / AI-use / linked code and instances / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
