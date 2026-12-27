# MLSys Skills

**English** | [简体中文](README.zh-CN.md)

Twelve agent skills for papers at the Conference on Machine Learning and Systems
(MLSys) — the venue for work where machine learning and computer systems constrain and
reshape each other. The pack covers the full lifecycle: deciding whether a project is
genuinely ML-systems co-design, choosing between the research and industrial tracks,
building an evaluation that survives systems reviewers, fitting the argument into the
10-page two-column body, surviving the venue's unusually short author-response window,
and converting acceptance into camera-ready publication on proceedings.mlsys.org plus
Availability / Functional / Reproducible artifact badges.

Official basis re-checked on 2026-12-27: the MLSys 2027 Call for Papers (research and
industrial tracks; archive snapshot of 2026-11-27, because the rebuilt mlsys.org renders
its pages in the browser), the 2027 organizer and dates pages, and archive snapshots of
the 2026 calls, artifact-evaluation call, committee page, and registration FAQ. MLSys
2027 submissions closed on October 30, 2026; no 2028 call exists. Every cycle-specific fact is traced to its source URL
in [`resources/official-source-map.md`](resources/official-source-map.md), and the one item no official text settles (registration fee amounts) is flagged 待核实 there rather than guessed.

## What makes MLSys different

This pack is written around the venue's distinctives, not generic conference advice:

- **Two reviewer cultures.** Program committees mix ML researchers with systems,
  architecture, and compiler people; a paper must name a reusable mechanism (systems
  lens) *and* show quality is preserved (ML lens). Several skills teach writing and
  responding for both audiences at once.
- **Benchmark rigor as identity.** The MLPerf Training methodology was published in
  MLSys's own proceedings, and its measurement culture — defined workloads, run rules,
  tails not means — is the evaluation standard reviewers apply.
- **Badge-driven artifact evaluation.** A separate post-acceptance committee runs your
  code and awards Availability, Functional, and Reproducible badges, with Distinguished
  Artifact Awards on top; packaging for re-measurement is a first-class skill here.
- **A compressed rebuttal.** The 2026 cycle gave authors four days between review
  release and response deadline, and 2027 plans three or four — rebuttal strategy at MLSys is a scheduling problem.
- **Two tracks since 2026.** The research track demands novelty under full double-blind;
  the industrial track wants production-scale design and benchmarks, novelty explicitly
  not required, with company identity allowed to remain visible.
- **Mandatory AI-usage disclosure and an authorship quota (new in 2027).** Every
  submission must carry an "AI Usage Disclosure" section after the references, and
  papers that push any author over the quota are desk-rejected.
- **Performance claims with four coordinates.** Throughput, latency tails, memory, and
  cost travel together; naked speedups are treated as marketing.

## Skills

### Getting in

- [`mlsys-topic-selection`](skills/mlsys-topic-selection/SKILL.md) — apply the co-design
  test, route against OSDI/SOSP/NSDI/ASPLOS/ATC/EuroSys and the ML conferences, choose
  research vs industrial track, and compress the contribution into one testable sentence.
- [`mlsys-experiments`](skills/mlsys-experiments/SKILL.md) — defend workload
  representativeness, enforce baseline tuning symmetry, report the
  throughput/latency/memory/cost quartet, and build ablations that attribute gains to
  mechanisms.
- [`mlsys-writing-style`](skills/mlsys-writing-style/SKILL.md) — open with a measured
  bottleneck, name the mechanism, structure the evaluation as research questions
  (including the mandatory "when does it not help" and "what does it cost"), and
  compress into 10 two-column pages.
- [`mlsys-related-work`](skills/mlsys-related-work/SKILL.md) — cover the five literature
  lanes of a field scattered across venues, cite version-pinned open-source systems,
  handle arXiv-first prior work, and write a delta statement both reviewer cultures
  accept.

### Submitting and being reviewed

- [`mlsys-submission`](skills/mlsys-submission/SKILL.md) — audit the 10-page body,
  separate appendix upload, full-author references, the mandatory AI Usage Disclosure,
  the authorship quota, double-blind-with-arXiv-allowed anonymity (under a different
  system name and title), dual-submission exceptions, and desk-reject triggers.
- [`mlsys-supplementary`](skills/mlsys-supplementary/SKILL.md) — split body versus
  appendix knowing reviewers are not obliged to read the appendix, structure the
  separate file for auditability, and keep traces and configs blinded.
- [`mlsys-reproducibility`](skills/mlsys-reproducibility/SKILL.md) — pin the system
  layer from driver to interconnect, separate ML randomness from systems noise, choose
  trial counts and variance reporting, and run the fresh-machine drill.
- [`mlsys-review-process`](skills/mlsys-review-process/SKILL.md) — model the OpenReview
  pipeline, the two-culture reviewer pool, industrial-track review axes, and what
  decisions actually turn on.
- [`mlsys-author-response`](skills/mlsys-author-response/SKILL.md) — run the three-to-four-day
  response clock: hour-zero triage, the two runnable experiments, and reply skeletons
  for the classic systems-reviewer objections.

### After acceptance

- [`mlsys-camera-ready`](skills/mlsys-camera-ready/SKILL.md) — de-anonymize without
  leaking debris, restore production context with employer approval, reconcile
  rebuttal promises, and sequence against the artifact deadline and the reserved-ticket
  registration window.
- [`mlsys-artifact-evaluation`](skills/mlsys-artifact-evaluation/SKILL.md) — target
  badges honestly, tier claims by the hardware evaluators can access, package with
  pinned system layers, and stay responsive through the anonymous evaluation window.
