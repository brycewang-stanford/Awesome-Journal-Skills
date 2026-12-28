---
name: international-conference-on-principles-and-practice-of-constraint-programming
description: Use when targeting International Conference on Principles and Practice of Constraint Programming (CP) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for constraints.
---

# International Conference on Principles and Practice of Constraint Programming (CP)

## Conference positioning

International Conference on Principles and Practice of Constraint Programming (CP) is the conference series of the Association for Constraint Programming on all aspects of computing with constraints. It rewards a constraint-solving paper with algorithmic clarity and benchmarked modeling advantages. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CP / International Conference on Principles and Practice of Constraint Programming as the target venue.
- A manuscript in constraint programming needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: constraint programming, combinatorial optimization, propagation, search, and modeling languages.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CP's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Contribution the CP 2026 call asks for: a scientific contribution either "to" CP (technical track) or "with" CP (application track), so decide which one the paper makes. The application track wants CP shown to be effective on real-world problems, or insights that generalize about the benefits and difficulties of applying it.
- Scope vocabulary to use naturally in the abstract and introduction: constraint programming, combinatorial optimization, propagation, search, and modeling languages.
- Official anchor domain: a4cp.org (Association for Constraint Programming). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to CP when the contribution is constraint programming, constraint solving, modeling,
  propagation, search, or applications where constraints are the central technical object.
- Compare SAT for satisfiability, CPAIOR for CP/AI/OR integration, KR for representation and
  reasoning, and OR venues for operations-research framing.

## What distinguishes this venue from its closest siblings

- **What CP is.** The conference on **Principles and Practice of Constraint Programming** — modeling and solving constraint satisfaction/optimization.
- **vs SAT.** SAT (Theory and Applications of Satisfiability Testing) is **Boolean-satisfiability**-specific; CP is the broader constraint paradigm.
- **vs KR.** KR is **knowledge representation and reasoning** (logics, ontologies); route solver/constraint work to CP, representation/reasoning to KR.

## CP-specific routing detail

- Prefer CP when the contribution is constraint programming: modeling, propagation, search, scheduling, optimization, CP solvers, or hybrid CP/OR/AI methods.
- Route satisfiability-specific algorithms to SAT, planning to ICAPS, and operations-research integration to CPAIOR when that application/optimization community is primary.
- CP evidence should show constraint model, propagation/search behavior, benchmark families, solver comparisons, and modeling insight.

## Method & evidence bar

- Compare against current strong solvers and models (CP, SAT, MIP, or hybrid, as the problem requires) and explain exactly what changes in the model, propagator, search, or encoding.
- Isolate the claimed mechanism across varied instance families; do not rely on aggregate benchmark wins alone. For theory papers, give exact statements and complete proofs.
- Document instances, solver versions and settings, hardware, time limits, and unsolved or failure cases so the experiments can be repeated.
- For a CP solver or modeling paper, the evidence must support the venue-specific signature: a constraint-solving paper with algorithmic clarity and benchmarked modeling advantages.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as something other CP users can reuse: a propagator, search strategy, encoding, model, solver, or lesson from an application.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call, newest edition: https://cp2026.a4cp.org/cfp.html (CP 2026, the 32nd, Lisbon, July 20-23, 2026, part of FLoC 2026; read 2026-12-27). That edition has met. The Association for Constraint Programming's series page, https://www.a4cp.org/events/cp-conference-series, still lists the next CP as "to be announced".
- Verified for CP 2026, a baseline only:
  - Full papers up to 15 pages and short papers up to 8, excluding references and appendices, in LIPIcs format; marked appendices up to 6 pages (full) or 3 (short); abstract at most 150 words.
  - Two tracks, technical and application; each paper goes to one track.
  - Double-blind with a single rebuttal; proceedings published in LIPIcs.
  - AI-generated text is prohibited except as part of the experimental setup; editing or polishing author-written text is allowed.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: CP 2026 used HotCRP, chosen to fit FLoC 2026; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CP, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle constraints papers and explains the technical delta.
- [ ] The PDF is anonymous and in LIPIcs format, goes to one track, and can be understood without its appendix or supplement.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Speed-ups with no explanation of when or why the model, propagator, or search strategy helps.
- Missing or outdated solver baselines, proof gaps, or experiments that cannot be reproduced.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CP reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `international-conference-on-theory-and-applications-of-satisfiability-testing` for Boolean satisfiability, `international-conference-on-automated-planning-and-scheduling` for planning, `aaai-conference-on-artificial-intelligence` when the result matters to AI at large (not easier than CP).

**If the paper misses CP's bar:** `integration-of-constraint-programming-artificial-intelligence-and-operations-research` for hybrid CP/OR work, a CP short paper for an early or highly specific result (up to 8 pages in 2026, held to the same quality expectations), or a CP workshop.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Principles and Practice of Constraint Programming (CP)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
