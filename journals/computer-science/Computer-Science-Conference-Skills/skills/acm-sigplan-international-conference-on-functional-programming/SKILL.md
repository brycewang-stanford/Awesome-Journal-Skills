---
name: acm-sigplan-international-conference-on-functional-programming
description: Use when targeting ACM SIGPLAN International Conference on Functional Programming (ICFP) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for functional programming.
---

# ACM SIGPLAN International Conference on Functional Programming (ICFP)

## Conference positioning

ACM SIGPLAN International Conference on Functional Programming (ICFP) is the annual ACM SIGPLAN conference on functional programming, from language design, implementation, and foundations to applications and teaching. It rewards a functional-programming paper with technical depth and clear language-community relevance. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICFP / ACM SIGPLAN International Conference on Functional Programming as the target venue.
- A manuscript in functional programming needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, AI Use section, author-response, artifact, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: functional programming, type systems, semantics, compilers, theorem proving, and language design.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICFP's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: papers are judged on relevance, correctness, significance, originality, and clarity, and the technical content should be accessible to a broad audience.
- Contribution hook to foreground: what was accomplished, why it is significant, and how it compares with previous work, in both general and technical terms. A Functional Pearl should instead be concise, instructive, and entertaining; an Experience Report should describe an illuminating experience with functional programming, or give evidence for a clear thesis about its use.
- Scope vocabulary to use naturally in the abstract and introduction: functional programming, type systems, semantics, compilers, theorem proving, and language design.
- Official anchor domain: icfpconference.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ICFP when the paper is about functional programming languages, type systems,
  semantics, compilers, program reasoning, or applications centered on functional-language
  ideas.
- Compare PLDI for implementation/performance and language design, POPL for principles and
  proofs, OOPSLA for programming systems, languages, and environments broadly, and CAV for verification.

## What distinguishes this venue from its closest siblings

- **What ICFP is.** The **ACM SIGPLAN** International Conference on **Functional Programming** — functional languages, type systems, semantics.
- **vs POPL / PLDI / OOPSLA.** POPL is principles/theory, PLDI is implementation, OOPSLA covers programming systems and languages broadly, not only object orientation; ICFP is the functional-programming home.

## ICFP-specific routing detail

- Prefer ICFP when the contribution is functional programming: languages, type systems, semantics, compilers, program calculi, functional abstractions, or verified FP practice.
- Proof assistants, specification, and program verification are in ICFP's published scope when functional programming is central; route model checking and general verification tools to CAV; route broader PL design/implementation to PLDI/POPL when FP is not central.
- ICFP evidence should expose language design, semantics, implementation, examples, evaluation, and how the functional-programming abstraction changes practice.

## Method & evidence bar

- Use real programs, benchmarks, proofs, developer studies, or artifacts matched to the contribution type.
- For tools, report usability, scalability, false positives/negatives, and reproducible artifact details.
- For theory, provide precise definitions and complete proofs, and name the axioms a mechanization uses; for empirical claims, follow the SIGPLAN empirical-evaluation guidelines.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the language problem in terms of program, proof, or runtime consequence.
- Keep examples small but nontrivial, then scale evidence to realistic code or formal benchmarks.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://icfp27.sigplan.org/track/icfp-2027-icfp-papers (read 2026-12-27); series home: https://icfpconference.org/
- Verified essentials, as of 2026-12-27:
  - ICFP 2027 (Nijmegen, September 26 - October 1, 2027): submissions due February 25, 2027 (AoE), author response April 19-22, conditional acceptance May 7, revised papers June 1. Papers appear in the journal PACMPL.
  - At most 25 pages for a full paper or Functional Pearl and 12 for an Experience Report, in single-column `acmsmall`; bibliography and a clearly marked optional appendix are not counted. Over-length papers are desk-rejected.
  - Full double-blind. At most four submissions per author; one senior author registers as reserve reviewer, with exemptions.
  - An AI Use section (counted in the limit) if AI tools helped create code, proofs, data or tests. Mechanized proofs that are a main contribution should be supplied at submission; proofs missing then may not be presented at author response. For authors outside ACM Open the 2027 APC is $500 (ACM/SIG member) or $750.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: HotCRP (https://icfp27.hotcrp.com); artifact evaluation is voluntary, for conditionally accepted papers. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICFP, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle functional programming papers and explains the technical delta.
- [ ] The paper meets the current rules; for 2027: anonymity in paper, supplement, and author response, an AI Use section if AI tools helped the research, proof scripts attached if they are a main contribution, and a reserve reviewer registered.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy examples with no evidence on real programs or benchmarks (Functional Pearls and Experience Reports are judged by their own criteria and need not report original research results; mark them as such on submission).
- Tool paper without artifact clarity or comparison to current systems.
- Empirical claims without validity analysis or reproducible data pipeline.
- Pages over the limit, dual submission, links to external supplementary material, or no reserve reviewer when the paper is not exempt.
- A contribution framed for a neighboring field while giving ICFP reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `acm-sigplan-conference-on-programming-language-design-and-implementation` for compilers and implementation, `acm-sigplan-symposium-on-principles-of-programming-languages` for principles and proofs, `acm-sigplan-conference-on-object-oriented-programming-systems-languages-and-applications` for programming systems broadly, `international-conference-on-computer-aided-verification` for verification, `acm-ieee-symposium-on-logic-in-computer-science` when the core result is about logic. They are peers, not a fallback.

For a smaller or earlier functional-programming result, look at the workshops held with ICFP or the TFP and IFL symposia; a development that needs more than 25 pages suits the Journal of Functional Programming (no profiles here).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGPLAN International Conference on Functional Programming (ICFP)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / AI Use section / proof scripts / reserve reviewer / author response / artifact evaluation / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
