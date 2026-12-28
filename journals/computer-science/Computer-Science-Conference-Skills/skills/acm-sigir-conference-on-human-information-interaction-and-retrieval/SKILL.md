---
name: acm-sigir-conference-on-human-information-interaction-and-retrieval
description: Use when targeting ACM SIGIR Conference on Human Information Interaction and Retrieval (CHIIR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for interactive IR.
---

# ACM SIGIR Conference on Human Information Interaction and Retrieval (CHIIR)

## Conference positioning

CHIIR is the ACM SIGIR conference on user-centered approaches to information access, seeking, retrieval, and use. It covers search behavior, interactive retrieval, exploratory search, and user-centered IR. It rewards an IR paper where user behavior and interaction design are part of the evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CHIIR / ACM SIGIR Conference on Human Information Interaction and Retrieval as the target venue.
- A manuscript in human information interaction needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, study-design, anonymity, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: human information interaction, search behavior, interactive retrieval, exploratory search, and user-centered IR.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CHIIR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: describe methods and the interaction context in enough detail to replicate an experiment or judge the rigor of qualitative work; the 2027 call asks for this. Lack of topical fit is a stated desk-reject ground.
- Contribution hook to foreground: for a full paper, an empirical result with its aim, methods, and findings stated in the abstract; for a perspective paper, a novel idea or insight on approaches, challenges, theory, or method that can move the field.
- Scope vocabulary to use naturally in the abstract and introduction: human information interaction, search behavior, interactive retrieval, exploratory search, and user-centered IR.
- Official anchor domain: chiir.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in interactive
  IR and the author can say why CHIIR reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `acm-sigir-conference-on-research-and-development-in-information-retrieval` (SIGIR), `acm-chi-conference-on-human-factors-in-computing-systems` (CHI), `acm-ieee-joint-conference-on-digital-libraries` (JCDL),
  `conference-and-labs-of-the-evaluation-forum` (CLEF). Break ties by contribution type,
  evidence shape, reviewer community, and the current official CFP from chiir.org.

## What distinguishes this venue from its closest siblings

- **What CHIIR is.** The **ACM SIGIR** Conference on **Human Information Interaction and Retrieval** — interactive IR, search behavior, and user studies.
- **vs SIGIR.** SIGIR is system/algorithm-centered IR; CHIIR is the **human/interaction** side — route user-study and behavior work here.
- **vs CHI.** CHI is the broad HCI flagship; CHIIR is the IR-community's human-information venue.

## CHIIR-specific routing detail

- Prefer CHIIR when the research object is human information interaction: search behavior, exploratory retrieval, interactive IR, information seeking, recommendation interaction, or user-centered retrieval evaluation.
- Route core retrieval algorithms to SIGIR, and recommender algorithms to RecSys, when user interaction is secondary.
- CHIIR evidence should include user tasks, interaction logs or studies, search-session behavior, evaluation beyond offline ranking, and human-centered implications.

## Method & evidence bar

- Match the method to the question: for full papers, the CHIIR 2027 call names laboratory studies, field experiments, in situ observation, interviews, crowdsourcing, simulations of search behavior, and log analysis.
- For user studies, report participants, recruitment, tasks, interface, design, analysis, and ethics review; for qualitative work, give enough detail to judge its rigor.
- For system or simulation components, document baselines, data, and model settings, and show the effect on users or search behavior, not only on offline metrics.
- For CHIIR, the evidence must support the venue-specific signature: an IR paper where user behavior and interaction design are part of the evidence.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://chiir2027.github.io/full-papers.html (read 2026-12-27); short papers: https://chiir2027.github.io/short-papers.html. Series page: https://chiir.org/
- **Edition status:** CHIIR 2027 is March 7-11, 2027, Berlin. Its full-paper (October 15, 2026) and short-paper (October 29, 2026) deadlines have passed; no CHIIR 2028 call was found. The bullets below are **CHIIR 2027** rules.
- **Length:** full and perspective papers at most 10 pages, counting appendices and acknowledgements but not references; short papers at most 4 pages, excluding references and acknowledgements. ACM two-column `sigconf`; a separate abstract (at most 250 words) is mandatory for full papers.
- **Review:** double-blind, at least three reviewers plus a meta-reviewer; the call gives no rebuttal phase. The author list is frozen at the abstract deadline (full and perspective papers) or the submission deadline (short papers).
- **AI policy:** writing assistance needs no disclosure, but AI used to conduct the research does (https://chiir2027.github.io/generative-ai-policy.html). ACM Open covers the APC for participating institutions; otherwise the 2027 rate is $500 (ACM/SIG member) or $750 (non-member).
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, code-sharing rules, and camera-ready requirements.
- Confirm the portal: EasyChair (`conf=chiir27`) for 2027.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CHIIR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle interactive IR papers and explains the technical delta.
- [ ] The paper satisfies the current template, page limit, anonymity, preprint, and generative-AI rules.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A ranking or model improvement with no user, task, or interaction evidence.
- Study design, participants, or analysis described too thinly to judge or repeat.
- Claims about users in general that go beyond the sample, tasks, or logs studied.
- Content after the page limit, or links to extended versions or to repositories that reveal the authors (all listed in the 2027 desk-rejection policy).
- A contribution framed for a neighboring field while giving CHIIR reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `acm-sigir-conference-on-research-and-development-in-information-retrieval` for ranking or retrieval models, `acm-chi-conference-on-human-factors-in-computing-systems` for interaction findings beyond information seeking (both highly selective), and `acm-ieee-joint-conference-on-digital-libraries` for work on collections and archives. If the study is sound but small, consider a CHIIR short paper, or its demo, design, and resource papers; `european-conference-on-information-retrieval` is the broader IR option.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGIR Conference on Human Information Interaction and Retrieval (CHIIR)
[Contribution type] user study / interactive system / evaluation method / theory or model / simulation or log analysis / perspective
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / template / deadline / format / anonymity / preprint / ethics / AI-use / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
