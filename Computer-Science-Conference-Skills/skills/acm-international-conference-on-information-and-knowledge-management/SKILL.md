---
name: acm-international-conference-on-information-and-knowledge-management
description: Use when targeting ACM International Conference on Information and Knowledge Management (CIKM) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for information and knowledge management.
---

# ACM International Conference on Information and Knowledge Management (CIKM)

## Conference positioning

ACM International Conference on Information and Knowledge Management (CIKM) is an annual ACM conference that joins information retrieval, knowledge management, and databases, with data mining and knowledge graphs also in scope. It rewards a paper at the IR/data/knowledge boundary with practical evaluation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CIKM / ACM International Conference on Information and Knowledge Management as the target venue.
- A manuscript in information retrieval needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, track-choice, GenAI-disclosure, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: information retrieval, knowledge management, databases, data mining, and knowledge graphs.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CIKM's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: choose the track by maturity. Full Research is for "core technical contributions"; Short Research takes ongoing work, recent insights, and concise contributions, including preliminary but empirically validated ideas.
- Contribution hook: the 2026 full-paper call expects "innovative, significant, and reproducible research" on the acquisition, organisation, storage, retrieval, or analysis of information and knowledge.
- Scope vocabulary to use naturally in the abstract and introduction: information retrieval, knowledge management, databases, data mining, and knowledge graphs.
- Official anchor: https://conferences.cs.umbc.edu/cikm/ (series page; http://www.cikmconference.org/ carries the same text, but its https address fails, checked 2026-12-28). Each edition has its own host site. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to CIKM when the paper combines information retrieval, knowledge management, databases,
  data mining, or applied information systems for a broad information/knowledge audience.
- Do not send every IR, database, or KR paper to CIKM. Compare SIGIR/ECIR for retrieval,
  SIGMOD/VLDB/ICDE for database systems, and KR/K-CAP/ISWC for knowledge representation.

## What distinguishes this venue from its closest siblings

- **What CIKM is.** The **ACM** Conference on **Information and Knowledge Management** — three blended communities: **IR, knowledge management, and databases** (the submission tracks are by paper type, not by field: Full Research, Short Research, Applied Research, Resource and Demonstration at CIKM 2026).
- **vs SIGIR.** SIGIR is IR-pure; CIKM is broader (KM + DB alongside IR) — route DB/KM-flavored work here.
- **vs KR / ISWC.** KR is formal reasoning, ISWC is semantic web; CIKM is applied information/knowledge systems.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For CIKM, the evidence must support the venue-specific signature: a paper at the IR/data/knowledge boundary with practical evaluation.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official full-paper call, CIKM 2026 (35th edition, Rome, November 7-11, 2026; latest published call): https://cikm2026.diag.uniroma1.it/full-research-papers/ (read for the CIKM depth pack, 2026-12-27).
- Edition status: CIKM 2026 has met. The series page (re-read 2026-12-27) names Sydney, Australia for CIKM 2027. The dates are not settled: the event organizer's holding page, https://cikm2027.org/, gives 1-5 November 2027 at the International Convention Centre Sydney, while sponsor [ACM SIGWEB's calendar](https://www.sigweb.org/conference/36th-acm-international-conference-on-information-and-knowledge-management-cikm/) gives October 25-29, 2027 (both read 2026-12-28). No 2027 call, deadlines or tracks were found.
- Verified essentials, CIKM 2026, as of 2026-12-27:
  - Full Research: at most 10 pages including appendices, plus up to 2 reference-only pages. Short 4, Applied 7, Resource 4, Demo 4 pages, appendices included, with references and the GenAI disclosure section not counted.
  - Full and Short tracks are double-blind; Applied, Resource and Demo are single-blind (authors named). The published schedule has no author-response step.
  - Every submission needs a "GenAI Usage Disclosure" section, and at least one author nominated as a reviewer in EasyChair (missing nomination = desk rejection).
  - Open access with an APC for authors outside ACM Open institutions unless waived; at least one author presents in person.
- For the full workflow install `cikm-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response step (none in 2026), and camera-ready requirements.
- Portal: EasyChair for CIKM 2026, one named track per paper; the 2027 portal is not announced.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CIKM, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle information and knowledge management papers and explains the technical delta.
- [ ] The "GenAI Usage Disclosure" section is present, an author is nominated as reviewer, and anonymity matches the track (authors are named in Applied, Resource, and Demo).
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CIKM reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `acm-sigir-conference-on-research-and-development-in-information-retrieval` or `acm-international-conference-on-web-search-and-data-mining` for search and ranking, `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` for data mining, `ieee-international-conference-on-data-engineering` for database engineering, `the-web-conference` when the question is about the Web itself. Move there for fit; they are not easier targets.
- **Right field, smaller result:** CIKM's Short, Resource, or Demonstration track (choose it before submitting: in 2026 the short-paper deadline fell two months before the full-paper decisions), `european-conference-on-information-retrieval` (ECIR) for retrieval work, or PAKDD and DASFAA (outside this bundle) for mining and databases.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM International Conference on Information and Knowledge Management (CIKM)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / reviewer nomination / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
