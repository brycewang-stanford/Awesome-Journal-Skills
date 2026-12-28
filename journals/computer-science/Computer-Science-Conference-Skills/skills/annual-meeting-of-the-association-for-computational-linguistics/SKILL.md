---
name: annual-meeting-of-the-association-for-computational-linguistics
description: Use when targeting Annual Meeting of the Association for Computational Linguistics (ACL) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for NLP.
---

# Annual Meeting of the Association for Computational Linguistics (ACL)

## Conference positioning

The Annual Meeting of the Association for Computational Linguistics (ACL) is the association's yearly conference on computational linguistics and natural language processing, reviewed through ACL Rolling Review (ARR). It rewards an NLP paper with a clear linguistic or modeling contribution and sound evaluation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ACL / Annual Meeting of the Association for Computational Linguistics as the target venue.
- A manuscript in computational linguistics needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: computational linguistics, NLP, language models, semantics, generation, multilinguality, and evaluation.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ACL's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as ACL-family specialists. Task formulation, language coverage, evaluation validity, and error analysis must be explicit.
- Contribution hook to foreground: a concrete contribution to the computational processing of natural language. New methods are not the only route: the 2027 call also names negative findings, surveys, resources, positions, linguistic insights, and reproductions. ARR reviewers score soundness and excitement separately.
- Scope vocabulary to use naturally in the abstract and introduction: computational linguistics, NLP, language models, semantics, generation, multilinguality, and evaluation.
- Official anchor domains: 2027.aclweb.org (the edition) and aclrollingreview.org (submission rules). Quote annual rules only after opening both.

## Close-neighbor routing

- Use this profile when language is the object of study or the system's core task. LLM-agent papers
  are welcome only if they contribute to NLP itself; the 2027 call has no separate agents track.
- EMNLP (`conference-on-empirical-methods-in-natural-language-processing`) and NAACL
  (`north-american-chapter-of-the-association-for-computational-linguistics`) share ACL's field and
  use ARR too, so choose among them mostly by calendar and location.

## Method & evidence bar

- Use task-appropriate baselines, multiple datasets or languages when the claim is broad, and error analysis that explains model behavior.
- For LLM work, control for data leakage, prompt sensitivity, evaluation contamination, and human-evaluation reliability.
- For resources, document annotation, licensing, demographics, quality control, and intended use.
- For ACL, the evidence must support the venue-specific signature: an NLP paper with a clear linguistic or modeling contribution and sound evaluation.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the language phenomenon, task, or system behavior before the model name.
- Connect examples to measured errors; do not present anecdotal examples as evidence.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://2027.aclweb.org/calls/main/ with the submission rules at https://aclrollingreview.org/cfp (ACL 2027, 65th Annual Meeting, Kyoto, August 17-22, 2027). Both pages re-read 2026-12-27, after the `acl-skills` depth pack's 2026-11-23 check.
- Verified essentials, as of 2026-12-27:
  - Route: submit to ACL Rolling Review (January 2027 cycle, deadline January 4, 2027, UTC-12), then commit the reviewed paper to ACL 2027; papers reviewed in an earlier cycle may also be committed. Commitment is due March 15 and notification May 7, 2027. The ACL call sets reviewer registration for all authors by January 6, 2027, while https://aclrollingreview.org/authors says it is no longer compulsory for all authors (both read 2026-12-28); complete any form OpenReview shows by that date.
  - Length: 8 content pages long or 4 short, plus unlimited references; one extra page at camera-ready; official ACL style files, unmodified.
  - Required: a Limitations section (desk reject if missing) and the Responsible NLP checklist, which also records AI use. Review is double-blind; non-anonymous preprints are allowed.
  - Since the October 2026 cycle, only a submission that names a qualified service contributor is guaranteed review; the others enter a lottery.
- For the full workflow install `acl-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: OpenReview, in two steps: ARR for reviews, then commitment to ACL, whose own chairs decide. There is no direct submission to the main conference.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ACL, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent ACL, EMNLP, and TACL papers and says what this one adds.
- [ ] The Limitations section is present, the Responsible NLP checklist answers match the paper, and the PDF is anonymous and in the unmodified ACL style.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Evaluation that is only a prompt table or cherry-picked generation examples.
- Missing dataset documentation, licensing, or annotation reliability.
- Claims of general language understanding from narrow English-only benchmarks.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ACL reviewers too little technical or empirical substance.

## Re-routing decision

- **Findings first:** papers not selected for the main conference are automatically considered for Findings of the ACL, where soundness and reproducibility are the main criteria.
- **Same field, another calendar:** `conference-on-empirical-methods-in-natural-language-processing` and `european-chapter-of-the-association-for-computational-linguistics`; ARR reviews may be reusable, so read each commitment rule.
- **Better focused fit:** `interspeech` for speech, `sigdial-conference-on-discourse-and-dialogue` for dialogue, `international-natural-language-generation-conference` for generation, `starsem-conference-on-computational-semantics` for semantics, or a co-located workshop.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Annual Meeting of the Association for Computational Linguistics (ACL)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / ARR cycle / commitment date / format / anonymity / Limitations / Responsible NLP checklist / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
