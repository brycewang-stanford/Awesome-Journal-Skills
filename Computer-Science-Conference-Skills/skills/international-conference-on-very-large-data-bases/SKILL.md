---
name: international-conference-on-very-large-data-bases
description: Use when targeting International Conference on Very Large Data Bases (VLDB) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for database.
---

# International Conference on Very Large Data Bases (VLDB)

## Conference positioning

International Conference on Very Large Data Bases (VLDB) is the annual data-management conference of the VLDB Endowment, covering database systems, analytics, transactions, distributed data, and data-intensive applications; its research papers are submitted to the journal PVLDB. It rewards a database paper with archival systems depth and large-scale empirical credibility. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names VLDB / International Conference on Very Large Data Bases as the target venue.
- A manuscript in database systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, author-identification (single-blind), supplemental-material, one-shot-revision, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: database systems, data management, analytics, transactions, distributed data, and data-intensive applications.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to VLDB's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the category sets the expectations. Foundations and Algorithms papers rest on formal underpinnings; Systems papers on a principled design, a solid prototype, and end-to-end evaluation; Experiment, Analysis & Benchmark papers on new insight into existing methods or workloads; Scalable Data Science papers on real-world systems and what was learned at scale; Vision papers on new ideas and preliminary results.
- Contribution hook: the Volume 20 call wants data-management work "where systems issues play a significant role", building on papers from data management outlets (PVLDB, SIGMOD, ICDE, TODS) in a way that goes "beyond a syntactic citation".
- Scope vocabulary to use naturally in the abstract and introduction: database systems, data management, analytics, transactions, distributed data, and data-intensive applications.
- Official anchor domain: www.vldb.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to VLDB/PVLDB when the paper is database research with substantial data-management
  contribution and fits the VLDB community and submission model.

## What distinguishes this venue from its closest siblings

- **What VLDB is.** The **Very Large Data Bases** conference, publishing through **PVLDB (Proceedings of the VLDB Endowment)** on a **rolling monthly** submission model.
- **vs SIGMOD.** SIGMOD (ACM) is the cycle-deadline DB flagship; VLDB's rolling PVLDB pipeline is the practical routing difference.

## VLDB-specific routing detail

- Prefer VLDB when the contribution is data-management research at large scale: database systems, query processing, transactions, storage, data integration, streams, or analytics infrastructure.
- Route SIGMOD when the ACM flagship cycle/community is the better fit, ICDE for data-engineering breadth, and data-mining papers to KDD/ICDM/SDM.
- VLDB evidence should include scale, workloads, system design, reproducibility, correctness tradeoffs, and practical data-management implications.

## Method & evidence bar

- For systems/data papers, use realistic workloads, data sizes, and baselines; for theory papers, give exact statements and complete proofs.
- Explain the data model, assumptions, complexity, and implementation details at the level reviewers can audit.
- Connect the result to a durable database, algorithmic, or theoretical problem rather than a one-off benchmark.
- For VLDB, the evidence must support the venue-specific signature: a database paper with archival systems depth and large-scale empirical credibility.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the formal or systems problem and the new capability the paper creates.
- Use figures or examples to make the model clear before dense proof or system detail.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official guidelines: https://www.vldb.org/2027/submission-guidelines.html (facts below from the `vldb-skills` source map, re-verified 2026-12-28). Series page: https://www.vldb.org/
- **PVLDB Volume 20 / VLDB 2027** (Athens, August 23-27, 2027): papers go to PVLDB, not to the conference. Deadlines fall on the 1st of each month at 5:00 PM Pacific, with a mandatory abstract by the 25th of the month before; the last Volume 20 deadline is March 1, 2027. Volume 21 rules were not yet published.
- **Review is single-blind:** names and affiliations must appear on the first page.
- **Length, excluding references:** Regular Research and Experiment, Analysis & Benchmark 12 pages, Scalable Data Science 8, Vision 6; appendices and acknowledgements count. PVLDB template is mandatory.
- **Outcomes:** accept, one-shot revision (up to 2.5 months), or reject with a 12-month resubmission embargo. Supplemental material is mandatory unless its absence is reasonably explained; Experiment, Analysis & Benchmark papers must link the full reproducibility package at first submission; at most two submissions per author per month and twelve per volume.
- For the full workflow install `vldb-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, one-shot-revision rules, and camera-ready requirements.
- Confirm the portal: Microsoft CMT, one site per PVLDB volume.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at VLDB, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent data-management papers and explains the technical delta.
- [ ] Author names and affiliations are on the first page, appendices fit inside the page limit, and supplemental material is in a public archive or its absence is explained.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Benchmark gains with no explanation of why the method generalizes.
- Theory result whose significance is unclear outside a narrow variant.
- Missing implementation details or proof gaps in the central claim.
- Formatting, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving VLDB reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` for data mining, PODS (outside this bundle) for database theory. `acm-sigmod-international-conference-on-management-of-data` and `ieee-international-conference-on-data-engineering` share the field; choose them for cycle and community, not as a fallback.
- **Solid but narrower:** EDBT or DASFAA (outside this bundle), `acm-international-conference-on-information-and-knowledge-management` for work closer to information management, or a VLDB demonstration or workshop. A rejected paper cannot return to PVLDB for 12 months.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Very Large Data Bases (VLDB)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / single-blind author block / ethics / AI-use / supplemental material / one-shot revision / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
