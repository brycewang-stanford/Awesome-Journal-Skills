---
name: european-conference-on-information-retrieval
description: Use when targeting European Conference on Information Retrieval (ECIR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for information retrieval.
---

# European Conference on Information Retrieval (ECIR)

## Conference positioning

ECIR is the annual European conference on information retrieval, backed by the BCS Information Retrieval Specialist Group, covering IR methods, evaluation, search interaction, recommender systems, and retrieval applications. It rewards a retrieval paper suited to the European IR community and rigorous evaluation culture. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, and AI-use policy every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ECIR / European Conference on Information Retrieval as the target venue.
- A manuscript in IR methods needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, track-choice, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: IR methods, evaluation, search interaction, recommender systems, and retrieval applications.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ECIR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Track choice: ECIR 2027 made IR for Good a core conference track and strongly encourages authors of societally motivated papers to submit there.
- Contribution to show: for a full paper, research that "makes, or has the potential to make, a significant contribution to the field" of IR (2027 call).
- Scope vocabulary to use naturally in the abstract and introduction: IR methods, evaluation, search interaction, recommender systems, and retrieval applications.
- Official anchor domain: www.ecir2027.co.uk (each edition has its own site). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ECIR when the paper is information retrieval and the European IR conference community
  or cycle is the best fit.
- Compare SIGIR for flagship IR, CHIIR for interactive IR, CIKM for broader
  information/knowledge management, and ACL/EMNLP when NLP modeling is central.

## What distinguishes this venue from its closest siblings

- **What ECIR is.** The **European Conference on Information Retrieval** (BCS IRSG-backed, Springer LNCS) — the European IR venue. It began as a meeting for young researchers, and the BCS page still describes it as a forum for early-career researchers.
- **vs SIGIR.** SIGIR (ACM) is the global IR flagship; ECIR is the European counterpart — same field, route by cycle/community.
- **vs CIKM / CHIIR / TREC.** CIKM is IR+KM+DB, CHIIR is interactive IR, TREC is an evaluation campaign.

## Method & evidence bar

- Pick the evaluation that fits the ECIR topic: test collections for ranking, temporal or user-based splits for recommendation, and user studies or simulation for search interaction.
- Tune baselines as carefully as the proposed method, and test whether the difference holds across topics, users, or collections.
- For LLM-based search, RAG, or agentic workflows, isolate what the retrieval component contributes and rule out test data seen in pretraining.
- For evaluation research, show how a new metric or benchmark changes conclusions compared with existing measures.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Introduce the search or recommendation problem and its users before the architecture.
- Fit the argument into the LNCS page limit: appendices count toward it, so the main evaluation table and its analysis belong in the body.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://www.ecir2027.co.uk/call-for-full-papers (ECIR 2027 full papers, read 2026-12-27). The edition list, with a link to each year's site, is on the BCS Information Retrieval Specialist Group page: https://www.bcs.org/membership-and-registrations/member-communities/information-retrieval-specialist-group/conferences-and-events/european-conference-on-information-retrieval/
- Verified essentials, ECIR 2027 (49th edition, Southampton, UK, 21-25 March 2027), as of that date:
  - The full-paper deadline has passed (abstract 21 September, paper 5 October, notification 7 December 2026). No ECIR 2028 call was found; the BCS page was still inviting bids to host it.
  - Full papers: up to 12 pages in Springer LNCS format plus unlimited reference pages. Appendices count toward the 12 and go before the references; over-length papers are desk-rejected.
  - Double-blind, a first-stage review followed by a discussion led by a meta-reviewer; strong papers not accepted may be invited as findings papers. Submission is through EasyChair, and the author list cannot change after submission.
  - Proceedings in Springer LNCS; one author must register and present in person. Short, resource, replicability, IR-for-Good and demo papers have separate calls.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, code/data expectations, and camera-ready requirements. The 2027 call describes no rebuttal.
- Check each track's registration, presentation, and Consent-to-Publish requirements.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ECIR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle information retrieval papers and explains the technical delta.
- [ ] The paper satisfies the current official template, page-limit, anonymity, and ethics requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Ranking or recommendation results reported against old or untuned baselines.
- Offline metric gains presented as user benefit with no interaction evidence.
- Over-length papers, including appendices: the ECIR 2027 call desk-rejects them.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ECIR reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `acm-sigir-conference-on-human-information-interaction-and-retrieval` for interactive IR and user studies, `acm-conference-on-recommender-systems` for recommendation, `acm-international-conference-on-information-and-knowledge-management` for work that spans IR, data, and knowledge management, and an ACL-family venue only when language modeling is the core contribution. `acm-sigir-conference-on-research-and-development-in-information-retrieval` is the field's flagship, not a fallback.

**Smaller or more specific:** ECIR's own short, resource, replicability, or demo calls, and `conference-and-labs-of-the-evaluation-forum` for evaluation studies on shared collections.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] European Conference on Information Retrieval (ECIR)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / track / author list / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
