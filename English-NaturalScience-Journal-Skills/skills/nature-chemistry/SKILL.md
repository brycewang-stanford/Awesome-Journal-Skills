---
name: nature-chemistry
description: Use when targeting Nature Chemistry (Nat Chem) or deciding whether a chemistry manuscript fits this Springer Nature venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Nature Chemistry (nature-chemistry)

## Journal positioning

Nature Chemistry is a Springer Nature journal that publishes research and review content of exceptional significance across the full breadth of chemistry, with an explicit editorial mandate to attract readers from all areas of chemistry and from adjacent disciplines. The defining criterion is not just novelty within a sub-field but conceptual reach: a Nature Chemistry paper changes how chemists think about a problem, introduces a genuinely new paradigm, or connects chemistry to broader scientific questions in a compelling way. The journal also publishes Reviews, Perspectives, Comments, and News & Views; the tone throughout is narrative and accessible, unlike a specialist technical journal.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Springer Nature submission portal.

## When to trigger

- The author names Nature Chemistry or Nat Chem as the target venue.
- A chemistry manuscript has a conceptual advance that reframes a problem or opens a new direction, and the author is weighing Nature Chemistry against `journal-of-the-american-chemical-society` and `angewandte-chemie-international-edition`.
- A paper's significance can be explained to chemists outside the originating sub-field in a few compelling sentences.
- The author needs Nature Chemistry's desk-reject risks and alternative-venue guidance.

## Scope & topic fit

- Chemistry that solves or reframes a fundamental problem: new bond-forming logics, unexpected reaction mechanisms, or chemical architectures with conceptual implications.
- Chemical biology where the chemistry itself is the advance: new modes of reactivity with biomolecules, chemical probes that reveal new biology.
- Physical and theoretical chemistry results that change how a phenomenon is understood, not only how it is calculated.
- Supramolecular and systems chemistry where emergent behaviour is mechanistically explained.
- Interdisciplinary results that make chemistry the engine of a broader scientific advance (materials, energy, medicine) — but the chemistry must be the intellectual core.

## Method & evidence bar

- The result must pass a "would a chemist in any sub-field find this remarkable?" test; significance within the originating sub-field is necessary but not sufficient.
- Mechanistic completeness is expected: conceptual claims must be supported by direct experimental evidence; elegantly designed experiments are valued over exhaustive cataloguing.
- Computational work that changes conceptual understanding is welcome, but results must be experimentally validated or directly predictive.
- Data quality, reproducibility, and characterisation meet the same standard as JACS/ACIE; the narrative is elevated but the science is not softer.
- Nature Portfolio requires a reporting summary only in certain fields (life sciences and related areas, solar cells, claims of lasing), so check whether a chemical-biology or photovoltaic component triggers one.

## Structure & house style

- The article opens with a narrative paragraph accessible to any chemist: the unsolved problem, why it matters, and what the paper delivers — without sub-field jargon in the first sentence.
- Separate Results and Discussion sections are the default; a combined "Results and discussion" with subheadings is allowed when the two are intertwined.
- A Methods section after the main text is strongly encouraged (up to 3,000 words, no figures or tables); fuller experimental procedures go in the SI.
- Original research is published in one format, the Article, which spans short communications through in-depth studies (generally 3-8 printed pages); there is no Letter type.
- Extended Data figures are available for supporting experiments that belong in the narrative flow but would crowd the main figures.
- Articles, Reviews, and Perspectives carry a graphical abstract, supplied at the accepted-in-principle stage rather than at first submission (90 x 50 mm; https://www.nature.com/nchem/submission-guidelines/aip-and-formatting, archive snapshot of 2024-04-23).

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.nature.com/nchem/submission-guidelines, with content types at https://www.nature.com/nchem/content (nature.com returned an error to automated reads; read 2026-12-27 as archive snapshots: content types of 2025-05-25, guidelines hub of 2025-01-24, so re-check them live).
- Verified essentials, as of those snapshots:
  - Article: main text up to 3,000 words excluding abstract, Methods, references, and captions; abstract 150 words without references; up to 6 display items (figures and tables; schemes are not used) and up to 10 Extended Data figures; about 50 references.
  - Review: up to 6,000 words, 8 display items, 100 references. Perspective: up to 3,000 words, 4 display items, 50 references. Neither can contain unpublished primary data.
  - Non-primary types cannot be published open access. Double-anonymized ("double-blind") review is offered as an option. The publisher's 2026 hybrid price list (linked from https://www.springernature.com/gp/open-science/journals-books/journals; archive copy, "APCs correct as of April 2026") gives GBP 9,390 / USD 12,850 / EUR 10,850; a separate 2027 list exists but could not be opened.
- Confirm whether a reporting summary applies (https://www.nature.com/nature-portfolio/editorial-policies/reporting-standards) and prepare the data/code availability statement.
- Verify author-contribution statement, competing-interests, AI-use disclosure, and preprint/embargo policy.
- Re-check open-access options and APC structure.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence explaining why any chemist — not just a specialist — would find this result remarkable.
- [ ] The opening paragraph tells the conceptual story without sub-field jargon; a physical chemist can follow an organic chemistry paper and vice versa.
- [ ] The mechanism is established by direct evidence, not inferred from product distribution alone.
- [ ] Extended Data figures are used for supporting experiments; the main figures carry the narrative.
- [ ] Data/code availability, author contributions, and any applicable reporting summary are complete.

## Common desk-reject triggers

- A result that is highly significant within a sub-field but whose conceptual implications cannot be explained to the rest of chemistry without a glossary.
- A "new reaction / new compound" paper framed as novelty-within-a-class rather than as a conceptual advance.
- Mechanistic proposals without supporting experimental evidence (isotope effects, kinetics, spectroscopy), or resting on computation alone.
- A paper that belongs in a specialist journal (e.g., a comprehensive synthetic methodology study without broader conceptual framing) sent to Nature Chemistry for prestige rather than fit.
- Missing or inadequate data availability statement.

## Re-routing decision

- Conceptual advance in chemistry but the work is comprehensive/methodological rather than single-concept → `journal-of-the-american-chemical-society` or `angewandte-chemie-international-edition`.
- Catalysis-centric conceptual advance with mechanism and significance → `nature-catalysis`.
- The advance is broadly scientific (not chemistry-centric) → Nature, Science, or the relevant Nature-portfolio sub-journal.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Nature Chemistry
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the result constitute a cross-sub-field conceptual advance with mechanistic support?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type / length / Extended Data / reporting summary / data-code / disclosure / preprint policy>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
