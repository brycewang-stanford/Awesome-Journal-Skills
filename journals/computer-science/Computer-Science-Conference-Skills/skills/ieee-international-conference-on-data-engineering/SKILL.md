---
name: ieee-international-conference-on-data-engineering
description: Use when targeting IEEE International Conference on Data Engineering (ICDE) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for data engineering.
---

# IEEE International Conference on Data Engineering (ICDE)

## Conference positioning

The IEEE International Conference on Data Engineering (ICDE) is the annual IEEE conference on data management and data-intensive systems: data engineering, database systems, data streams, graph data, cloud data management, and analytics systems. It rewards a data-engineering paper with system or algorithm evidence on realistic data workloads. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICDE / IEEE International Conference on Data Engineering as the target venue.
- A manuscript in data engineering needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, artifact, conflict-of-interest, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: data engineering, database systems, data streams, graph data, cloud data management, and analytics systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICDE's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: a paper must match a listed topic area and matter to data engineers. The 2027 call treats work that purely advances data mining or machine learning as out of scope and may desk reject it.
- Contribution hook to foreground: an original data-engineering contribution or, for an Experiment, Analysis and Benchmark paper, "fundamentally new insight into the strengths and weaknesses of existing methods" or new ways to evaluate them (2027 call).
- Scope vocabulary to use naturally in the abstract and introduction: data engineering, database systems, data streams, graph data, cloud data management, and analytics systems.
- Official anchor domain: ieee-icde.org for the series; each call is on `icdeYYYY.github.io`. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Route to ICDE when the contribution is data engineering: scalable data systems, processing,
  integration, storage, data pipelines, or applied data-management infrastructure.
- Do not collapse ICDE into SIGMOD/VLDB or data-mining venues. Pick ICDE when engineering scale
  and data-system construction are central.

## ICDE-specific routing detail

- Prefer ICDE when the contribution is data engineering infrastructure: query processing, storage engines, transactions, data integration, streaming, indexing, provenance, or scalable data management.
- Route semantic-web and linked-data contributions to ISWC, and mining or learning methods to KDD or ICDM, unless the data-system mechanism is central.
- ICDE evidence should include system architecture, workload realism, scalability, correctness or consistency properties, and comparisons against mature database/data-management baselines.

## Method & evidence bar

- Compare against current strong systems and algorithms, and explain exactly what changes in the design, index, plan, or algorithm.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document datasets, workloads, hardware, configuration, tuning, and failure cases so the result can be reproduced.
- For ICDE, the evidence must support the venue-specific signature: a data-engineering paper with system or algorithm evidence on realistic data workloads.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; do not overclaim or hide cherry-picked results.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://icde2027.github.io/cf-research-papers.html (depth-pack source map, verified 2026-11-24; re-read 2026-12-27); series home: https://ieee-icde.org/
- Verified essentials for ICDE 2027 (Copenhagen, May 17-21, 2027), as of 2026-11-24; both research rounds (June 11 and November 11, 2026) have closed and no ICDE 2028 call is out:
  - Research and Experiment, Analysis and Benchmark papers: at most 12 pages excluding references and the AI-generated content declaration; no appendix.
  - Single-blind review with a rebuttal. Each round ends in Accept or Reject with no revision, and a rejected paper cannot return until a year after its previous submission date; only Round 1 desk rejects for conflict-of-interest, length or formatting errors could be resubmitted in Round 2 (https://icde2027.github.io/submission-guidelines.html, read 2026-12-28).
  - Code, data and other artifacts are expected at an openly accessible URL, or an explanation; Experiment, Analysis and Benchmark papers must provide all artifacts, with no exceptions. ORCIDs for all authors; at most 5 research-track papers per author per round.
- For the full workflow install `icde-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: Microsoft CMT for ICDE 2027. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICDE, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle data engineering papers and explains the technical delta.
- [ ] The paper meets the template and page limit, declares AI-generated content and conflicts of interest, and links its code and data or explains why not.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Benchmark-only gains with weak explanation of why the method works.
- Unrealistic workloads, missing baselines, or evaluation that cannot be reproduced.
- A pure data-mining or machine-learning advance with no data-engineering aspect.
- Length, formatting, conflict-of-interest, dual-submission, or artifact-link violations under the current-year policy (ICDE 2027 is single-blind, but a missing CMT profile for any author means desk rejection).
- An Experiment, Analysis and Benchmark paper without all the artifacts needed to reproduce it.

## Re-routing decision

- **Peers for another cycle, not a fallback:** `acm-sigmod-international-conference-on-management-of-data` and `international-conference-on-very-large-data-bases`. A paper rejected from ICDE may not return to ICDE for a year, so compare their calendars first.
- **Better fit elsewhere:** `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` when the mining method is the result.
- **Smaller or broader:** EDBT (pack `edbt-skills`), `acm-international-conference-on-information-and-knowledge-management`, or SSDBM and DASFAA (no profiles here).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Conference on Data Engineering (ICDE)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / review model / conflicts / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
