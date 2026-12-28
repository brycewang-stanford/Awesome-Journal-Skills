---
name: advances-in-mathematics
description: Use when targeting Advances in Mathematics (Adv. Math.) or deciding whether a pure mathematics manuscript fits this broad-scope Elsevier research venue. Encodes the journal's fit, framing, proof standard, house style, official-submission re-check, and desk-reject heuristics.
---

# Advances in Mathematics (advances-in-mathematics)

## Journal positioning

Advances in Mathematics, published by Elsevier, is a leading general journal of pure mathematics that publishes high-quality original research across all major areas. Its defining character is breadth at a high standard: it is not restricted to a single field and welcomes strong results from algebra, geometry, topology, number theory, analysis, combinatorics, and beyond, provided the work is significant and of interest beyond a narrow sub-community. Excellent, substantial research that may not reach the field-reshaping bar of Annals is well placed here. The journal rewards new theorems, new structures, and new methods presented with clarity and full rigor.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Advances in Mathematics Elsevier site and confirm submission procedures.

## When to trigger

- The author is considering Advances in Mathematics for a strong, general-interest pure-mathematics paper.
- A result is excellent and of broad interest but the author is unsure whether it reaches `inventiones-mathematicae` or `journal-of-the-american-mathematical-society` level.
- A paper spans or bridges sub-fields and the author wants a high-standard generalist venue rather than a specialized one.
- The author needs Advances' significance and rigor bar, plus common rejection reasons, before submission.

## Scope & topic fit

- Pure mathematics across all major areas: algebra, representation theory, algebraic and differential geometry, topology, number theory, analysis, probability, combinatorics, logic, category theory.
- New theorems of substantial interest, new mathematical structures or invariants, and new methods with potential to influence work beyond the immediate problem.
- Results that bridge sub-fields or import techniques from one area into another are well suited to a generalist venue.
- Strong, complete advances that are significant but perhaps more specialized than the very top general journals require.
- The journal is primarily for original research with new, fully proved results; it states that it occasionally publishes particularly well-written expository surveys.

## Method & evidence bar

- The primary standard is mathematical correctness: every claim must be fully proved; no proof sketches, unresolved cases, or conditional results in place of complete arguments (unless conditionality is the explicit contribution).
- Significance is judged on interest and substance to a broad mathematical readership, not on citation counts or problem fame alone.
- Novelty matters: new technique or genuinely new results are expected; routine extensions of known arguments are unlikely to clear the bar.
- Exposition must let expert referees verify correctness: precise statements, complete proofs, and clear separation of new from standard material.
- MSC (Mathematics Subject Classification) codes, where the submission system asks for them, should signal scope accurately and assist referee assignment.
- arXiv posting before or at submission is common practice in the field.

## Structure & house style

- No imposed structural template beyond mathematical convention: introduction (context, precise statement of results, proof strategy), preliminaries, core proof sections, optional appendices.
- The introduction should state main results precisely, explain significance to a broad mathematical audience, and outline key ideas — generalist referees and a broad editorial board read it first.
- LaTeX is standard (Elsevier recommends its `elsarticle` class); a new submission has no strict formatting or reference-style requirements, and the journal style is applied after acceptance.
- References must be complete and correctly formatted; preprint citations should carry stable arXiv identifiers.
- Length is set by mathematical necessity; the guide text read states no page limit, but unnecessary length attracts scrutiny — concise, complete arguments are valued.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official guide for authors: https://www.sciencedirect.com/journal/advances-in-mathematics/publish/guide-for-authors (live page refuses automated reads; checked 2026-12-27 through search renderings of the live page and an archive snapshot of 2024-03-12).
- Verified essentials (review model, abstract, keywords, AI declaration, and free-access rule from the live page; the rest from the 2024 snapshot, so confirm live):
  - Single-anonymized review, with at least one expert reviewer typical after the editor's initial assessment.
  - Abstract up to 250 words and 1–7 keywords on the live page (the 2024 snapshot said at most 6 keywords and no abstract limit); highlights are optional.
  - Competing-interests statement required even when there is nothing to declare; AI use in preparing the manuscript declared in a section before the references.
  - The 2024 snapshot sends new submissions through EditFlow; confirm the system from the journal page. Preprints are allowed at any time.
  - Hybrid access: articles become free to read 48 months after publication; optional open access costs USD 4,170 / EUR 3,800 / GBP 3,340 before tax (Elsevier's price list, https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx, prices as of 2026-12-02, read 2026-12-28).
- Prepare MSC primary and secondary codes; the guide text read does not mention them, so check the submission form.
- Consider posting to arXiv (common practice), and have any identifier ready for correspondence.
- Prepare referee suggestions with contact details, as the guide's checklist asks, and a short cover letter on the main result and its significance if the submission form takes one.
- Confirm all co-authors have approved the submission and re-check current open-access/APC options under Elsevier.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the main theorem and why it is of broad mathematical interest.
- [ ] Every claim is fully proved; no gaps, sketches, or unresolved cases.
- [ ] The result is genuinely new and substantial, not a routine extension of known arguments.
- [ ] The introduction states results precisely, explains significance, and outlines proof ideas for a generalist audience.
- [ ] The paper is posted or ready to post on arXiv with correct MSC codes.
- [ ] An honest assessment: is this best at Advances, or does its significance warrant a try at `inventiones-mathematicae` or `journal-of-the-american-mathematical-society` first?

## Common desk-reject triggers

- A correct but incremental result that extends known techniques without a substantially new idea.
- A narrowly specialized paper of interest only to a small sub-community, better suited to a field journal.
- An incomplete proof: any identifiable gap, unresolved case, or unjustified claim.
- An introduction that fails to convey significance or broad interest to a generalist editorial board.
- Expository or survey material submitted as primary research without new theorems.

## Re-routing decision

Result of exceptional, field-reshaping significance → `annals-of-mathematics`. General-interest advance of greater significance → `inventiones-mathematicae`, `journal-of-the-american-mathematical-society`, or `duke-mathematical-journal`. Deep analysis / PDE / applied-analysis with substantial theorem content → `communications-on-pure-and-applied-mathematics` (the Wiley journal ceases at the end of 2026; send new work to its successor, the Courant Journal of Pure and Applied Mathematics, MSP). Result of interest mainly within one area → a journal of that area; `geometry-and-topology` takes major geometry or topology results only, so a narrower one needs a more specialized journal.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Advances in Mathematics
[Topic tags] <2–3 MSC areas>
[Method/evidence] <is the main result fully proved, genuinely new, and of broad mathematical interest?>
[Top risk] <the single most likely reason for rejection — usually significance or breadth>
[Official items to re-check] <submission procedure / MSC codes / arXiv posting / cover letter / style file>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
