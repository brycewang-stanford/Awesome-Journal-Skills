---
name: starsem-conference-on-computational-semantics
description: Use when targeting StarSem Conference on Computational Semantics (*SEM, officially the Joint Conference on Lexical and Computational Semantics) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for computational semantics.
---

# StarSem Conference on Computational Semantics (*SEM)

Official name: Joint Conference on Lexical and Computational Semantics (*SEM).

## Conference positioning

StarSem Conference on Computational Semantics (*SEM) is an annual ACL-family conference on any aspect of natural language semantics and its computational modelling. It rewards a semantics paper where meaning representation and linguistic validity are core evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names *SEM / StarSem Conference on Computational Semantics as the target venue.
- A manuscript in semantics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, Limitations-section, submission-route (direct or ARR), or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: semantics, meaning representation, semantic parsing, inference, and evaluation of meaning.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to *SEM's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: reviewers in 2027 must justify in writing the paper's potential lasting impact, and this counts in the overall recommendation. A strong linguistic or behavioral question does not also need a new method or the latest models.
- Contribution hook to foreground: an explicit research question. The 2027 form asks whether it mainly yields findings about language, about people, or about automatic language processing; no type is preferred.
- Scope vocabulary to use naturally in the abstract and introduction: semantics, meaning representation, semantic parsing, inference, and evaluation of meaning.
- Official anchor: the edition site, https://starsem-2027.github.io/ for 2027. Do not use starsem.org: on 2026-12-27 it looked like a repurposed site, mixing a *SEM 2019 page with blog posts and unrelated repair-service links, and its home page had no link to the current edition. Quote annual rules only after opening the edition site and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile when the paper asks a question about meaning; theoretical and practical work, neural
  and symbolic, is welcome.
- Closest roster neighbors: `conference-on-computational-natural-language-learning` (CoNLL) for
  cognitively or scientifically motivated NLP, `sigdial-conference-on-discourse-and-dialogue` (SIGDIAL)
  for discourse and dialogue, and `international-conference-on-computational-linguistics` (COLING) for
  wider computational linguistics.

## What distinguishes this venue from its closest siblings

- **What *SEM is.** The **Joint Conference on Lexical and Computational Semantics** (launched by ACL **SIGLEX + SIGSEM**; the 2027 edition is organized and sponsored by SIGLEX) — meaning representation, word-sense and semantic-role work, semantic parsing, and entailment.
- **vs ACL/EMNLP.** The flagship ACL-family venues also take semantics; choose *SEM when the lexical/computational-semantics community is the primary audience.

## *SEM-specific routing detail

- Prefer *SEM when the contribution is meaning representation, lexical semantics, semantic parsing, inference, entailment, semantic role labeling, or evaluation of meaning.
- Route broad NLP models to ACL/EMNLP/NAACL when semantics is only one benchmark slice.
- *SEM evidence should foreground linguistic validity, annotation design, meaning-theoretic assumptions, error categories, and cross-dataset or cross-linguistic semantics when claimed.

## Method & evidence bar

- Use task-appropriate baselines, multiple datasets or languages when the claim is broad, and error analysis that explains model behavior.
- For LLM work, control for data leakage, prompt sensitivity, evaluation contamination, and human-evaluation reliability.
- For resources, document annotation, licensing, demographics, quality control, and intended use.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the language phenomenon, task, or system behavior before the model name.
- Connect examples to measured errors; do not present anecdotal examples as evidence.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers: https://starsem-2027.github.io/calls/ (*SEM 2027, 16th edition, a one-day conference co-located with ACL 2027 in Kyoto, August 18 or 19, 2027; read 2026-12-27).
- Verified for *SEM 2027:
  - Direct submission deadline April 12, 2027 (AoE); commitment of already reviewed ARR papers by **March 19, 2027**; notification May 22, 2027.
  - Long papers up to 8 pages of content and short up to 4, plus unlimited references; one extra page if accepted. Reviewers need not check appendices.
  - A **Limitations section is mandatory**; an ethics statement is encouraged. Both go after the conclusion, outside the page limit.
  - No anonymity period is required, following ACL and ARR policy; the call does not spell out the review-anonymity rules, so check the ARR formatting requirements it links. Work under review elsewhere is allowed if declared at submission.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response stage, and camera-ready requirements.
- Confirm the review workflow and portal: *SEM 2027 takes direct submissions through OpenReview (link not yet posted on 2026-12-27) in the ARR format, plus ARR commitments.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at *SEM, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle computational semantics papers and explains the technical delta.
- [ ] The paper follows the ARR format, has the mandatory Limitations section, and declares any parallel submission.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Evaluation that is only a prompt table or cherry-picked generation examples.
- Missing dataset documentation, licensing, or annotation reliability.
- Claims of general language understanding from narrow English-only benchmarks.
- Formatting, anonymity, external-link, or supplement violations under the current-year policy; for 2027, also a missing Limitations section or work under review elsewhere that was not declared.
- A contribution framed for a neighboring field while giving *SEM reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `sigdial-conference-on-discourse-and-dialogue` when discourse or dialogue is the core, `conference-on-computational-natural-language-learning` when the question is cognitive or about language learning, `international-conference-on-computational-linguistics` for wider scope.

Check the calendar: CoNLL 2027 closes on March 18, before *SEM's direct deadline, and COLING 2027 is closed. *SEM accepts a declared parallel submission, so a second venue can be planned in advance if its own rules allow that. ACL, EMNLP, NAACL, and EACL are broader venues, not a fallback.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] StarSem Conference on Computational Semantics (*SEM)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / ARR format / submission route and deadline / anonymity / Limitations / ethics / AI-use / parallel-submission declaration / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
