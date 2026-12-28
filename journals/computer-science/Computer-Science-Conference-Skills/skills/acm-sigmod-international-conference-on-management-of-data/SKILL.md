---
name: acm-sigmod-international-conference-on-management-of-data
description: Use when targeting ACM SIGMOD International Conference on Management of Data (SIGMOD) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for database.
---

# ACM SIGMOD International Conference on Management of Data (SIGMOD)

## Conference positioning

The ACM SIGMOD International Conference on Management of Data (SIGMOD) is the annual data-management conference of ACM's Special Interest Group on Management of Data; its research papers appear in the journal PACMMOD. It rewards a data-management paper with strong systems or algorithmic contribution and realistic workloads. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names SIGMOD / ACM SIGMOD International Conference on Management of Data as the target venue.
- A manuscript in database systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: database systems, query processing, data management, transactions, data lakes, and ML for data systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to SIGMOD's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as data-management specialists. Query processing, transactions, storage, workload realism, and system architecture must be clear.
- Contribution hook to foreground: a concrete data-management problem, its technical contributions, and their place in the database literature. The submission form asks for a justification of relevance (1000 characters); pure ML or data-mining advances are out of scope and can be desk-rejected.
- Scope vocabulary to use naturally in the abstract and introduction: database systems, query processing, data management, transactions, data lakes, and ML for data systems.
- Official anchor domain: sigmod.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Route to SIGMOD when the contribution is database systems, query processing, data management,
  transactions, indexing, or large-scale data infrastructure with systems evidence.
- Do not route generic data-mining or ML papers here. Compare VLDB/PVLDB for database research
  with its own submission mechanics and ICDE for data-engineering scope.

## What distinguishes this venue from its closest siblings

- **What SIGMOD is.** ACM's main conference on **data management** — query processing, storage, transactions, and systems.
- **vs VLDB.** Both publish research papers in a journal: VLDB in **PVLDB (Proceedings of the VLDB Endowment)** with monthly deadlines, SIGMOD in **PACMMOD (Proceedings of the ACM on Management of Data)** with four rounds per conference cycle. Same field, different submission machinery.
- **Routing.** Both are top DB venues; pick by submission model/cycle, and send theory to PODS, data mining to KDD/ICDM.

## SIGMOD-specific routing detail

- Prefer SIGMOD when the paper's main result is in data management: query processing, transactions, storage engines, data integration, systems, analytics, or database theory with systems relevance.
- Route VLDB when the cycle/community fit is better, ICDE for broader data engineering, and KDD/ICDM for mining methods rather than database-system contributions.
- SIGMOD evidence should show database architecture, workload realism, scalability, correctness/consistency properties, and comparison to mature data-management systems.

## Method & evidence bar

- For systems/data papers, use realistic workloads, data sizes, and baselines; for theory papers, give exact statements and complete proofs.
- Explain the data model, assumptions, complexity, and implementation details at the level reviewers can audit.
- Connect the result to a durable database, algorithmic, or theoretical problem rather than a one-off benchmark.
- For SIGMOD, the evidence must support the venue-specific signature: a data-management paper with strong systems or algorithmic contribution and realistic workloads.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the formal or systems problem and the new capability the paper creates.
- Use figures or examples to make the model clear before dense proof or system detail.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://2028.sigmod.org/calls/sigmod-research/ (read 2026-12-27); series home: https://sigmod.org/
- Verified essentials, as of 2026-12-27:
  - SIGMOD 2028 (Seoul, June 17-23, 2028) research papers have four rounds, due January 17, April 17, July 17 and October 17, 2027 (AoE), with abstracts and conflicts one week earlier. Accepted papers are published in the journal PACMMOD.
  - 12 pages excluding references in two-column ACM `sigconf`; an appendix only as a separate PDF. Anything but references after page 12 is a desk reject.
  - Double-anonymous, with author feedback and Accept / Minor Revision / Major Revision / Reject outcomes. A rejection bars resubmission for 12 months or 3 rounds, whichever is less.
  - Per author: at most 10 research submissions over the four rounds and 3 in any one round (the call says "per cycle"). ORCIDs for all authors at abstract submission.
- For the full workflow install `sigmod-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: Microsoft CMT (https://cmt3.research.microsoft.com/SIGMOD2028/). Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at SIGMOD, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle SIGMOD, VLDB, and ICDE papers and explains the technical delta.
- [ ] The paper type is right: Experiments & Analysis and Data-Intensive & Data Science papers need their title suffix. An E&A paper must submit its code and artifacts; benchmark and DI&DS papers should provide theirs in an anonymous repository.
- [ ] The PDF is anonymous, in `sigconf`, and has only references after page 12.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Benchmark gains with no explanation of why the method generalizes.
- Theory result whose significance is unclear outside a narrow variant.
- Missing implementation details or proof gaps in the central claim.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving SIGMOD reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere, not a softer bar:** `international-conference-on-very-large-data-bases` or `ieee-international-conference-on-data-engineering` for the same field on another calendar; `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` for mining methods; PODS (no profile in this bundle) for database theory.
- **Broader options:** EDBT (no profile) or `acm-international-conference-on-information-and-knowledge-management`; a system demonstration or workshop suits early work. After a rejection, observe the resubmission bar above before returning to SIGMOD.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGMOD International Conference on Management of Data (SIGMOD)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / paper type / round deadline / format / anonymity / conflicts / AI-use / artifacts / author feedback and revision plan
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
