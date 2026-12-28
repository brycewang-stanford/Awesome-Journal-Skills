---
name: international-conference-on-theory-and-applications-of-satisfiability-testing
description: Use when targeting International Conference on Theory and Applications of Satisfiability Testing (SAT) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for satisfiability.
---

# International Conference on Theory and Applications of Satisfiability Testing (SAT)

## Conference positioning

SAT is the annual meeting on the theory and applications of propositional satisfiability, broadly construed, published in LIPIcs. It covers SAT solving, MaxSAT and pseudo-Boolean optimization, QBF, SMT, model counting, proof complexity, encodings, and solver engineering. It rewards a satisfiability paper where solver behavior, proof, or encoding design is central. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names SAT / International Conference on Theory and Applications of Satisfiability Testing as the target venue.
- A manuscript in SAT solving needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, author-identification (single-blind), artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: SAT solving, MaxSAT and pseudo-Boolean optimization, QBF, SMT, model counting, proof complexity, encodings, and solver engineering.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to SAT's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Contribution hook to foreground: which category (long, short, or tool) the paper enters and what it adds there. Long and short papers need original research and are held to a similar contribution-per-page ratio; applications and case studies are welcome, but must set out strengths and weaknesses in depth. Tool papers must show novel features.
- Official anchor domain: satisfiability.org (one folder per edition, such as satisfiability.org/SAT27). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to SAT when the contribution is satisfiability, SAT/SMT solving, encodings, proof
  systems, benchmarks, or SAT applications where the solver logic is central.
- Compare CP for broader constraint programming, CAV for verification, KR for reasoning, and
  AAAI/IJCAI only when the AI contribution is broader than SAT.

## What distinguishes this venue from its closest siblings

- **What SAT is.** The conference on **Theory and Applications of Satisfiability Testing** — SAT/SMT solvers, proof complexity, and solver competitions.
- **vs CP.** CP is the broader **constraint programming** paradigm; SAT is Boolean-satisfiability-specific.
- **vs KR.** KR is knowledge-representation/reasoning formalisms; SAT is solver theory and engineering.

## SAT-specific routing detail

- Prefer SAT when the contribution is satisfiability: SAT/QBF/SMT-adjacent solving, encodings, proof logging, solver engineering, benchmarks, or SAT applications.
- Route broader constraint programming to CP, formal verification tooling to CAV, and knowledge-representation formalisms to KR when satisfiability is not the center.
- SAT evidence should include encoding details, solver comparisons, benchmark diversity, proof/correctness handling, and analysis of when the technique helps.

## Method & evidence bar

- For solver work, compare against current strong solvers and explain exactly what changes in the search, inference, preprocessing, or encoding; for theory, give exact statements and complete proofs.
- Isolate the claimed mechanism across varied benchmark families; do not rely on aggregate benchmark wins alone. The 2027 call does not expect application and case-study papers to introduce a new solving method.
- Document instances, solver versions and settings, hardware, time and memory limits, and unsolved or failure cases so the experiments can be repeated.
- For SAT, the evidence must support the venue-specific signature: a satisfiability paper where solver behavior, proof, or encoding design is central.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://satisfiability.org/SAT27/pages/cfp.html (read 2026-12-28). Series page: https://satisfiability.org/, which still named SAT 2026 as the next meeting on that date.
- **SAT 2027:** 30th edition, Barcelona, July 5-9, 2027 (workshops July 5-6, main conference July 7-9). Abstract February 15, 2027; paper February 22, 2027 (AoE); author response April 12-13; notification April 20, 2027. The bullets below are **2027** rules unless marked.
- **Review is single-blind**, with an author response period.
- **Length:** long papers 9-15 pages, short papers up to 8, tool papers up to 8, all excluding references and appendices; reviewers need not read appendices. LIPIcs LaTeX style; open-access LIPIcs proceedings under CC-BY.
- **Content rules:** tool papers are expected to come with a public artifact and usage description. The 2027 call page states no AI policy; the SAT 2026 call prohibited AI-generated text except as part of the experimental setup (editing author-written text was allowed). Check with the chairs before using AI tools. Papers claiming to resolve a major long-standing open question, such as P vs NP, are out of scope.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: the 2027 call linked no submission site on 2026-12-28; SAT 2026 used the FLoC submission site.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at SAT, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle satisfiability papers and explains the technical delta.
- [ ] The paper uses the LIPIcs style with authors named (single-blind), fits its category's page limit (references and appendices not counted), and offers data and code for experiments.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- More solved instances with no explanation of when or why the technique helps.
- Missing or outdated solver baselines, unchecked answers, proof gaps, or experiments that cannot be reproduced.
- A tool paper without a public artifact and usage description, or a claim to settle a major open question, which the 2027 call puts out of scope.
- Formatting, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving SAT reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `international-conference-on-principles-and-practice-of-constraint-programming` when the constraints are not mainly Boolean, `international-conference-on-computer-aided-verification` when the verification result leads, `international-conference-on-principles-of-knowledge-representation-and-reasoning` when the formalism leads.

If satisfiability is right but the result is too thin for SAT, look at the workshops held just before the main conference (July 5-6 in 2027; the list is not set yet, as proposals are due January 8, 2027), or at `integration-of-constraint-programming-artificial-intelligence-and-operations-research` for hybrid solving applied to an optimization problem.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Theory and Applications of Satisfiability Testing (SAT)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / category / author kit / deadline / format / AI-use / supplement / tool artifact / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
