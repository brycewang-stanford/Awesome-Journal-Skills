---
name: international-semantic-web-conference
description: Use when targeting International Semantic Web Conference (ISWC) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for semantic web.
---

# International Semantic Web Conference (ISWC)

## Conference positioning

International Semantic Web Conference (ISWC) is a top computer-science conference venue for semantic web, knowledge graphs, ontologies, linked data, reasoning, and web-scale knowledge infrastructure. It rewards a knowledge-graph or ontology paper grounded in semantic interoperability and real data use. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ISWC / International Semantic Web Conference as the target venue.
- A manuscript in semantic web needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: semantic web, knowledge graphs, ontologies, linked data, reasoning, and web-scale knowledge infrastructure.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ISWC's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat ISWC as a semantic web venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: semantic web, knowledge graphs, ontologies, linked data, reasoning, and web-scale knowledge infrastructure.
- Distinctive fingerprint for reviewer calibration: semantic, knowledge, graphs, ontologies, linked, data, reasoning, web-scale, infrastructure, venue-specific, contribution, iswc.
- Official anchor domain: semanticweb.org (one subdomain per year, such as iswc2026.semanticweb.org). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ISWC when the contribution is semantic web, linked data, ontologies, knowledge
  graphs, web-scale semantics, or semantic applications.
- Compare K-CAP for knowledge capture, KR for formal reasoning, CIKM for broader
  information/knowledge management, and database venues for data-management systems.

## What distinguishes this venue from its closest siblings

- **What ISWC is.** The **International Semantic Web Conference** — ontologies, knowledge graphs, linked data, reasoning over the web of data.
- **vs K-CAP.** K-CAP is **knowledge capture/acquisition**; ISWC is the broader semantic-web flagship.
- **vs KR / CIKM.** KR is formal reasoning, CIKM is applied IR/KM; ISWC centers web-scale knowledge representation.

## ISWC-specific routing detail

- Prefer ISWC when the contribution centers on semantic web infrastructure: linked data, ontologies, RDF/OWL/SPARQL, knowledge graphs on the web, semantic interoperability, or web-scale reasoning.
- Route knowledge-acquisition workflows to K-CAP, database engine contributions to ICDE, and pure recognition or extraction models to ICPR/ACL-family venues.
- ISWC evidence should include ontology or graph quality, interoperability, web-data assumptions, reasoning/query behavior, and reuse across semantic-web applications.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For ISWC, the evidence must support the venue-specific signature: a knowledge-graph or ontology paper grounded in semantic interoperability and real data use.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; reviewers punish overclaiming and hidden cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Newest published call: https://iswc2026.semanticweb.org/#/calls/research (read 2026-12-27). Series page: https://swsa.semanticweb.org/conferences/. Do not use `iswc.net`: it leads to the wearable-computing symposium held with UbiComp, a different ISWC.
- **Edition status:** ISWC 2026 (25th, Bari, October 25-29, 2026) has met; abstracts were due May 2 and papers May 7, 2026. ISWC 2027 (26th) is set for Montevideo, October 24-28, 2027, with only a save-the-date page at https://iswc2027.semanticweb.org/. The bullets below are **2026** research-track rules.
- **Length and format:** 15 pages excluding references and the generative-AI declaration; Springer LNCS style, PDF or HTML; annexes go after the references and do not count.
- **Review:** dual-anonymous, with a rebuttal period; abstract pre-submission is mandatory.
- **Required statements:** a Supplemental Material Statement (counted in the 15 pages) and a section titled "Declaration of use of Generative AI". Choose among the Research, Resources, and In-Use tracks; submitting the same work to two is rejected without review.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: EasyChair in 2026.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ISWC, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle semantic web papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ISWC reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses ISWC's bar, compare against `international-conference-on-knowledge-capture` / `international-conference-on-principles-of-knowledge-representation-and-reasoning` / `acm-international-conference-on-information-and-knowledge-management` / `the-web-conference`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Semantic Web Conference (ISWC)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
