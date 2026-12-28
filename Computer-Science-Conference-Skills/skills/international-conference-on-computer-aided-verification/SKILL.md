---
name: international-conference-on-computer-aided-verification
description: Use when targeting International Conference on Computer Aided Verification (CAV) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for formal verification.
---

# International Conference on Computer Aided Verification (CAV)

## Conference positioning

CAV is the annual conference on computer-aided formal analysis of hardware and software systems, covering verification, model checking, SMT, theorem proving, synthesis, and formal methods tools. It rewards a verification paper with formal correctness and tool or benchmark evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CAV / International Conference on Computer Aided Verification as the target venue.
- A manuscript in verification needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, category-choice, anonymity, artifact, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: verification, model checking, SMT, theorem proving, synthesis, and formal methods tools.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CAV's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the 2027 call judges Regular Papers on correctness, technical depth, significance, novelty, clarity, and transparency; its scope runs from theory to applications, with an emphasis on practical verification tools.
- Contribution to show, by category (2027 call): Regular Papers need original research; Tool Papers a new tool or version "of wide interest and usefulness"; Application papers a novel application, extension, or transfer of formal methods, evaluated in the chosen setting.
- Scope vocabulary to use naturally in the abstract and introduction: verification, model checking, SMT, theorem proving, synthesis, and formal methods tools.
- Official anchor domain: i-cav.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to CAV when the contribution is verification, model checking, theorem proving, formal
  methods tooling, or verified systems with a clear correctness claim.
- Compare TACAS (`tacas-skills`) for tools and algorithms in the ETAPS cycle, POPL/LICS for theory, PLDI for language implementation, SAT/CP for solver-specific
  advances, and systems/security venues when verification is only an application.

## What distinguishes this venue from its closest siblings

- **What CAV is.** The International Conference on **Computer Aided Verification** — model checking, SMT, automated/interactive verification.
- **vs LICS.** LICS is **logic in CS** (foundational); CAV is the applied/algorithmic verification venue.
- **vs POPL.** POPL is a programming-languages venue; CAV centers verification tools and theory.

## CAV-specific routing detail

- Prefer CAV when the contribution is formal verification: model checking, SMT/SAT-assisted verification, theorem proving, program/hardware verification, synthesis, or verification tools.
- Route logic foundations to LICS, and software-testing/analysis tools to ISSTA when verification is not the main claim.
- CAV evidence should make formal properties, soundness/completeness assumptions, tool architecture, benchmark suites, and counterexample or proof behavior explicit.

## Method & evidence bar

- Use real programs, hardware or system models, standard benchmarks, proofs, or artifacts matched to the contribution type.
- For tools, report scalability, solved instances and timeouts, soundness limits, usability, and reproducible artifact details.
- For theory, provide precise definitions and complete proofs; for experiments, state the benchmark selection, resource limits, and validity threats.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the verification or synthesis problem in terms of the system, the property, and what goes wrong without the result.
- Keep examples small but nontrivial, then scale evidence to realistic systems or formal benchmarks.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call, newest edition: https://conferences.i-cav.org/2027/cfp/ (CAV 2027, the 39th, Amsterdam, July 19-23, 2027; read 2026-12-27). Submission deadline: January 20, 2027 AoE. Series home: https://i-cav.org/.
- Verified for CAV 2027 only:
  - Three categories, Springer LNCS format, limits excluding references, appendices, the data-availability statement, and the AI declaration: Regular Papers 18 pages, Tool Papers 18 pages, Application/Industrial Experience/Case Study Papers 10 pages.
  - Only Regular Papers are double-blind; Tool and Application papers are single-blind and need not be anonymized.
  - Tool Papers must also pass artifact evaluation to be accepted, unless the chairs grant an exemption requested at submission; for other papers the artifact is invited after acceptance.
  - Two-stage review with early rejection, then a rebuttal for papers that reach stage two; at most 5 submissions per author.
- For the full workflow install `cav-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: CAV 2027 uses HotCRP; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CAV, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle formal verification papers and explains the technical delta.
- [ ] The paper satisfies the current official template, the ethics rules, and its category's rules on anonymity, artifacts, data availability, and the AI declaration.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Algorithm or tool claims shown only on toy examples, with no evidence on real systems or benchmarks.
- Tool paper with no artifact and no exemption requested at submission (CAV 2027 makes artifact evaluation mandatory for tool papers), or with no validation of the tool.
- Unstated soundness assumptions, or experiments that cannot be reproduced.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CAV reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `acm-sigplan-symposium-on-principles-of-programming-languages` or `acm-sigplan-conference-on-programming-language-design-and-implementation` when a language, type system, or program analysis is the core, `acm-ieee-symposium-on-logic-in-computer-science` for logical foundations, `international-conference-on-theory-and-applications-of-satisfiability-testing` for solver advances. POPL, PLDI, and LICS are not easier targets.

**Closest alternatives:** TACAS (`tacas-skills`), with heavy overlap and a spring calendar; FMCAD for hardware-oriented or applied model checking and VMCAI for abstract interpretation and earlier-stage work (neither in this roster).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Computer Aided Verification (CAV)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity (Regular) / artifact (mandatory for Tool) / AI declaration / data availability / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
