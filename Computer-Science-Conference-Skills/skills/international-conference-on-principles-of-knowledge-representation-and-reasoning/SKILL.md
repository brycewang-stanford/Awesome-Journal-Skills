---
name: international-conference-on-principles-of-knowledge-representation-and-reasoning
description: Use when targeting International Conference on Principles of Knowledge Representation and Reasoning (KR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for knowledge representation.
---

# International Conference on Principles of Knowledge Representation and Reasoning (KR)

## Conference positioning

KR is the conference series of KR Inc. on the principles and practice of knowledge representation and reasoning, covering logic, reasoning, ontologies, nonmonotonic reasoning, argumentation, and explainable symbolic AI. It rewards a reasoning paper where representational commitments and formal semantics are central. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names KR / International Conference on Principles of Knowledge Representation and Reasoning as the target venue.
- A manuscript in logic needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, track-choice, author-response, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: logic, reasoning, ontologies, nonmonotonic reasoning, argumentation, and explainable symbolic AI.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to KR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: work from another area is welcome when it shows clear use of, or contributions to, the principles or practice of KR; make that link explicit in the introduction.
- Contribution hook to foreground: novel results that "clearly contribute to the formal foundations of the field" or show that KR techniques apply to "implemented or implementable systems". The call also encourages "reports from the field" on applications, experiments, and tests.
- Scope vocabulary to use naturally in the abstract and introduction: logic, reasoning, ontologies, nonmonotonic reasoning, argumentation, and explainable symbolic AI.
- Official anchor domain: kr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to KR when the paper is about formal knowledge representation, reasoning, logics,
  ontologies, constraints, argumentation, or planning-relevant representation principles.
- Compare SAT/CP for satisfiability or constraint solving, ISWC/K-CAP for semantic-web or
  knowledge-capture systems, and AAAI/IJCAI for broader AI.

## What distinguishes this venue from its closest siblings

- **What KR is.** The conference on **Principles of Knowledge Representation and Reasoning** — logics, ontologies, nonmonotonic and epistemic reasoning.
- **vs CP / SAT.** CP is constraint solving and SAT is Boolean satisfiability; KR is about **representation and reasoning formalisms**, not solver engineering.
- **vs AAAI/IJCAI.** The generalist AI flagships also take KR work; choose KR when the formal-reasoning community is the primary audience.

## KR-specific routing detail

- Prefer KR when the contribution is about representation and reasoning formalisms: logics, ontologies, argumentation, belief change, nonmonotonic reasoning, constraints, planning knowledge, or explainable reasoning.
- Route satisfiability-specific solving to SAT and semantic-web deployment to ISWC.
- KR evidence should make formal semantics, reasoning properties, expressiveness/complexity, examples, and solver or empirical support explicit.

## Method & evidence bar

- For theory, give full definitions, semantics, and proofs, with expressiveness or complexity results where the claim needs them.
- For implemented systems, compare against current strong reasoners or solvers and isolate what the claimed technique adds; do not rely on aggregate benchmark wins alone.
- Where there are experiments, document encodings, instances, data, hardware, time limits, and failure cases so they can be repeated.
- For KR, the evidence must support the venue-specific signature: a reasoning paper where representational commitments and formal semantics are central.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Keep the central definitions, theorems, and proof ideas in the paper: in 2026 a separate file with proof details was allowed, but reviewers need not read it and it is not published.

## Official-cycle checklist

- Official call, newest edition: https://kr.org/KR2027/call_main_track.html (KR 2027, the 24th, Buenos Aires, September 21-24, 2027; preliminary call, read 2026-12-27). Title and abstract are due April 23, 2027 and papers April 28, 2027, AoE; notification June 30, 2027.
- Verified for KR 2027 so far:
  - An author response period (June 15-18, 2027), and in-person presentation by an author of each accepted paper.
  - Two special thematic tracks beside the main track: "KR meets Machine Learning and Explanation" and "KR in the Wild".
  - The preliminary call gives no page limit, anonymity rule, or template yet.
- KR 2026 baseline (https://kr.org/KR2026/call_main_track.html): double-blind; regular papers up to 9 pages and short papers up to 4, including figures and appendices but excluding references and acknowledgements.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: the KR 2027 preliminary call does not name a submission portal yet.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at KR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle knowledge representation papers and explains the technical delta.
- [ ] The paper satisfies the current template, page, and anonymity rules, including those for short papers and any supplementary file.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A new formalism with unclear semantics, no formal properties, or no account of what it adds to existing ones.
- Proof gaps in the central claim, or a system evaluated without current reasoners or reproducible experiments.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving KR reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `acm-ieee-symposium-on-logic-in-computer-science` for pure logic, `international-semantic-web-conference` for ontologies and knowledge graphs in use, `international-conference-on-automated-planning-and-scheduling` for planning, and `aaai-conference-on-artificial-intelligence` / `international-joint-conference-on-artificial-intelligence` for a broad AI audience. AAAI and IJCAI are highly competitive too, so they are not a fallback.

Narrower or smaller result: a KR short paper (offered in 2026; confirm for 2027), or JELIA, the European conference on logics in AI (not in this bundle).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Principles of Knowledge Representation and Reasoning (KR)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / AI-use / supplementary file / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
