---
name: acm-sigir-conference-on-research-and-development-in-information-retrieval
description: Use when targeting ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for information retrieval.
---

# ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR)

## Conference positioning

ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR) is the annual conference of the ACM Special Interest Group on Information Retrieval. It covers search, ranking, recommendation, evaluation, conversational search, and retrieval-augmented systems. It rewards an IR paper with strong ranking baselines, test collections, and measurement validity. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names SIGIR / ACM SIGIR Conference on Research and Development in Information Retrieval as the target venue.
- A manuscript in information retrieval needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, track-choice, anonymity, test-collection, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: information retrieval, search, ranking, recommendation, evaluation, conversational search, and retrieval-augmented systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to SIGIR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: SIGIR 2027 decisions weigh novelty, technical depth, elegance, practical or theoretical impact, and presentation; at least three PC members and a senior PC member review each full paper.
- Contribution hook to foreground: an advance in information retrieval or access itself, whether theory, algorithm, evaluation, analysis, or application. Name the topic area: Agentic IR and Information Access through Generative AI are separate areas for the first time in 2027.
- Scope vocabulary to use naturally in the abstract and introduction: information retrieval, search, ranking, recommendation, evaluation, conversational search, and retrieval-augmented systems.
- Official anchor domain: sigir.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to SIGIR when the core contribution is information retrieval: ranking, search,
  evaluation, recommendation-adjacent retrieval, user search behavior, or retrieval systems.
- Compare ECIR for European IR, CHIIR for interactive IR, CIKM for broader information/knowledge
  management, and NLP venues for language-method contributions.

## What distinguishes this venue from its closest siblings

- **What SIGIR is.** The **ACM SIGIR** flagship for **information retrieval** — ranking, retrieval models, recommendation, and evaluation.
- **vs ECIR / CIKM / CHIIR.** ECIR is the European IR conference; CIKM blends IR+KM+databases; CHIIR is interactive/user-side IR. SIGIR takes work on any aspect of IR.
- **vs TREC.** TREC is an **evaluation campaign** (NIST test collections/shared tasks), not a paper conference — cite TREC for benchmarks, submit research to SIGIR.

## Method & evidence bar

- Compare against tuned, current retrieval or recommendation baselines on established test collections or interaction logs, and report rank-based metrics with significance tests across queries or users.
- When a foundation model is involved, show that the retrieval or access problem drives the work: the SIGIR 2027 call does not want general model papers that are only evaluated on IR benchmarks. Check for test-collection leakage, and validate LLM relevance judgments against human ones.
- For retrieval-augmented, conversational, or agentic systems, measure retrieval quality and groundedness separately from the fluency of the answer, and report cost or latency when efficiency is part of the claim.
- For new test collections, document the corpus, topics or queries, pooling, assessor instructions and agreement, and licensing.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the information need, task, and collection before the model name.
- Back example queries with per-query or per-topic analysis that shows where ranking improves and where it fails.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://sigir2027.org/pages/submit-full.html (read 2026-12-27); series home: https://sigir.org/
- Verified essentials, as of 2026-12-27:
  - SIGIR 2027 (50th, San Jose, July 2027) full papers: abstract January 14, 2027, paper January 21, 2027 (AoE).
  - At most 9 pages in two-column ACM `sigconf`, counting figures, tables, proofs, appendices and acknowledgements; references and any required generative-AI disclosure are not counted. CCS concepts and keywords are required.
  - Short papers: 4 pages plus references, abstract January 30, paper February 4, 2027.
  - Full, short, Reproducibility and Replicability, and Perspectives papers are double-anonymous; Resource, Demonstration and Industry papers are single-anonymous. Each full paper must nominate one qualified author as a reviewer. The author list freezes at abstract submission and every author needs a complete OpenReview profile. Generative AI used to create content is disclosed in a dedicated section (https://sigir2027.org/pages/policies.html).
  - The full-paper call mentions no rebuttal phase. Industry papers (up to 10 pages excluding references) are also due as abstracts January 14 and papers January 21, 2027.
- For the full workflow install `sigir-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response stage, and camera-ready requirements.
- Review workflow and portal: OpenReview for SIGIR 2027 full and short papers; EasyChair for the Resource, Demonstration, Reproducibility and Replicability, Perspectives, and Industry tracks. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at SIGIR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle SIGIR papers and explains the technical delta.
- [ ] The paper meets the chosen track's current page limit and anonymity mode, the generative-AI disclosure rule, and the reviewer-nomination and OpenReview-profile requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Gains over weak or untuned ranking baselines, or average improvements with no significance test.
- A general language-model paper that only uses IR benchmarks as its test bed.
- A new test collection without documented relevance judgments, assessor agreement, or licensing.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving SIGIR reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits better elsewhere: `conference-on-empirical-methods-in-natural-language-processing` for a language method, `acm-conference-on-recommender-systems` for recommendation without a retrieval question, `acm-sigir-conference-on-human-information-interaction-and-retrieval` for interactive IR and searcher behavior, `acm-international-conference-on-web-search-and-data-mining` for web search and mining.

If it misses the full-paper bar: `acm-international-conference-on-information-and-knowledge-management` is broader, and `european-conference-on-information-retrieval` stays within IR. SIGIR's own short-paper track suits a focused result, but choose it from the start: 2027 short papers are due February 4, before full-paper decisions on April 5, and one paper may not be in two SIGIR tracks at once.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track / deadline / page limit / anonymity mode of the track / generative-AI disclosure / OpenReview profiles / reviewer nomination / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
