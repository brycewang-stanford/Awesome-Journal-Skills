---
name: european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery
description: Use when targeting European Conference on Machine Learning and Principles and Practice of Knowledge Discovery in Databases (ECML PKDD) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for AI/data mining.
---

# European Conference on Machine Learning and Principles and Practice of Knowledge Discovery in Databases (ECML PKDD)

## Conference positioning

The European Conference on Machine Learning and Principles and Practice of Knowledge Discovery in Databases (ECML PKDD) is an annual conference held in Europe that covers machine learning, knowledge discovery, and data mining, from methods to applications. It rewards a solid ML or data-mining paper that machine-learning and data-mining readers can both use. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ECML PKDD / European Conference on Machine Learning and Principles and Practice of Knowledge Discovery in Databases as the target venue.
- A manuscript in ML or knowledge-discovery research needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, track, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: ML and knowledge-discovery research (from any region; the conference is European, the topic need not be) across methods, mining, applications, and data-centric AI.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ECML PKDD's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Research Track papers are evaluated on contribution to the state of the art, technical excellence, potential impact, and clarity, and judged on the 16-page paper alone (2027 call).
- Contribution hook to foreground: name the substantial contribution and its field (machine learning, knowledge discovery, or data mining), and show it can be reproduced; the call strongly encourages reproducible-research practice.
- Scope vocabulary to use naturally in the abstract and introduction: ML and knowledge-discovery research across methods, mining, applications, and data-centric AI.
- Official anchor domain: ecmlpkdd.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Use this profile when the paper advances a learning or mining method, or what can be discovered
  from data with one; an application alone belongs in another track.
- Closest roster neighbors to compare before final routing: `ieee-international-conference-on-data-mining` (ICDM), `siam-international-conference-on-data-mining` (SDM), `asian-conference-on-machine-learning` (ACML), `the-web-conference` (WWW).

## What distinguishes this venue from its closest siblings

- **What ECML-PKDD is.** The **European** Conference on **Machine Learning and Principles and Practice of Knowledge Discovery in Databases** — ML and data mining in one program. Research Track papers appear in Springer LNCS; Journal Track papers appear in *Machine Learning* or *Data Mining and Knowledge Discovery*.
- **vs ICML / NeurIPS.** Those are larger, more selective ML conferences; choose by strength and kind of contribution, not by the authors' region.
- **vs KDD.** ACM KDD is the data-mining flagship; ECML-PKDD pairs ML with knowledge discovery.

## ECML PKDD-specific routing detail

- Prefer ECML PKDD when the contribution is ML/data-mining/knowledge-discovery research with algorithmic, applied, or discovery-process novelty.
- Route top-general ML method claims to ICML/NeurIPS/ICLR.
- ECML PKDD evidence should connect learning/mining method, data assumptions, discovery task, baselines, and practical knowledge-discovery value.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For ECML PKDD, the evidence must support the venue-specific signature: a solid ML or data-mining paper whose contribution is clear to ML and data-mining readers alike.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://ecmlpkdd.org/2027/submissions-research-track/ (ECML PKDD 2027 Research Track, read 2026-12-27); AI policy: https://ecmlpkdd.org/2027/ai-use-policy/; Journal Track: https://ecmlpkdd.org/2027/submissions-journal-track/ (both read the same day).
- Verified essentials, ECML PKDD 2027 (Eindhoven, 30 August to 3 September 2027), as of that date:
  - Research Track is upcoming: OpenReview opens 1 February, abstracts due 5 March, papers 12 March, notification 26 May 2027 (AoE).
  - At most 16 pages in Springer LNCS LaTeX format, references included; over-length papers are rejected without review. An appendix goes in a separate file (10 MB limit) that reviewers need not read.
  - Double-blind. At least one eligible author per paper must commit to reviewing. Outcomes are proceedings (LNCS), an invitation to the Findings track, or rejection.
  - Material use of generative AI must be described in a "Use of Generative AI" section, which does not count toward the page limit; non-disclosure can lead to desk rejection.
  - The separate Journal Track (Machine Learning, or Data Mining and Knowledge Discovery) takes submissions from 30 November 2026 to 31 January 2027, subject to an intake cap per journal that can close it earlier. Its rules differ: single-blind review, at most 21 pages including references, and submission to both the journal's system and OpenReview.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, any author response (the 2027 date list shows none), and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ECML PKDD, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle AI/data mining papers and explains the technical delta.
- [ ] The paper fits 16 LNCS pages with references, is anonymized, has a "Use of Generative AI" section where needed, and has an eligible author committed to reviewing.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- Evidence that only appears in the additional-materials file.

## Re-routing decision

- **Better fit elsewhere (more selective):** `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` or `ieee-international-conference-on-data-mining` for stronger data-mining results. A real-world application without methodological novelty belongs in ECML PKDD's own Applied Data Science Track (https://ecmlpkdd.org/2027/submissions-ads-track/, read 2026-12-28).
- **Broader or less selective:** `asian-conference-on-machine-learning`, `international-conference-on-discovery-science`, or PAKDD (no profile here). A promising paper that misses the proceedings may be offered the Findings of ECML PKDD; the 2027 call describes it as by invitation, not as a separate submission.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] European Conference on Machine Learning and Principles and Practice of Knowledge Discovery in Databases (ECML PKDD)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / track / reviewing commitment / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
