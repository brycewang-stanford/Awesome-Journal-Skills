---
name: north-american-chapter-of-the-association-for-computational-linguistics
description: Use when targeting Annual Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics (NAACL), formerly the North American Chapter of the Association for Computational Linguistics, or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for NLP.
---

# Annual Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics (NAACL, formerly North American Chapter of the Association for Computational Linguistics)

## Conference positioning

NAACL is the conference of the Nations of the Americas Chapter of the Association for Computational Linguistics (ACL). It covers the full range of NLP and computational linguistics. It rewards a language paper that meets the same standard as the other main ACL conferences. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

**Name and rhythm.** Since a 2024 member vote, NAACL stands for the **Nations of the Americas Chapter of the ACL**; NAACL 2025 was the first edition under that name, so use it instead of "North American" in anything you submit. NAACL does not meet every year: it skips years when ACL itself is held in the Americas, so there was no NAACL 2023 or NAACL 2026.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names NAACL, the Annual Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics, or its former name, the North American Chapter, as the target venue.
- A manuscript in NLP or computational linguistics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, ARR-cycle, commitment, author-response, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: all areas of NLP and computational linguistics; topics and authors need no link to the Americas.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to NAACL's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: NAACL has no separate reviewers. Senior area chairs and program chairs decide from the ARR reviews and meta-review, and the regional chapter is not a lower evidence bar.
- Contribution hook to foreground: "a clear and substantive contribution to the field of NLP": methodological, empirical, theoretical, linguistic, resource-oriented, or on evaluation and reproducibility. Surveys and position papers need a substantial original synthesis or argument (2027 call).
- Scope vocabulary to use naturally in the abstract and introduction: NLP and computational linguistics.
- Official anchor domain: naacl.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to NAACL when the paper is an NLP contribution and the NAACL cycle is the right fit
  for timing or audience.
- Compare ACL and EMNLP for core NLP method or empirical-analysis reach. Use LREC for
  resource-centered work and specialized NLP venues when the contribution is narrow.

## What distinguishes this venue from its closest siblings

- **Geography & scale.** NAACL is the ACL's chapter for the **Americas**; recent editions were in Mexico City (2024) and Albuquerque (2025), and 2027 is in San Francisco.
- **Neighbors.** ACL is the international meeting and **EACL** the European chapter; EMNLP (SIGDAT) is the empirical-methods-framed venue in the same family.
- **Shared standards.** All run on the **ACL Rolling Review (ARR)** ecosystem, so format and review rules are largely shared — decide by **timing, host region, and audience**, not prestige.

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

- Official call: https://2027.naacl.org/calls/main_conference_papers/ (re-read 2026-12-27; the `naacl-skills` source map has more detail).
- **NAACL 2027 (San Francisco, June 1-5, 2027) is closed to new papers:** it drew on the ARR October 2026 cycle (submission October 12, 2026), and commitment closed December 23, 2026. Notification is February 10, 2027 and camera-ready March 3, 2027.
- **Length:** long papers 8 content pages and short papers 4, one extra page each at camera-ready; references are unlimited and a Limitations section is mandatory.
- **Review:** double-blind through ACL Rolling Review only, with no anonymity period. The cycle was shared with COLING 2027, and commitment names one primary venue.
- For the full workflow install `naacl-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, ARR checklist and author-response rules, and camera-ready requirements.
- Confirm the two-step route: submit to an ACL Rolling Review cycle on OpenReview, then commit the reviewed paper to NAACL.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at NAACL, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle NLP papers and explains the technical delta.
- [ ] The version sent to ARR is anonymous, includes a Limitations section, and has a completed Responsible NLP checklist.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Evaluation that is only a prompt table or cherry-picked generation examples.
- Missing dataset documentation, licensing, or annotation reliability.
- Claims of general language understanding from narrow English-only benchmarks.
- Breaches of ARR rules on length, Limitations, anonymity, or multiple submission; these stop the paper before it can be committed.
- A contribution framed for a neighboring field while giving NAACL reviewers too little technical or empirical substance.

## Re-routing decision

`annual-meeting-of-the-association-for-computational-linguistics` and `conference-on-empirical-methods-in-natural-language-processing` are not easier; choose them by calendar. A paper that NAACL does not take can keep its ARR reviews and be committed to a later *ACL venue, or be revised for a new cycle; for 2027, authors could name `international-conference-on-computational-linguistics` as a second choice at commitment. Narrower homes are `starsem-conference-on-computational-semantics`, `sigdial-conference-on-discourse-and-dialogue`, and, for speech, `interspeech`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Annual Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics (NAACL)
[Contribution type] method / empirical / theory / linguistic insight / resource / evaluation or reproducibility / survey or position
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / next edition / ARR cycle / commitment date / format / anonymity / Limitations / AI-use / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
