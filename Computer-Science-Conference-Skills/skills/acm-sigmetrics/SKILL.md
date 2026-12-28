---
name: acm-sigmetrics
description: Use when targeting ACM SIGMETRICS (SIGMETRICS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for performance measurement.
---

# ACM SIGMETRICS (SIGMETRICS)

## Conference positioning

SIGMETRICS is the annual conference of the ACM special interest group of that name on the design, modeling, measurement, and performance analysis of computer systems. Its papers appear in the journal POMACS. It rewards a performance paper where measurement design or analytical model is the contribution. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names SIGMETRICS / ACM SIGMETRICS as the target venue.
- A manuscript in performance evaluation needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, track-choice, anonymity, resubmission, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: performance evaluation, queueing, measurement, modeling, networks, systems, and stochastic analysis.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to SIGMETRICS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat SIGMETRICS as performance modeling and measurement: queueing, stochastic analysis, workload characterization, and principled evaluation are the center. A networking or systems paper belongs here only when performance methodology is the contribution.
- Contribution hook to foreground: a well-motivated problem in computer systems, a principled solution using modeling, measurement, and performance analysis, and empirical validation through simulation or implementation (a typical good submission in the 2027 call; the Theory track wants progress on a theoretical problem).
- Scope vocabulary to use naturally in the abstract and introduction: performance evaluation, queueing, measurement, modeling, networks, systems, and stochastic analysis.
- Official anchor domain: www.sigmetrics.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in performance
  measurement and the author can say why SIGMETRICS reviewers are the primary audience, not
  merely a convenient deadline.
- Closest roster neighbors to compare before final routing: `ieee-infocom` (INFOCOM), `acm-international-symposium-on-high-performance-parallel-and-distributed-computing` (HPDC), `acm-workshop-on-hot-topics-in-networks` (HotNets), `acm-sigcomm` (SIGCOMM), and IMC (`imc-skills`) when the contribution is Internet measurement itself. Break ties by contribution type, evidence shape, reviewer community, and
  the current official CFP from www.sigmetrics.org.

## SIGMETRICS-specific routing detail

- Prefer SIGMETRICS when the novelty is a performance-measurement method, stochastic/queueing model, workload characterization, or evaluation design that explains why systems behave as observed.
- Route provocative early networking theses to HotNets, mature networking mechanisms to SIGCOMM/NSDI, and parallel/distributed runtime or scheduling papers to HPDC unless the measurement/modeling method is the contribution.
- Do not treat "we measured speedups" as SIGMETRICS fit by itself; the paper needs a reusable performance lens, validated model, or measurement methodology.

## Method & evidence bar

- Match evidence to the track (2027 has five: Learning, Measurement & Applied Modeling, Systems, Theory, and Operational Systems): precise models, assumptions, and complete proofs for theory; sound data collection and analysis for measurement; a performance model plus simulation or implementation for systems; analysis of the algorithm or its use in a system for learning; lessons from a production system in significant use for operational systems, where academic novelty is not required.
- For empirical claims, use appropriate baselines, sensitivity analyses, and workload characterization, and check any model against measurement or simulation.
- Separate engineering effort from research contribution: name the model, method, bound, or tradeoff.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from the performance question and show why existing models, measurements, or policies do not answer it.
- State the model and main results early; use evaluation sections that answer research questions, not a tour of every run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://www.sigmetrics.org/sigmetrics2027/pages/cfp.html (depth-pack source map, verified 2026-12-27); series home: https://www.sigmetrics.org/
- Verified essentials, as of 2026-12-27:
  - SIGMETRICS 2027 (Atlanta, June 7-10, 2027) has summer, fall and winter deadlines; the winter one is abstract January 4, 2027, paper January 11, 2027 (AoE). Papers are published in the journal POMACS.
  - Up to 20 pages in single-column `acmsmall` including tables and figures, references unlimited; an appendix may only justify technical correctness.
  - Double-anonymous. First-round outcomes are Accept with Shepherding, Resubmit (to one of the next three deadlines, as a new submission) or Reject (12-month bar). The call describes no author rebuttal.
  - AI/LLM use is disclosed in the Methods section, and authors declare at submission what data and code they will release. One senior co-author must be nominated as a referee, with exemptions.
- For the full workflow install `sigmetrics-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, reproducibility expectations, and camera-ready requirements.
- Review workflow and portal: HotCRP, one site per deadline. No artifact-evaluation track is described for 2027. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at SIGMETRICS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle performance measurement papers and explains the technical delta.
- [ ] The paper satisfies the current official template and anonymity rules, discloses AI use in the Methods section, and comes with the reproducibility declaration and the referee nomination.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Speedups reported with no performance model, measurement method, or insight a reader could reuse.
- Modeling assumptions chosen for tractability and never justified, or proof gaps in the central result.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving SIGMETRICS reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere, not easier:** `acm-sigcomm` or `usenix-symposium-on-networked-systems-design-and-implementation` for a networked system, `usenix-symposium-on-operating-systems-design-and-implementation` for a systems contribution, IMC (`imc-skills`) for Internet measurement, `ieee-infocom` for network protocols and algorithms, and `neural-information-processing-systems` for a learning result with no systems payoff.

**If the topic fits but the result is smaller:** the performance conferences outside this bundle, such as IFIP Performance, ACM/SPEC ICPE, or MASCOTS, or a SIGMETRICS workshop.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGMETRICS (SIGMETRICS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / track / format / anonymity / ethics / AI-use / reproducibility declaration / referee nomination / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
