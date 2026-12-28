---
name: european-chapter-of-the-association-for-computational-linguistics
description: Use when targeting Conference of the European Chapter of the Association for Computational Linguistics (EACL) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for NLP.
---

# Conference of the European Chapter of the Association for Computational Linguistics (EACL)

## Conference positioning

EACL is the conference of the ACL's European chapter, covering the full range of NLP and computational linguistics and reviewed through ACL Rolling Review. It rewards a language paper suited to the EACL cycle and computational-linguistics readership. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names EACL / Conference of the European Chapter of the Association for Computational Linguistics as the target venue.
- A manuscript in NLP or computational linguistics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, ARR-cycle, anonymity, author-response, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: all areas of NLP and computational linguistics; topics and authors need no European link.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to EACL's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: reviews come from ACL Rolling Review, and EACL's senior area chairs and program chairs decide from those reviews and the meta-review. Write for ARR reviewers.
- Contribution hook to foreground: substantial, original NLP research of any recognized kind. The 2027 call names negative findings, surveys, new resources, positions, linguistic insights from existing techniques, and reproductions alongside new results; its special theme is "The Human in Language".
- Scope vocabulary to use naturally in the abstract and introduction: the exact NLP task or linguistic phenomenon, languages covered, and evaluation; the region is not a scope term.
- Official anchor domain: eacl.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to EACL when the paper is an NLP contribution and the European ACL chapter
  cycle/community is the right fit for timing, topic, or audience.
- Do not treat EACL as a generic fallback from ACL/EMNLP. Resource-heavy papers may fit LREC
  or COLING; dialogue, semantics, or generation may fit SIGDIAL, *SEM, or INLG.

## What distinguishes this venue from its closest siblings

- **Which ACL chapter.** EACL is the ACL's **European** chapter; its community is anchored in Europe, but the meeting is not always held there (EACL 2026 was in Rabat, Morocco; EACL 2027 is in Athens).
- **Same review pipeline.** It draws on the **ACL Rolling Review (ARR)** commitment model shared with ACL, EMNLP and NAACL, so the bar and topic scope are common — the real choice is *which chapter's cycle and audience* you want.
- **Do not route by prestige.** Pick EACL for fit with the European cycle/community; ACL is the international meeting and NAACL the one for the Americas.

## Method & evidence bar

- Use task-appropriate baselines, multiple datasets or languages when the claim is broad, and error analysis that explains model behavior.
- For LLM work, control for data leakage, prompt sensitivity, evaluation contamination, and human-evaluation reliability.
- For resources, document annotation, licensing, demographics, quality control, and intended use.
- For EACL, the evidence must support the venue-specific signature: a language paper suited to the EACL cycle and computational-linguistics readership.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the language phenomenon, task, or system behavior before the model name.
- Connect examples to measured errors; do not present anecdotal examples as evidence.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://2027.eacl.org/calls/papers/ (EACL 2027; read 2026-12-27). The submission cycle for EACL 2027 (Athens, March 9-14, 2027) is over.
- Verified essentials, EACL 2027, as of that date:
  - Papers had to be submitted to ACL Rolling Review (https://aclrollingreview.org/cfp) by its August 2026 cycle at the latest, then committed to EACL by October 11, 2026; papers reviewed in earlier ARR cycles could also be committed. Check early which ARR cycle feeds the next edition.
  - 8 content pages (long) or 4 (short), one more at camera-ready; unlimited references; mandatory Limitations section outside the page count; Responsible NLP checklist; no anonymity period.
  - Committed papers are accepted to the main conference or to Findings: 397 main and 721 Findings out of 1,761 committed (https://2027.eacl.org/news/acceptance-rates/). The author list cannot change at commitment.
  - Every bibliography is screened: a paper with an unverifiable reference may be desk-rejected (https://2027.eacl.org/calls/paper-integrity-policy/).
- For the full workflow install `eacl-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at EACL, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle NLP papers and explains the technical delta.
- [ ] The paper satisfies the ARR template and anonymity rules, has a Limitations section and a completed Responsible NLP checklist, and every reference is verifiable.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Evaluation that is only a prompt table or cherry-picked generation examples.
- Missing dataset documentation, licensing, or annotation reliability.
- Claims of general language understanding from narrow English-only benchmarks.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving EACL reviewers too little technical or empirical substance.

## Re-routing decision

EACL also accepts papers into Findings. If the paper misses both, its ARR reviews can still be committed to a sibling conference that accepts them, such as `annual-meeting-of-the-association-for-computational-linguistics` or `conference-on-empirical-methods-in-natural-language-processing`, within six months of the meta-review (https://aclrollingreview.org/authors). The bar is the same, so if the reviews were weak, revise and resubmit to ARR first.

Narrower or specialist work: `conference-on-computational-natural-language-learning` (theoretical, cognitive, or scientific focus), `starsem-conference-on-computational-semantics`, `sigdial-conference-on-discourse-and-dialogue`, `international-natural-language-generation-conference`, `interspeech` when speech is central, or an ACL-family workshop.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Conference of the European Chapter of the Association for Computational Linguistics (EACL)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / eligible ARR cycle / commitment date / format / anonymity / Responsible NLP checklist / AI-use / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
