---
name: science
description: Use when targeting Science (AAAS) or deciding whether a multidisciplinary manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Science (science)

## Journal positioning

Science is the flagship weekly journal of the American Association for the Advancement of Science (AAAS), and, like Nature, covers all of science for a general scientific readership. It publishes nearly all original research as one Research Article type (the separate Report category is no longer listed), with a longer online-only format for work that merits it; short Policy Articles (2,000 to 3,000 words, author page, archive copy of 2025-08-08) carry new data on science-and-society questions. Research Articles are judged on whether the work represents a major conceptual advance of significance to scientists across multiple disciplines. Science's US institutional identity and AAAS mission give it a particular interest in science with policy relevance, cross-disciplinary methodology, and societal implications. Editorial triage is heavy: the journal's metrics page gives a 15.0% review rate for 2025, the share of manuscripts sent for external review (https://www.science.org/content/page/journal-metrics, search rendering of 2026-12-28).

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the AAAS/Science site and the submission portal.

## When to trigger

- The author names Science as the target venue.
- A manuscript has clear cross-disciplinary significance and the author is choosing between Science, Nature, and PNAS.
- A paper has a policy-relevant or societally significant finding and needs framing that fits Science's AAAS mission.
- The author needs Science's desk-reject patterns and credible alternative routing before submitting.

## Scope & topic fit

- Any natural or formal science field where the result is of broad significance: physics, chemistry, biology, medicine, earth and environmental science, computational science.
- Cross-disciplinary breakthroughs where the combined methodology or finding benefits audiences in at least two distinct scientific communities.
- Findings with direct policy or societal implication, framed in terms of real-world consequences where the science is unambiguous.
- Technical or methodological breakthroughs that open new experimental or analytical territory for a wide range of disciplines.
- Earth-system science, climate, biodiversity, and conservation results of global consequence.

## Method & evidence bar

- The central claim must be airtight: adequate sample sizes, appropriate statistics with effect sizes reported, independent replication or validation, and full disclosure of alternative explanations considered.
- Materials and Methods go in the Supplementary Materials, not the main text; the work must be fully reproducible from the published record.
- Materials and Data Availability statements are required; deposition in community repositories is expected for genomics, structural biology, climate, and related data-intensive fields.
- For clinical or human-participant research: registration, ethics approval, consent, and reporting-guideline compliance (CONSORT, STROBE, PRISMA as applicable) are required.
- Supplementary Materials hold the methods, secondary data, validation, and protocols; the main text must stand on its own.

## Structure & house style

- Research Articles are tightly length-limited (3,000 words of main text): the advance must be stated and validated in a compact narrative. The extended online format allows up to 6,000 words if the cover letter justifies it.
- The opening paragraph must frame the scientific problem broadly and state the advance in one sentence accessible to a physicist reading a biology paper and vice versa.
- Science uses a single-paragraph unstructured abstract of 125 words or less, without citations or abbreviations; the abstract itself is a critical triage document — editors and readers outside the field rely on it heavily.
- Science's manuscript instructions do not ask for a one-sentence summary (archive copies of 2025, read 2026-12-28); the `science-skills` pack keeps it only as an optional drafting aid.
- Main display items (3 to 5; up to 6 in the extended format) must tell the story; Supplementary Materials accommodate validation and protocols but should not carry results essential to the main claim.
- Main-text references are limited to about 50 (up to 100 in the extended format); citation choices signal field positioning.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.science.org/content/page/science-information-authors and https://www.science.org/content/page/instructions-preparing-initial-manuscript (depth-pack source map verified 2026-11-23, policies 2026-12-28, through search renderings and 2025 archive copies because science.org refuses automated reads).
- Verified essentials, as of those dates:
  - Research Article: main text at most 3,000 words, 3 to 5 display items, about 50 main-text references. Extended online format: up to 6,000 words, 6 display items, 100 references.
  - Abstract at most 125 words; title at most 96 characters including spaces.
  - Acknowledgments must carry Funding, Author contributions, Competing interests, and Data and materials availability. A cover letter is required.
  - Subscription journal: the editorial policies list no paid open-access option or APC. Color figures cost USD 650 for the first and USD 450 for each further one (author page, archive copy of 2025-08-08); confirm the amounts.
  - Review is single-anonymized in effect: reviewers are not disclosed, and author names appear on the manuscript (https://www.science.org/content/page/science-information-reviewers, archive copy of 2025-08-03; the page does not use the term).
  - AI: declare drafting, translation, or data-visualization editing in the Acknowledgments, and coding or analysis in the methods, with model name and version. Language editing needs no declaration; AI-made illustrative figures need the editor's agreement (https://www.science.org/content/page/science-journals-editorial-policies, archive copy of 2026-06-14).
- For the full workflow install `science-skills` (the Science-Skills pack).
- Re-check community repository expectations, and any field-specific reporting guidelines.
- Re-check ethics/consent/registration requirements and AI-use disclosure.
- Re-check the preprint policy and whether the manuscript is under embargo at another venue.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence that a chemist, a biologist, and a geoscientist would all find significant.
- [ ] The cover letter makes the cross-disciplinary impact explicit without overselling.
- [ ] The contribution is stated as a conceptual advance, new phenomenon, or decisive evidence — not as "first to show" or a method improvement alone.
- [ ] The opening paragraph requires no specialist vocabulary to convey the core finding.
- [ ] Data, code, and materials availability are confirmed; ethics/registration documentation is ready.
- [ ] The abstract alone is compelling enough to survive a non-specialist triage read.

## Common desk-reject triggers

- The advance is major in its sub-field but does not carry obvious significance outside that community.
- The manuscript is framed as a methods advance without a scientific discovery; life-science methods advances belong in `nature-methods` or `nature-biotechnology` unless the method itself is the major discovery.
- Supplementary Materials carry results essential to evaluating the main claim, making the main text incomplete.
- The opening paragraph assumes deep specialist knowledge; editors in adjacent fields cannot follow the abstract.
- Inadequate reporting: missing statistics, sample sizes, effect sizes, or replication information.

## Re-routing decision

- Broad-significance result, Springer Nature venue preferred → `nature` (comparable significance bar).
- Solid, complete multidisciplinary advance below the Science/Nature significance threshold → `pnas`, `science-advances`, or `nature-communications`.
- Open-access required with AAAS-family brand → `science-advances`.
- Cell/molecular biology mechanistic advance with deep validation → `cell`.
- Broad natural-science advance, fully open access, with strong links to research in China → `national-science-review`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Science
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the result clear the cross-disciplinary significance and reproducibility bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <standard or extended format / word/figure limit / cover letter / data-code / ethics / reporting guidelines>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
