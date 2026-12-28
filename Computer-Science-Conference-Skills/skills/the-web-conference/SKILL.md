---
name: the-web-conference
description: Use when targeting The Web Conference (WWW) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for web and AI.
---

# The Web Conference (WWW)

Current editions are titled The ACM Web Conference (ACM/SIGWEB has run the series since 2022).

## Conference positioning

The Web Conference (WWW) is ACM's annual conference on the Web as a technical infrastructure and a socio-economic system, covering web systems, web mining, social platforms, search, recommendation, web economics, and responsible web AI. It rewards a paper that answers a question about the Web itself, with evidence from open-web data, user behavior, or platform structure. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names WWW / The Web Conference as the target venue.
- A manuscript in web systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: web systems, web mining, social platforms, search, recommendation, web economics, and responsible web AI.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to WWW's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the 2027 "Brave New Ideas for the Future of the Web" track accepts less experimental maturity for a genuinely new idea, but not a survey, an incremental result, or a pure vision paper: some technical, theoretical, or empirical support is still required. Its first page must say what is brave and new.
- Contribution hook: answer "a specific Web-related scientific research challenge". The 2027 scope is understanding, evaluating, or improving the Web, explaining its impact, or making it more accessible, fair, and accountable.
- Scope vocabulary to use naturally in the abstract and introduction: web systems, web mining, social platforms, search, recommendation, web economics, and responsible web AI.
- Official anchor domain: www2027.thewebconf.org (each edition has its own subdomain; series home https://thewebconf.org/). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the research question is about the Web itself: its infrastructure, content, users, or economy.
- Closest neighbors to compare: `acm-sigir-conference-on-research-and-development-in-information-retrieval` (SIGIR), `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` (KDD), `acm-international-conference-on-web-search-and-data-mining` (WSDM), `acm-international-conference-on-information-and-knowledge-management` (CIKM).

## Method & evidence bar

- For papers with a technical method, compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Where a method or model is the contribution, report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For WWW, the evidence must support the venue-specific signature: an answer to a question about the Web itself, drawn from open-web data, user behavior, or platform structure. Using Web data only as a testbed is not enough.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://www2027.thewebconf.org/research-track-papers/ (WWW 2027, Dublin, May 10-14, 2027; rules verified 2026-12-27 in the depth pack's source map). The 2027 long, short, industry-paper, and resource deadlines have passed; the PhD symposium (January 6, 2027) and the industry showcase and innovation forum (both January 7, 2027) were still open on 2026-12-27 (https://www2027.thewebconf.org/important-dates/). WWW 2028 is announced for Edmonton with no dates or call.
- Verified for WWW 2027 only:
  - Long papers: 8 self-contained main pages, then references and an optional appendix, at most 12 pages in total. Short papers: 4 pages including references and appendix. ACM double-column `sigconf`.
  - The first page must state the relevance to the Web and to the track. Papers that merely use a Web dataset, API, or social network are out of scope and desk-rejected.
  - Double-blind for long and short papers; a November 2026 notice asks authors not to post papers under review on arXiv or other preprint servers during the review period. At most 7 submissions per author per submission type; author list final at the abstract deadline.
  - ACM open access: outside ACM Open, the subsidized 2027 APC is $500 (ACM/SIG member) or $750 (non-member). Each accepted paper needs its own in-person, non-student registration.
- For the full workflow install `the-web-conference-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: WWW 2027 uses OpenReview (the 2026 research tracks used EasyChair); confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at WWW, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent papers from the same Web track and explains the technical delta.
- [ ] The first page states the relevance to the Web and the track, the paper is anonymous and inside the page limit, and no preprint is posted during the review period.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Work that merely uses a Web dataset, API, or social network (the 2027 call desk-rejects it), or a first page that does not state the relevance to the Web and the track.
- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving WWW reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `acm-sigir-conference-on-research-and-development-in-information-retrieval` or `acm-international-conference-on-web-search-and-data-mining` for search and recommendation methods, `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` for mining methods, a general ML venue when the Web is only the source of the data. All are competitive, so change venue for fit alone.
- **Web question, smaller result:** a WWW short paper (a choice made before submission, since the 2027 short deadline fell before the long-paper reviews came out), `acm-international-conference-on-information-and-knowledge-management` (CIKM), or, outside this bundle, ICWSM for social-media studies and ACM Web Science for interdisciplinary ones.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] The Web Conference (WWW)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
