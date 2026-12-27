---
name: text-retrieval-conference
description: Use when targeting Text REtrieval Conference (TREC) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for retrieval evaluation.
---

# Text REtrieval Conference (TREC)

## Conference positioning

Text REtrieval Conference (TREC) is NIST's annual evaluation campaign for retrieval evaluation, tracks, test collections, search tasks, and NIST-style benchmarking. It is not a paper-submission venue: teams register, submit system runs, and describe what they did in the proceedings. It rewards track participation that contributes to or learns from shared evaluation and test collections. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names TREC / Text REtrieval Conference as the target venue.
- A manuscript in retrieval evaluation needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: retrieval evaluation, tracks, test collections, search tasks, and NIST-style benchmarking.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to TREC's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat TREC as a retrieval evaluation venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: retrieval evaluation, tracks, test collections, search tasks, and NIST-style benchmarking.
- Distinctive fingerprint for reviewer calibration: retrieval, evaluation, tracks, test, collections, search, tasks, nist-style, benchmarking, venue-specific, contribution, trec, nist.
- Official anchor domain: trec.nist.gov. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in retrieval
  evaluation and the author can say why TREC reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `acm-sigir-conference-on-research-
  and-development-in-information-retrieval` (SIGIR), `european-conference-on-information-
  retrieval` (ECIR), `acm-international-conference-on-information-and-knowledge-management`
  (CIKM), `acm-sigir-conference-on-human-information-interaction-and-retrieval`
  (CHIIR). Break ties by contribution type, evidence shape, reviewer community, and the current
  official CFP from trec.nist.gov.

## What distinguishes this venue from its closest siblings

- **What TREC is.** The NIST **Text REtrieval Conference** — an **evaluation campaign** building shared test collections and running tracks, not a standard paper venue.
- **vs SIGIR / ECIR / CIKM.** Those are research conferences; TREC produces benchmarks/tracks the IR field then evaluates against.
- **Routing.** Use TREC collections in your SIGIR/ECIR/CIKM paper; participate in TREC tracks for shared-task results.

## TREC-specific routing detail

- Prefer TREC when the work is an information-retrieval evaluation campaign, track participation, test collection, shared task, retrieval benchmark, or evaluation methodology.
- Route spoken language technology to INTERSPEECH or IEEE ASLI and user-centered search behavior to CHIIR when campaign-style text retrieval evaluation is not the core.
- TREC evidence should explain track rules, run configuration, test collection, metrics, pooling or judging assumptions, and what the evaluation teaches beyond leaderboard rank.

## Method & evidence bar

- Submit runs that answer a question: vary one component at a time and include a plain baseline run, so the track's judgments teach something.
- Record for each run the corpus version, topics, manual or automatic status, models, and external data, and check the track's guidelines for what must be declared.
- Interpret scores with the track's own metrics, the pooling and judging procedure, and per-topic variation; do not compare raw scores across tracks or years.
- For runs built on LLMs, state the model version and prompts, and say whether LLM judging was involved in the evaluation.
- For TREC, the evidence must support the venue-specific signature: a retrieval paper that contributes to or learns from shared evaluation tracks and test collections.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Describe the track, task, and run configurations before the model name.
- In the notebook paper, use per-topic failures to explain results, including runs that did not work.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for participation: https://trec.nist.gov/cfp.html (TREC 2026, read 2026-12-27); how TREC works: https://trec.nist.gov/howto.html
- Verified, as of that date:
  - Participation in TREC 2026 has ended (conference November 16-18, 2026, at NIST in Gaithersburg with remote attendance). NIST says TREC 2027 starts in early 2027; no 2027 call was posted.
  - Papers are not submitted for review: "rather than submitting papers for review, you register to participate and submit results and a description of what you did." Participants write a "notebook paper", due in October, and revise it for the proceedings, typically by January or early February. NIST states that notebooks are not peer-reviewed and count as unreviewed working papers. No length or format rules appear on the pages read.
  - In 2026, applications were accepted until late May (the how-to page advises registering by March), and most tracks took runs between June and August under their own guidelines. Past participants must register again each year.
  - All submitted results are published in the proceedings with the organization named; advertising claims based on TREC results are prohibited.
  - The seven 2026 tracks were AutoJudge, Change Detection, Million LLM, RAG, RAGTIME, User Simulation, and VQA; TRECVID and TAC have been folded back into TREC. Track proposals for TREC 2027 were due September 27 (https://trec.nist.gov/cftracks.html), and that page places the 2027 conference in November 2027.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Register and submit through NIST's Evalbase (https://ir.nist.gov/evalbase); read each track's own guidelines for run format and deadline. Checklist items about anonymity, rebuttal, or camera-ready apply to the paper you later send to a reviewed venue.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at TREC, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle retrieval evaluation papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- TREC has no peer-review desk reject; the practical failures are missing the registration window or a track's run deadline, or breaking its run format.
- A notebook paper that lists scores without saying what was run or what was learned.
- Advertising claims based on TREC results, which NIST prohibits.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving TREC reviewers too little technical or empirical substance.

## Re-routing decision

If the work is a paper rather than a track participation, or misses the current tracks, compare against `acm-sigir-conference-on-research-and-development-in-information-retrieval` / `european-conference-on-information-retrieval` / `acm-international-conference-on-information-and-knowledge-management` / `acm-sigir-conference-on-human-information-interaction-and-retrieval`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Text REtrieval Conference (TREC)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
