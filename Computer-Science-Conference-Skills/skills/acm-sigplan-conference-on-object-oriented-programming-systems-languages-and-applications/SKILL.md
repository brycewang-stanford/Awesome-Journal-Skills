---
name: acm-sigplan-conference-on-object-oriented-programming-systems-languages-and-applications
description: Use when targeting ACM SIGPLAN Conference on Object-Oriented Programming, Systems, Languages, and Applications (OOPSLA) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for programming languages.
---

# ACM SIGPLAN Conference on Object-Oriented Programming, Systems, Languages, and Applications (OOPSLA)

## Conference positioning

ACM SIGPLAN Conference on Object-Oriented Programming, Systems, Languages, and Applications (OOPSLA) is a top computer-science conference venue for programming languages, software systems, language design, tools, types, verification, and empirical PL. It rewards a PL/systems paper with language or tool contribution and convincing semantic or empirical support. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names OOPSLA / ACM SIGPLAN Conference on Object-Oriented Programming, Systems, Languages, and Applications as the target venue.
- A manuscript in programming languages needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: programming languages, software systems, language design, tools, types, verification, and empirical PL.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to OOPSLA's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat OOPSLA as a programming languages venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: programming languages, software systems, language design, tools, types, verification, and empirical PL.
- Distinctive fingerprint for reviewer calibration: programming, languages, software, language, design, tools, types, verification, empirical, venue-specific, contribution, conf, researchr.
- Official anchor domain: conf.researchr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in programming
  languages and the author can say why OOPSLA reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `acm-sigplan-conference-on-
  programming-language-design-and-implementation` (PLDI), `acm-sigplan-symposium-on-
  principles-of-programming-languages` (POPL). Break ties by contribution type, evidence
  shape, reviewer community, and the current official CFP from conf.researchr.org.

## OOPSLA-specific routing detail

- Prefer OOPSLA when the contribution is programming languages and software systems: language design, type systems, semantics, program analysis, runtime systems, or developer-facing PL abstractions.
- Route functional-programming-specific work to ICFP and PL implementation/performance to PLDI when that community is primary.
- OOPSLA evidence should include formal or empirical support, implementation, examples, evaluation on programs, and clarity about language or system usability.

## Method & evidence bar

- Match evidence to the claim: precise definitions and complete proofs for formal results; real programs, benchmarks and suitable baselines for implementations and tools.
- State the assumptions a proof or analysis depends on, including the axioms used in mechanized proofs, and its soundness boundaries.
- For empirical claims, check the paper against the SIGPLAN Empirical Evaluation Guidelines (https://www.sigplan.org/Resources/EmpiricalEvaluation/).
- For OOPSLA, the evidence must support the venue-specific signature: a PL/systems paper with language or tool contribution and convincing semantic or empirical support.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the programming-language problem in terms of its program, proof, compiler, or runtime consequence before naming the system or calculus.
- Use a small but nontrivial running example, then scale to the general theorem or to realistic programs.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://2027.splashcon.org/track/splashoopsla2027 (read 2026-12-27); series home: https://conf.researchr.org/series/splash
- Verified essentials, as of 2026-12-27:
  - OOPSLA 2027 (presented in person at SPLASH 2027, Prague, October 10-15, 2027) has two rounds; Round 1 closed October 14, 2026 and Round 2 is due April 7, 2027 (AoE). Papers appear in the journal PACMPL.
  - At most 23 pages in single-column `acmsmall`, excluding required statements, references and supplementary appendices; revisions may use 25.
  - Double-blind, with author response and Accept / Minor Revision / Major Revision / Reject outcomes. A Round 1 reject cannot return in Round 2.
  - A Data-Availability Statement goes just before the references. At most 5 submissions per person per round, of which at most 2 may have no senior author. One senior author per paper registers as reserve reviewer, with exemptions.
- For the full workflow install `oopsla-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: HotCRP (https://oopsla27.hotcrp.com/); artifact evaluation is optional, for Accepted and Minor Revision papers. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at OOPSLA, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle programming languages papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy examples with no evidence that the idea extends to realistic programs or a general formal result.
- Key definitions, proofs, or benchmark details missing from the submission.
- LLM applications with no programming-language insight.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving OOPSLA reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses OOPSLA's bar, compare against `acm-sigplan-conference-on-programming-language-design-and-implementation` / `acm-sigplan-symposium-on-principles-of-programming-languages` / `acm-sigplan-international-conference-on-functional-programming` / `international-conference-on-software-engineering`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGPLAN Conference on Object-Oriented Programming, Systems, Languages, and Applications (OOPSLA)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
