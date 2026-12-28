---
name: acm-sigplan-symposium-on-principles-of-programming-languages
description: Use when targeting ACM SIGPLAN Symposium on Principles of Programming Languages (POPL) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for programming languages.
---

# ACM SIGPLAN Symposium on Principles of Programming Languages (POPL)

## Conference positioning

ACM SIGPLAN Symposium on Principles of Programming Languages (POPL) is SIGPLAN's annual symposium on programming languages and programming systems, with a centre of gravity in type systems, semantics, verification, and logic; its papers appear in the journal PACMPL. It rewards a principled PL paper, usually proof-centered, with clear significance. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names POPL / ACM SIGPLAN Symposium on Principles of Programming Languages as the target venue.
- A manuscript in programming language theory needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: programming language theory, type systems, semantics, verification, logic, and formal reasoning.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to POPL's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the committee weighs the technical contribution and also its accessibility to both experts and the general POPL audience. Say what was accomplished, why it is significant, and how it compares with earlier work in general terms as well as technical ones.
- Contribution hook: the 2027 call seeks "principled, enduring contributions to the theory, design, understanding, implementation, or application of programming languages", theoretical or experimental, judged on significance, originality, relevance, correctness, and clarity.
- Scope vocabulary to use naturally in the abstract and introduction: programming language theory, type systems, semantics, verification, logic, and formal reasoning.
- Official anchor domain: conf.researchr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the central contribution is a programming-language principle that outlives the particular tool or language it is shown on.
- Closest neighbors to compare: `acm-sigplan-conference-on-programming-language-design-and-implementation` (PLDI), `acm-sigplan-international-conference-on-functional-programming` (ICFP), `acm-sigplan-conference-on-object-oriented-programming-systems-languages-and-applications` (OOPSLA).

## POPL-specific routing detail

- Prefer POPL when the intellectual center is a semantic model, type system, logic, proof technique, verification principle, or formal reasoning result; an implementation can help, but the paper should not depend on performance numbers as its main novelty proof.
- Use PLDI as the closest contrast: PLDI wants a design/implementation contribution with measured payoff, while a POPL paper needs crisp formal statements, proof obligations, soundness/completeness boundaries, and conceptual transfer to future PL work.
- Route to ICFP for functional-programming practice, OOPSLA for broader language/software-engineering systems, CAV for verification-tool focus, or PLDI when the prototype, compiler, or runtime evidence is the center of gravity.

## Method & evidence bar

- Match evidence to the claim: precise definitions and complete proofs for formal results; real programs, benchmarks and suitable baselines for implementations and tools.
- State the assumptions a proof or analysis depends on, including the axioms used in mechanized proofs, and its soundness boundaries.
- For empirical claims, check the paper against the SIGPLAN Empirical Evaluation Guidelines (https://www.sigplan.org/Resources/EmpiricalEvaluation/).
- For POPL, the evidence must support the venue-specific signature: a principled PL contribution, usually proof-centered and precisely stated, with clear significance.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the programming-language problem in terms of its program, proof, compiler, or runtime consequence before naming the system or calculus.
- Use a small but nontrivial running example, then scale to the general theorem or to realistic programs.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://popl27.sigplan.org/track/POPL-2027-popl-research-papers (depth-pack source map, verified 2026-12-27); series home: https://conf.researchr.org/series/POPL
- Verified essentials, as of 2026-12-27:
  - POPL 2027 (Mexico City, January 10-16, 2027) is the latest published call; its deadline, July 9, 2026, has passed and no POPL 2028 site exists. Papers appear in the journal PACMPL.
  - At most 25 pages of text excluding bibliography in single-column `acmsmall`; Word is not accepted, and all appendices go in the supplementary upload.
  - Full double-blind review, optional author response, conditional acceptance followed by a checked revision.
  - Mechanized proofs not supplied at submission may not be presented at author response. One senior author registers as reserve reviewer, with exemptions.
- For the full workflow install `popl-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: HotCRP (popl27.hotcrp.com for 2027); artifact evaluation is optional, by invitation after conditional acceptance. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at POPL, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent programming-languages papers and explains the technical delta.
- [ ] The PDF is anonymous, appendices are in the supplementary upload, any mechanized proof behind a main claim is submitted now, and a senior author is registered as reserve reviewer or exempt.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy examples with no evidence that the idea extends to realistic programs or a general formal result.
- Key definitions, proofs, or benchmark details missing from the submission.
- LLM applications with no programming-language insight.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving POPL reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** PLDI, ICFP, and OOPSLA as described above, `international-conference-on-computer-aided-verification` for verification algorithms and tools, `acm-ieee-symposium-on-logic-in-computer-science` when the result is logic rather than PL. All are selective, so move for fit, not for an easier review.
- **Sound but narrower:** ESOP or APLAS for language theory, CPP for mechanized proofs (all outside this bundle), or a workshop co-located with POPL for early work.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGPLAN Symposium on Principles of Programming Languages (POPL)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
