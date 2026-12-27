---
name: conference-on-computational-natural-language-learning
description: Use when targeting Conference on Computational Natural Language Learning (CoNLL) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for NLP learning.
---

# Conference on Computational Natural Language Learning (CoNLL)

## Conference positioning

Conference on Computational Natural Language Learning (CoNLL) is the annual conference of SIGNLL, the ACL Special Interest Group on Natural Language Learning. Its 2027 call defines the focus as theoretically, cognitively and scientifically motivated approaches to computational linguistics and NLP. It rewards a paper that says something about language or its computational modeling, not one that only improves a benchmark. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CoNLL / Conference on Computational Natural Language Learning as the target venue.
- A manuscript in theoretically, cognitively or scientifically motivated NLP needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit (topics named in the 2027 call): computational psycholinguistics and cognition, usage-based grammars, computational social science, interaction and dialogue, language acquisition and evolution, multimodality and grounding, typology and multilinguality, speech and phonology, syntax and morphology, semantics, analysis and interpretation of ML models for NLP, scientifically motivated resources, and language and the brain.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CoNLL's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat CoNLL as a NLP learning venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: psycholinguistics, language acquisition and emergence, typology, grounding, syntax and morphology, semantics, and theoretical analysis and interpretation of models.
- Distinctive fingerprint for reviewer calibration: theoretical, cognitive, scientific motivation, language, acquisition, psycholinguistics, typology, semantics, interpretation, computational modeling, CoNLL.
- Official anchor domain: conll.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in NLP learning
  and the author can say why CoNLL reviewers are the primary audience, not merely a convenient
  deadline.
- Closest roster neighbors to compare before final routing: `conference-on-empirical-methods-in-
  natural-language-processing` (EMNLP), `annual-meeting-of-the-association-for-computational-
  linguistics` (ACL), `starsem-conference-on-computational-semantics` (*SEM), `sigdial-
  conference-on-discourse-and-dialogue` (SIGDIAL). Break ties by contribution type, evidence
  shape, reviewer community, and the current official CFP from conll.org.

## CoNLL-specific routing detail

- Prefer CoNLL when the contribution is motivated by linguistic theory, cognition or a scientific question about language: linguistic generalization, acquisition, typology, psycholinguistic modeling, or interpretation of what NLP models learn.
- Route broad empirical NLP to EMNLP, resources/evaluation to LREC or COLING, and speech to INTERSPEECH or IEEE ASLI when language-learning methodology is not central.
- CoNLL evidence should connect learning setup, linguistic phenomenon, datasets, baselines, error analysis, and generalization across languages or tasks when claimed.

## Method & evidence bar

- Use task-appropriate baselines, multiple datasets or languages when the claim is broad, and error analysis that explains model behavior.
- For LLM work, control for data leakage, prompt sensitivity, evaluation contamination, and human-evaluation reliability.
- For resources, document annotation, licensing, demographics, quality control, and intended use.
- For CoNLL, the evidence must support the venue-specific signature: a theoretically, cognitively or scientifically motivated question about language, answered with evidence that goes beyond a benchmark gain.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the language phenomenon, task, or system behavior before the model name.
- Connect examples to measured errors; reviewers dislike anecdotal examples presented as evidence.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://conll.org/2027 (CoNLL 2027 first call, read 2026-12-27; a second call with further details is announced).
- Verified essentials, CoNLL 2027 (Kyoto, August 18-19, 2027, co-located with ACL), as of that date:
  - Direct submission only, through OpenReview: no ACL Rolling Review commitment this year. Deadline March 18, 2027 (AoE), for both the archival and the non-archival track; notification May 20.
  - Archival papers: anonymous, ACL 2027 template, up to 8 content pages plus unlimited references (9 content pages at camera-ready); a limitations discussion is mandatory, unlike previous years.
  - Non-archival track: not anonymous, for in-scope work already published in 2025-2027 at relevant conferences and journals.
  - Submissions that do not show relevance to the theoretical, cognitive or scientific focus may be rejected before review. "Human-first" policy: papers and reviews should be written primarily by humans, and AI-detection tools may be used.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CoNLL, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle NLP learning papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Evaluation that is only a prompt table or cherry-picked generation examples.
- Missing dataset documentation, licensing, or annotation reliability.
- Claims of general language understanding from narrow English-only benchmarks.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CoNLL reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses CoNLL's bar, compare against `annual-meeting-of-the-association-for-computational-linguistics` / `conference-on-empirical-methods-in-natural-language-processing` / `north-american-chapter-of-the-association-for-computational-linguistics` / `european-chapter-of-the-association-for-computational-linguistics`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Conference on Computational Natural Language Learning (CoNLL)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