- [`mlsys-workflow`](skills/mlsys-workflow/SKILL.md) — plan the annual cycle backward
  from the October deadline with GPU time as the critical path, pre-commit the
  response-week protocol, and assign the five ownership hats.

## How the skills chain together

A typical research-track project touches the pack in this order:

1. **Route** — `mlsys-topic-selection` runs the co-design test and the track decision;
   if the answer is "route elsewhere," stop here and save a year.
2. **Design the evidence** — `mlsys-experiments` fixes workloads, baselines, and the
   reporting quartet *before* GPU-hours are spent; `mlsys-reproducibility` sets up the
   measurement harness and environment pins at the same time, because retrofitting
   them after the sweep means re-running the sweep.
3. **Write** — `mlsys-writing-style` shapes the first page and the RQ-structured
   evaluation; `mlsys-related-work` builds the five-lane positioning;
   `mlsys-supplementary` splits body from the separately-uploaded appendix.
4. **Ship** — `mlsys-submission` runs the compliance and desk-reject audit;
   `mlsys-workflow` has been tracking gates and owners since step 1.
5. **Defend** — `mlsys-review-process` interprets the review packet;
   `mlsys-author-response` executes the response-week clock.
6. **Deliver** — `mlsys-camera-ready` and `mlsys-artifact-evaluation` run in parallel
   after acceptance, sharing the same weeks and mostly the same people.

Industrial-track projects skip nothing: they swap the novelty framing for design-
methodology depth and add an internal-approval owner (see `mlsys-workflow`).

## Who this pack is for

- Research groups deciding whether their systems result belongs at MLSys or at
  OSDI/ASPLOS/NSDI — and what changes if the answer is MLSys.
- Industry teams considering the industrial track (since 2026), where the bar is
  benchmark and methodology depth rather than novelty, and where the first author and
  the majority of authors must be from industry.
- Authors who have an acceptance and now face the camera-ready / artifact-evaluation /
  registration pile-up in the weeks after notification (late January to mid-April in the
  2026 cycle, later in 2027).
- Agents drafting, auditing, or responding on behalf of any of the above, with the
  source map keeping them honest about which facts are verified and which are 待核实.

## Resources

| Resource | Purpose |
| --- | --- |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional abstract/introduction rewritten from product-announcement voice into the MLSys arc: measured bottleneck → insight → named mechanism → ranged payoff → honest tradeoff. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Five verified MLSys-native exemplars (FlexFlow/SOAP, MLPerf Training, FedProx, transformer-inference scaling, AWQ) plus the misattribution traps (vLLM, PipeDream, FlashAttention are *not* MLSys papers). |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Source URL and access date for every 2026- and 2027-cycle fact, the machine-readable rules block, and the list of open and recheck items. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live links: the CFPs, the AE call, dates page, OpenReview group, proceedings archive, registration FAQ. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter that bends the shared ML-conference reproducibility kit toward system-layer pinning and badge-tier packaging. |

## Verified 2027-cycle anchors (current; submissions closed)

- Tenth conference, June 21-25, 2027, Hyatt Regency Bellevue. Paper deadline was
  October 30, 2026 (21:00 UTC), on OpenReview.
- The review calendar is **published in two versions**. The archived call (2026-11-27)
  lists reviews January 18, responses January 21, notifications February 28, 2027; the
  newer dates page lists February 12, February 16, and March 16, 2027. Check
  https://mlsys.org/2027/dates and OpenReview, and keep authors available for both.
- 10 pages excluding references; the AI Usage Disclosure section is mandatory and is not
  counted. A preprint is allowed, but under a different system name and title.
- Authorship quota: from 2 papers (all single-author) to 20 (all with ten authors);
  author lists frozen at the deadline. At least one author per paper signs up for
  reciprocal reviewing.
- General Chair Joseph Gonzalez; Program Chairs Rashmi Vinayak and Song Han.

## Verified 2026-cycle anchors (historical)

- Ninth conference, May 18-22, 2026, Hyatt Regency Bellevue; began as SysML (2018,
  Stanford), renamed MLSys with the 2020 Austin edition.
- Paper deadline October 30, 2025; reviews January 12; responses January 16;
  notifications January 25-26, 2026.
- Submissions: two-column, 10 pages excluding references, all authors listed per
  reference, unlimited appendix as a separate simultaneous upload that reviewers need
  not read.
- Double-blind with arXiv posting allowed; industrial-track papers hide author names
  but may keep company identity.
- Artifact evaluation: submission by March 8, 2026; evaluators at work March 8 -
  April 8; results April 16; single-blind; badges Availability, Functional,
  Reproducible; Distinguished Artifact Awards.
- The 2026 cycle ran on HotCRP (`mlsys26.hotcrp.com`); 2027 moved to OpenReview.
- Leadership (rotates yearly): General Chair Luis Ceze; Program Chairs Zhihao Jia and
  Aakanksha Chowdhery. No publication charge is stated in any call; open proceedings at proceedings.mlsys.org.

## Maintenance notes

- Reopen mlsys.org, the CFP, the AE call, and the OpenReview group before any
  deadline-sensitive advice; MLSys restructures its calls between cycles, and the
  Industrial Track is only two cycles old.
- The camera-ready deadline, any presentation obligation, and the MLSys 2027 artifact call are
  not on a public page as of 2026-12-27, and registration fee amounts are still 待核实 — do not
  let an agent state them as fact until re-checked.
- Treat every 2026 date in this pack as a historical anchor describing the venue's
  shape, and every 2027 rule as valid for MLSys 2027 only.
