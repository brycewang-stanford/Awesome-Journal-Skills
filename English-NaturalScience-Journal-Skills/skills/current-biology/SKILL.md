---
name: current-biology
description: Use when targeting Current Biology or deciding whether a general-biology manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Current Biology (current-biology)

## Journal positioning

Current Biology is Cell Press's broad biology journal, covering the full range of life sciences — from molecular and cell biology through developmental biology, neuroscience, ecology, evolution, and animal behavior — with the unifying criterion that each paper must have a sufficient claim to general interest. The journal says this can be because the advance is important for a specific field, or because it is intrinsically of wide interest to biologists. Unlike the focused Cell Press sibling journals (Neuron, Immunity, Cancer Cell), Current Biology deliberately embraces cross-disciplinary scope; its dual currency is rigor plus novelty-with-breadth. The readership is biologists broadly, so a paper must carry an accessible narrative hook alongside the technical contribution.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Cell Press site or submission system.

## When to trigger

- The author names Current Biology as the target venue.
- A study spans two or more biological disciplines and the author is unsure whether it belongs at Current Biology vs. a focused Cell Press title or PLOS Biology.
- A manuscript in evolutionary biology, ecology, or animal behavior needs to assess whether its novelty and completeness meet the Current Biology bar.
- The author needs Current Biology's desk-reject patterns and re-routing options.

## Scope & topic fit

- Evolution and evolutionary genetics: population genetics, phylogenomics, evolutionary mechanism — when the result has broad biological interest.
- Animal behavior and comparative cognition: mechanistic or computational accounts of behavior in wild or laboratory animals with clear conceptual implications.
- Ecology — from organismal to ecosystem level — when the finding delivers a conceptual advance, not just a field survey.
- Molecular and cell biology advances that are complete and either clearly important for their field or of interest beyond the specialist readership of a focused title such as Immunity, Cancer Cell, or Developmental Cell.
- Neuroscience — sensory systems, neural computation, animal behavior — when the advance is complete and speaks to biologists outside neuroscience, or is clearly important within it.
- Developmental biology and plant biology when the advance is novel and complete, even if the model organism is niche.

## Method & evidence bar

- Aim for a novel and complete story: the key question should be answered, not merely raised; a short Report format is permitted for complete but focused advances.
- Replication and appropriate statistical power expected; ecology and behavior papers must address sample size and spatial/temporal scope.
- Mechanistic claims need experimental validation; correlational or observational studies need to be clearly framed as such and must argue for their own conceptual significance.
- Quantitative or computational methods are welcome; code/data availability expected.
- STAR Methods is required for accepted papers in both formats, Articles and Reports; it is encouraged but not required at initial submission, when design and analysis must still be fully reported.
- Interdisciplinary studies should be clearly accessible to the breadth of the readership; technical jargon from one subfield should be translated.

## Structure & house style

- Three original-research formats: Article (full length), Report (shorter, for complete but focused results), and Correspondence (very short).
- STAR Methods with a key resources table applies to Articles and Reports alike.
- The Summary is a single unstructured paragraph of 250 words or fewer. In a Report it also carries the essential background, with references cited in it, because the text opens directly with the results. Highlights and an eTOC blurb come at final submission.
- Titles should be accessible to non-specialists while being scientifically precise; avoid over-specialized terminology in the title.
- Figures should be self-explanatory to a generalist biologist; each figure panel should be labeled and the caption should enable interpretation without the text.
- In an Article, the introduction should make the biological question immediately engaging to a broad readership and state the contribution explicitly at the end; in a Report, the Summary does that work.
- A data and code availability statement is required; standardized datasets and original code must be deposited (code may go in the supplement) before acceptance.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.cell.com/current-biology/information-for-authors (cell.com refuses automated reads; read 2026-12-27 as an archive snapshot of 2025-05-07 and a search rendering of the article-types page).
- Verified essentials, as of those versions:
  - Article: about 10 journal pages, roughly 5,000 words of main text, up to 7 display items. Report: about 6 pages, roughly 2,500 words, up to 4. Correspondence: two pages, about 1,000 words, 10 references, 1. Summary, STAR Methods, supplemental text, and references are excluded.
  - Summary: 250 words or fewer. First submissions can be a single PDF without Highlights, eTOC blurb, or graphical abstract, but should stay close to the length and figure limits.
  - The editors strongly encourage a presubmission inquiry by e-mail and usually reply within 24 hours. The graphical abstract is optional even in the final files.
  - Hybrid; open access was listed at USD 7,030 (search rendering of https://www.cell.com/open-access).
- Re-check these limits and the supplemental policy on the live article-types page.
- Re-check animal ethics, human-subjects, and field-collection permits where applicable.
- Verify data and code deposition requirements; field data should be deposited in appropriate repositories (Dryad, Zenodo, GenBank/SRA for sequencing).
- Re-check competing-interests, funding, author-contribution, and AI-use disclosure requirements.
- Preprints of the original submitted version are allowed, though the editors ask authors to contact them first; posting revised or published versions is not supported. Re-check open-access/license options.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the claim to general interest: why it matters to its field, or why biologists elsewhere would care.
- [ ] The advance is complete: the central question is answered, not merely raised.
- [ ] The title and abstract are accessible to a generalist biologist, not only to specialists.
- [ ] Statistical power, replication, and study scope are appropriate to the claims.
- [ ] STAR Methods and data/code deposition are prepared.
- [ ] The framing positions the advance in a way that connects to broader biological principles.

## Common desk-reject triggers

- Advance is neither clearly important for its own field nor of evident interest to biologists more widely.
- An incomplete story: the key biological question is partially addressed, with important controls or validations missing.
- A descriptive field survey or biodiversity study without a conceptual advance.
- A specialist study better suited to a focused Cell Press journal (Neuron, Immunity, Cancer Cell, Developmental Cell), with no case made that it is important for its field or of wider interest.
- Methods or tool development without a biological insight — better suited to `nature-methods`.

## Re-routing decision

- Equivalent advance with greater mechanistic depth in a focused field → the relevant focused Cell Press title: `neuron`, `immunity`, `cancer-cell`, `developmental-cell`, `cell-metabolism`.
- Broad-biology advance with even broader significance → `cell`, `nature`, or `science`.
- Strong study that Current Biology does not take → `elife`, `plos-biology` (which also asks for a substantial advance), or the appropriate society journal (Genetics, Molecular Biology of the Cell, Behavioral Ecology).
- Ecology or evolution advance at the same tier → `nature-ecology-and-evolution` (if significance is high) or Ecology Letters (`ecology-letters`).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Current Biology
[Topic tags] <2–3 closest topics>
[Method/evidence] <is the advance novel, complete, and accessible to non-specialist biologists?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type (Article vs. Report) / length / STAR Methods / data-code deposition / ethics>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
