---
name: acm-sigplan-conference-on-programming-language-design-and-implementation
description: Use when targeting ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for programming languages.
---

# ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI)

## Conference positioning

PLDI is the annual ACM SIGPLAN conference on programming language design and implementation, with papers published in PACMPL. It covers programming languages, compilers, program analysis, runtimes, optimization, and language implementation. It rewards a PL paper with formal or implementation insight plus robust evaluation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names PLDI / ACM SIGPLAN Conference on Programming Language Design and Implementation as the target venue.
- A manuscript in programming languages needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: programming languages, compilers, program analysis, runtimes, optimization, and language implementation.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to PLDI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as PL specialists. Formal semantics, type systems, compiler/runtime design, or proof structure should be central.
- Contribution hook to foreground: reviewers judge accuracy, significance, originality, and clarity, and the paper should "identify what has been accomplished and how it relates to previous work". New system designs, thorough empirical work, well-motivated theory, and new application areas are all in scope.
- Scope vocabulary to use naturally in the abstract and introduction: programming languages, compilers, program analysis, runtimes, optimization, and language implementation.
- Official anchor domain: conf.researchr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the central contribution is a programming-languages result and the
  author can say why PLDI reviewers are its primary audience.
- Closest roster neighbors to compare before final routing: `acm-sigplan-symposium-on-principles-of-programming-languages` (POPL), `acm-sigplan-conference-on-object-oriented-programming-systems-languages-and-applications` (OOPSLA), `acm-sigplan-international-conference-on-functional-programming` (ICFP). Break ties by contribution type, evidence
  shape, reviewer community, and the current official CFP from conf.researchr.org.

## PLDI-specific routing detail

- Prefer PLDI when the paper's claim lives in a working language, compiler, runtime, optimizer, program-analysis tool, or implementation technique, and the evaluation can show practical payoff beyond toy examples.
- Use POPL as the closest contrast: POPL centers semantic or type-theoretic principles, while PLDI expects the design insight to survive implementation, benchmarking, usability, or artifact scrutiny.
- Route to OOPSLA when the work is broader research on programming systems, languages, and environments or on developer-facing tools, to ASPLOS/CGO/PACT when architecture or performance dominates, and to POPL when proofs rather than implementation evidence carry the main claim.

## Method & evidence bar

- Match evidence to the claim: precise definitions and complete proofs for formal results; real programs, benchmarks and suitable baselines for implementations and tools.
- State the assumptions a proof or analysis depends on, including the axioms used in mechanized proofs, and its soundness boundaries.
- For empirical claims, check the paper against the SIGPLAN Empirical Evaluation Guidelines (https://www.sigplan.org/Resources/EmpiricalEvaluation/).
- For PLDI, the evidence must support the venue-specific signature: a PL paper with formal or implementation insight plus robust evaluation.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the programming-language problem in terms of its program, proof, compiler, or runtime consequence before naming the system or calculus.
- Use a small but nontrivial running example, then scale to the general theorem or to realistic programs.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://pldi27.sigplan.org/track/pldi-2027-papers (depth-pack source map, verified 2026-12-27); series home: https://conf.researchr.org/series/pldi
- Verified essentials, as of 2026-12-27:
  - PLDI 2027 (Atlanta, June 5-11, 2027) is the latest published call; its deadline, November 12, 2026, has passed and no PLDI 2028 call exists. Papers appear in the journal PACMPL.
  - At most 20 pages of text in single-column `acmsmall`, counting any AI Use section but not the Data-Availability Statement, references or supplementary appendices.
  - Double-blind, two reviewing rounds with author response and conditional acceptance. One senior author registers as reserve reviewer, with exemptions.
  - A Data-Availability Statement before the references; an "AI Use" section if AI helped create code, proofs, data or tests. Mechanized proofs that are a main contribution should be supplied at submission; proofs missing then may not be presented at author response.
- For the full workflow install `pldi-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: HotCRP (pldi2027.hotcrp.com for 2027, closed); artifact evaluation is voluntary and follows acceptance. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at PLDI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent programming-languages papers and explains the technical delta.
- [ ] The paper satisfies the current template and anonymity rules and carries the Data-Availability Statement and any AI Use section; artifact evaluation is voluntary and follows acceptance.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy examples with no evidence that the idea extends to realistic programs or a general formal result.
- Key definitions, proofs, or benchmark details missing from the submission.
- LLM applications with no programming-language insight.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving PLDI reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere, at a similar bar: `acm-sigplan-symposium-on-principles-of-programming-languages` for principles and semantics, `acm-sigplan-conference-on-object-oriented-programming-systems-languages-and-applications` for programming systems, tools, and empirical studies, `acm-sigplan-international-conference-on-functional-programming` for functional programming, and `architectural-support-for-programming-languages-and-operating-systems` for hardware or OS co-design.

Sound but narrower result: a specialist venue such as CGO or CC (Compiler Construction) for compiler work, or a workshop co-located with PLDI for early work; none of these is in this bundle.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / data availability / AI-use / author response / optional artifact evaluation / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
