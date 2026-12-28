---
name: international-conference-on-knowledge-capture
description: Use when targeting International Conference on Knowledge Capture (K-CAP) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for knowledge capture.
---

# International Conference on Knowledge Capture (K-CAP)

## Conference positioning

International Conference on Knowledge Capture (K-CAP) is a biennial conference on extracting and organizing knowledge from different sources, held in odd years. It covers knowledge acquisition, knowledge engineering, human-AI knowledge workflows, and structured knowledge systems. It rewards a paper about acquiring, maintaining, or operationalizing knowledge rather than only using a knowledge graph. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names K-CAP / International Conference on Knowledge Capture as the target venue.
- A manuscript in knowledge acquisition needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, paper-type, author-identification (not double-blind), or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: knowledge acquisition, knowledge engineering, human-AI knowledge workflows, and structured knowledge systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to K-CAP's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Paper type by maturity (2027 call): full papers for original research; short papers for preliminary research, applications, and late-breaking results; visionary papers for highly innovative ideas that may still be preliminary.
- Contribution hook to foreground: a formalism, method, or tool for efficient and precise extraction and organization of knowledge, with its intended use stated, such as automated reasoning, machine learning, or human-machine teaming.
- Scope vocabulary to use naturally in the abstract and introduction: knowledge acquisition, knowledge engineering, human-AI knowledge workflows, and structured knowledge systems.
- Official anchor domain: www.k-cap.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to K-CAP when the core claim is knowledge capture, acquisition, engineering, curation,
  or human/AI support for building knowledge resources.
- Compare ISWC for semantic-web infrastructure, KR for formal knowledge representation and
  reasoning, and Discovery Science for data-driven discovery processes.

## What distinguishes this venue from its closest siblings

- **What K-CAP is.** The International Conference on **Knowledge Capture** — knowledge acquisition, elicitation, and representation.
- **vs ISWC.** ISWC is the broad semantic-web/knowledge-graph flagship; K-CAP is acquisition/capture-focused.
- **vs KR.** KR is formal reasoning theory; K-CAP centers building and capturing knowledge.

## K-CAP-specific routing detail

- Prefer K-CAP when the contribution is knowledge capture, acquisition, curation, ontology engineering, human-in-the-loop knowledge modeling, or converting expertise into reusable knowledge structures.
- Route semantic-web interoperability and linked-data claims to ISWC.
- K-CAP evidence should show knowledge-source provenance, modeling workflow, expert/user involvement, capture quality, and how the acquired knowledge supports downstream reasoning or reuse.

## Method & evidence bar

- Compare against current strong methods and explain exactly what changes in how knowledge is acquired, modeled, extracted, or maintained.
- For computational methods, report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- For computational work, document data, compute, hyperparameters, model selection, and failure cases; for elicitation, ontology-engineering, or curation work, report the sources, experts, procedure, and how the captured knowledge was checked.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call, newest edition: https://easychair.org/cfp/k-cap-2027 (the organizers' EasyChair call; conference site https://www.k-cap.org/2027/; both read 2026-12-27). K-CAP 2027, the 14th, is at Carnegie Mellon University, Pittsburgh, September 13-15, 2027, co-located with NeSy 2027. No submission deadline was posted on either page.
- K-CAP has run every two years, in odd years, since 2001, so do not plan around a 2028 edition unless one is announced.
- Verified for K-CAP 2027 only:
  - Full papers up to 8 pages including references and appendices; short papers up to 4 and visionary papers up to 2, both including references; ACM two-column proceedings template.
  - Not double-blind: authors list names and affiliations.
  - Full and short papers appear in the proceedings; generative-AI use must be acknowledged and documented.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response stage, and camera-ready requirements.
- Confirm the review workflow and portal: K-CAP 2027 uses EasyChair; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at K-CAP, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle knowledge capture papers and explains the technical delta.
- [ ] The paper satisfies the current ACM two-column template and page limit, names its authors, and acknowledges generative-AI use.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A paper that only consumes an existing knowledge graph, with no acquisition, engineering, or maintenance contribution.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving K-CAP reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits better elsewhere: `international-semantic-web-conference` for knowledge graphs and linked data, `international-conference-on-principles-of-knowledge-representation-and-reasoning` for formal reasoning, `international-conference-on-discovery-science` for data-driven discovery. ISWC and KR are not fallbacks.

If it misses K-CAP's full-paper bar, recast it as a short or visionary paper. Because K-CAP skips even years, also check EKAW (knowledge engineering and management; it met in Turin in 2026, https://ekaw2026.di.unito.it/, no profile here) and the broader `acm-international-conference-on-information-and-knowledge-management`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Knowledge Capture (K-CAP)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / paper type / template / deadline / page limit / named authors / generative-AI acknowledgement / prior-publication rule / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
