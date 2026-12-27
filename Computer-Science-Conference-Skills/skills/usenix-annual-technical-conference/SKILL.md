---
name: usenix-annual-technical-conference
description: Use when targeting the ACM SIGOPS Annual Technical Conference (ACM SIGOPS ATC), formerly the USENIX Annual Technical Conference (USENIX ATC), which USENIX ended after 2025, or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for systems.
---

# ACM SIGOPS Annual Technical Conference (ATC, formerly USENIX Annual Technical Conference, USENIX ATC)

## Conference positioning

ACM SIGOPS Annual Technical Conference (ATC), formerly the USENIX Annual Technical Conference (USENIX ATC), is a top computer-science conference venue for systems research, operating systems, storage, networking, security, cloud, and practical infrastructure. It rewards a practical systems paper with a built artifact, clean evaluation, and reusable lessons. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

**Venue status (checked 2026-12-27).** USENIX ended USENIX ATC after the July 2025 edition, so there is no USENIX ATC to submit to. ACM SIGOPS now runs the **ACM SIGOPS Annual Technical Conference (ATC)**, starting with ATC 2026, and describes it as "now an ACM conference, but with the same community and scope as before." The next edition is ATC 2027 (Rennes, France, June 28 - July 1, 2027). Cite the USENIX name only for papers up to 2025.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ATC, ACM SIGOPS ATC, or its former name, USENIX ATC / USENIX Annual Technical Conference, as the target venue.
- A manuscript in systems research needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: systems research, operating systems, storage, networking, security, cloud, and practical infrastructure.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ATC's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat ATC as a systems venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: systems research, operating systems, storage, networking, security, cloud, and practical infrastructure.
- Distinctive fingerprint for reviewer calibration: operating, storage, networking, security, cloud, practical, infrastructure, venue-specific, contribution, sigops, usenix.
- Official anchor domain: atc.sigops.org (USENIX keeps the archive of editions up to 2025 at https://www.usenix.org/conferences/byname/131). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in systems and
  the author can say why ATC reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `ieee-infocom` (INFOCOM), `eurosys`
  (EuroSys), `usenix-conference-on-file-and-storage-technologies` (FAST), `architectural-
  support-for-programming-languages-and-operating-systems` (ASPLOS). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  atc.sigops.org.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; systems reviewers look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For ATC, the evidence must support the venue-specific signature: a practical systems paper with a built artifact, clean evaluation, and reusable lessons.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers: https://atc.sigops.org/2027/call-for-papers/ (ACM SIGOPS ATC 2027, read 2026-12-27). End of the USENIX series: https://www.usenix.org/blog/usenix-atc-announcement
- Verified for ATC 2027:
  - One deadline, **January 19, 2027** (AoE, no extensions); notification April 27, 2027.
  - Long papers up to 12 pages and short up to 6, **including appendices**, excluding references; two-column, 10-point on 12-point leading. The 2027 call does not ask for the separate extended abstract that ATC 2026 required; the first round is based on the first two pages, and may use more if submission numbers allow.
  - Double-blind, and a system name already public must be replaced; the Operational Systems track may identify the organization when anonymity is impractical. **At most 2 submissions per author** (new in 2027).
  - Papers produced entirely or substantively by generative AI are barred. Author response lasts 72 hours, with no new experiments; acceptance is conditional on revisions approved by a shepherd, and one author must attend to present.
  - ACM open access: authors outside ACM Open pay an APC unless ACM grants a waiver (amount not stated in the call).
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: ATC 2027 uses HotCRP (https://atc27.hotcrp.com/) and the ACM `acmart` template with the `sigplan` option.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ATC, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle systems papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ATC reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses ATC's bar, compare against `acm-symposium-on-operating-systems-principles` / `usenix-symposium-on-operating-systems-design-and-implementation` / `usenix-symposium-on-networked-systems-design-and-implementation` / `acm-sigcomm`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGOPS Annual Technical Conference (ATC; formerly USENIX ATC)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
