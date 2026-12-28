---
name: ieee-infocom
description: Use when targeting IEEE INFOCOM (INFOCOM) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for networking.
---

# IEEE INFOCOM (INFOCOM)

## Conference positioning

IEEE INFOCOM is the annual networking conference of the IEEE Communications Society, open to both theoretical and systems research on protocols, performance, wireless, and distributed network algorithms. It rewards a networking paper with solid analytical or empirical performance evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names INFOCOM / IEEE International Conference on Computer Communications as the target venue.
- A manuscript in computer communications needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, page-limit, AI-disclosure, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: computer communications, networks, protocols, performance, wireless, and distributed network algorithms.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to INFOCOM's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: an automated system matches each manuscript to committee members by comparing it with their representative publications. Name the networking subproblem and its standard terms early, so that the paper reaches the right experts.
- Contribution hook: the 2027 call solicits "significant and innovative research contributions to the field of computer and data communications networks". It covers both theoretical and systems research, so make clear which kind of result the paper offers.
- Scope vocabulary to use naturally in the abstract and introduction: computer communications, networks, protocols, performance, wireless, and distributed network algorithms.
- Official anchor domain: ieee-infocom.org (each edition has its own subdomain, such as infocom2027.ieee-infocom.org; infocom.info only served an old conference program). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the central contribution is about communication networks, not a general optimization or learning method with a network as its example.
- Closest neighbors to compare: `acm-sigcomm` (SIGCOMM), `acm-conext` (CoNEXT), `acm-mobicom` (MobiCom), `acm-sigmetrics` (SIGMETRICS).

## What distinguishes this venue from its closest siblings

- **What INFOCOM is.** The **IEEE** networking conference — broad coverage including **performance modeling, optimization, and theory** alongside systems, larger than the ACM venues.
- **vs SIGCOMM.** SIGCOMM (ACM) is the measurement/systems-forward flagship; bring analytical/performance work to INFOCOM.
- **vs CoNEXT.** CoNEXT (ACM SIGCOMM) targets emerging experimental networking; differentiate by community (IEEE vs ACM) and contribution style.

## INFOCOM-specific routing detail

- Prefer INFOCOM when the paper is IEEE networking research: network algorithms, protocols, wireless/mobile networking, measurement, modeling, or communication-network performance.
- Route systems-heavy networking to SIGCOMM/CoNEXT/NSDI, broader computer-systems artifacts to EuroSys, and security/privacy networking to NDSS/WiSec when threat model dominates.
- INFOCOM evidence should include network model or deployment assumptions, protocol analysis, simulation or measurement validity, scalability, and performance tradeoffs.

## Method & evidence bar

- For analytical and algorithmic papers, state the network model and its assumptions, prove the claims, and check them in simulation or on traces; for systems papers, build enough to measure the design under realistic traffic.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For INFOCOM, the evidence must support the venue-specific signature: a networking paper with solid analytical or empirical performance evidence.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a networking problem and show why existing models, algorithms, or protocols fall short.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result and its proof in the paper itself; no appendix, supplement, or technical report outside the 9 pages can carry it.

## Official-cycle checklist

- Official call: https://infocom2027.ieee-infocom.org/call-papers and https://infocom2027.ieee-infocom.org/submission-guidelines (INFOCOM 2027; taken from the INFOCOM depth pack's official source map, verified 2026-12-27).
- Verified essentials, INFOCOM 2027 (46th edition, Honolulu, 24-27 May 2027), as of that date:
  - The cycle is closed (papers were due 31 July 2026, notification 8 December 2026) and no INFOCOM 2028 call was published.
  - At most 10 pages, of which everything except references must fit in 9, in the unmodified IEEEtran 10-point conference format; double-blind; at most five submitted papers per author.
  - Citing an extended or technical report is prohibited, even an anonymous one, as is linking extra proofs; an anonymous code or data repository is encouraged.
  - AI use that directly affects the scientific conclusions needs a "Use of AI Disclosure" section, which counts as main text. The published pages mention an early-reject stage but no rebuttal.
- For the full workflow install `infocom-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, early-reject stage, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at INFOCOM, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle networking papers and explains the technical delta.
- [ ] Everything except references, appendices included, fits the 9 pages; no extended report or extra proof is cited or linked; and the "Use of AI Disclosure" section is there if the work needs it.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to current protocols or algorithms, or a network model whose assumptions are not justified.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving INFOCOM reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `acm-sigmetrics` for performance modeling as such, `acm-mobicom` or `acm-mobisys` for built mobile and wireless systems, `acm-conext` or `usenix-symposium-on-networked-systems-design-and-implementation` for experiment-led networking. These are selective conferences of their own, not a second chance.
- **Right field, smaller result:** an INFOCOM workshop, a demo or poster (two-page abstracts for 2027 are due January 8, 2027), or the Communications Society's broader conferences, IEEE ICC and GLOBECOM (outside this bundle).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE INFOCOM (INFOCOM)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / anonymous code repository / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
