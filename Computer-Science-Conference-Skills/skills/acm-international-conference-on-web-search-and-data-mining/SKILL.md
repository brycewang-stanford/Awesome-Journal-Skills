---
name: acm-international-conference-on-web-search-and-data-mining
description: Use when targeting ACM International Conference on Web Search and Data Mining (WSDM) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for web search and mining.
---

# ACM International Conference on Web Search and Data Mining (WSDM)

## Conference positioning

WSDM is the annual ACM conference on search and data mining on the Web and Social Web: ranking, web mining, social/network data, ads, recommendation, and trustworthy web AI. It rewards a search or web-mining paper with strong retrieval/ranking baselines and platform-aware evaluation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names WSDM / ACM International Conference on Web Search and Data Mining as the target venue.
- A manuscript in web search needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, ethics-section, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: web search, ranking, web mining, social/network data, ads, recommendation, and trustworthy web AI.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to WSDM's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Ethics is part of the paper: the 2027 call asks for a section before the references that discusses possible negative societal impact and how to mitigate it.
- Acceptance weighs novelty, technical depth, elegance, practical or theoretical impact, and presentation (2027 call); papers unrelated to the conference theme are desk-rejected.
- Scope vocabulary to use naturally in the abstract and introduction: web search, ranking, web mining, social/network data, ads, recommendation, and trustworthy web AI.
- Official anchor domain: www.wsdm-conference.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in web search
  and mining and the author can say why WSDM reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing:
  `acm-sigir-conference-on-research-and-development-in-information-retrieval` (SIGIR), `the-web-conference` (WWW),
  `acm-international-conference-on-information-and-knowledge-management` (CIKM),
  `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` (KDD). Break ties
  by contribution type, evidence shape, reviewer community, and the current official CFP from
  www.wsdm-conference.org.

## What distinguishes this venue from its closest siblings

- **What WSDM is.** The **ACM** Conference on **Web Search and Data Mining** — web-scale search, mining, and recommendation.
- **Real neighbors.** SIGIR (IR), KDD (data mining), TheWebConf/WWW, CIKM.
- **Routing.** Web search/mining here; core IR to SIGIR, general mining to KDD.

## WSDM-specific routing detail

- Prefer WSDM when the core claim concerns web-scale search, ranking, recommendation, ads, social/network data, trustworthy web AI, or platform-aware mining.
- Route pure IR evaluation to SIGIR and broad data-mining methods to KDD.
- WSDM evidence should include retrieval/ranking baselines, web/platform data assumptions, user or traffic realism, and failure modes tied to online information environments.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://www.wsdm-conference.org/2027/cffp.html (WSDM 2027 full papers; facts below re-read on the calls, 2026-12-27). Series page: https://www.wsdm-conference.org/
- **Edition status:** WSDM 2027 is the 20th edition (Hong Kong, February 15-19, 2027) and all its paper deadlines have passed. For WSDM 2028 only a call for hosting proposals exists (region: the Americas): no city, dates, or CFP, so do not project the 2027 dates.
- **Verified essentials, WSDM 2027:** full papers at most 9 pages and short papers at most 4, counting figures, tables, and appendices but not references or the ethical-considerations section; `acmart` `[sigconf,anonymous,review]`; double-blind to PC and senior PC, while Associate Chairs see authorship.
- Submission was through Microsoft CMT; at most 10 full papers per author; the calls describe no rebuttal phase. Main-track papers may instead be offered "Findings of WSDM" (posters only; authors may withdraw instead; not in the 2026 call). ACM Open covers the APC for participating institutions; otherwise the 2027 rate is $500 (ACM/SIG member) or $750 (non-member).
- For the full workflow install `wsdm-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, external-repository rules, and camera-ready requirements.
- Confirm the portal for the next cycle: it changed from EasyChair (2026) to Microsoft CMT (2027).
- Plan for in-person presentation: WSDM 2027 has no remote participation, and an unpresented paper may be removed from the proceedings. Check registration and copyright forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at WSDM, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle web search and mining papers and explains the technical delta.
- [ ] The paper satisfies the current official template and anonymity requirements, and the ethics section sits before the references.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving WSDM reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `acm-sigir-conference-on-research-and-development-in-information-retrieval` for retrieval methods and evaluation, `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` for general mining methods, `the-web-conference` for the wider web, `acm-conference-on-recommender-systems` when recommendation is the whole claim. None of the four is an easier target.

**Fallback for solid but incremental or specialized work:** a Findings offer if the next edition keeps that track, `acm-international-conference-on-information-and-knowledge-management` (broader), or `european-conference-on-information-retrieval` (retrieval and recommendation).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM International Conference on Web Search and Data Mining (WSDM)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / external links / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
