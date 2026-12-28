---
name: nature
description: Use when targeting Nature or deciding whether a manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Nature (nature)

## Journal positioning

Nature is an international weekly covering all fields of science and technology, published by Springer Nature. It publishes a tiny selection of primary research that represents a single, decisive conceptual or empirical advance of exceptional significance to scientists across disciplines — not just to specialists in the author's field. The readership spans biology, physics, chemistry, earth science, and beyond; every paper must therefore tell a compelling story to a scientifically literate non-specialist. Many manuscripts are declined by editors before peer review because they do not clear the broad-significance bar.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Springer Nature site and the submission system.

## When to trigger

- The author names Nature as the target venue.
- A manuscript represents a single, paradigm-shifting result and the author is deciding between Nature, Science, and Cell.
- A specialist paper needs radical re-framing into a one-sentence "why the world needs to know this now" advance.
- The author needs Nature's high-frequency desk-reject risks and credible alternative-venue routing before submitting.

## Scope & topic fit

- Any field of science or technology, including clinical and social science, provided the result is exceptional by cross-disciplinary standards — not just top-of-field.
- Fundamental discoveries that open new research directions (new mechanism, new phenomenon, new paradigm), rather than the best current increment in an ongoing program.
- Technology breakthroughs (AI systems, materials, therapeutics) where performance or principle crosses a conceptual threshold visible to scientists outside the field.
- Results that directly reshape scientific understanding of a major open question (origin of structures, disease mechanism, planetary science, evolution).
- Cross-disciplinary findings that bridge two or more fields and are best received by a joint audience.

## Method & evidence bar

- The central claim must be robustly supported and self-contained: controls, statistics, replication across conditions, and data quality must be unimpeachable, because Nature's post-publication scrutiny is intense.
- Reporting standards are strict: a reporting summary covering statistics, randomization, blinding, sample sizes, and replication must accompany papers in the life, behavioural and social, and ecological, evolutionary and environmental sciences (solar-cell and lasing claims have their own forms); equivalent rigor is expected in physical-science methods sections.
- Extended Data (up to 10 figures/tables) carries essential validation, freeing the main figures for the narrative advance.
- Data and code availability statements are mandatory; deposition in community-standard repositories is expected.
- For studies involving human participants: ethics approval, consent, trial registration where applicable, and reporting-guideline compliance are required.

## Structure & house style

- Articles are short (typically about 2,500 words with 4 modest display items over 6 pages, or 4,300 words with 5-6 items over 8 pages); the paper must make its conceptual contribution clear in the opening two paragraphs without assuming deep specialist knowledge.
- The title and abstract must convey the advance to a broad scientist: frame the finding ("We show that X causes Y") not the method ("We used CRISPR to ...").
- Articles are the main format for original research (Registered Reports and Matters Arising have their own pages). Methods follow the figure legends, appear online but not in print, and typically do not exceed 3,000 words; they cannot contain figures or tables.
- The cover letter is officially optional and is not shown to referees, but it is the place to explain in plain language why this result matters beyond the immediate field.
- Figures are publication-quality and must stand alone with legends; Nature is a print+online journal, and each large composite figure costs text length.
- Supplementary Information is for secondary validation; do not move core results to the SI to meet length limits.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.nature.com/nature/for-authors/formatting-guide (nature.com returned an error to automated reads; read 2026-12-27 as an archive snapshot of 2026-12-14).
- Verified essentials, as of that snapshot:
  - Article: opens with a fully referenced summary paragraph, ideally up to 200 words. About 2,500 words including it and 4 modest display items for 6 pages, or 4,300 words and 5-6 items for 8 pages; physical-science papers normally stay within 6 pages, and biological, clinical, and social-science papers within 8. Typically up to 50 main-text references and up to 10 Extended Data items. Title up to 75 characters.
  - Required: separate data and code availability statements, author contributions, competing interests.
  - Double-anonymized review is optional, and LLM use should be documented in the Methods or a suitable alternative section (https://www.nature.com/nature/for-authors/initial-submission, snapshot 2026-10-15).
  - Subscription route, or gold open access at GBP 9,390 / USD 12,850 / EUR 10,850 (https://www.nature.com/nature/for-authors/publishing-options, snapshot 2026-10-15). A separate fee applies to printing colour figures; the formatting guide gives no amount and says inability to pay will not block essential colour figures if agreed with the editor before acceptance.
- Re-check reporting summary requirements (https://www.nature.com/nature-portfolio/editorial-policies/reporting-standards), data/code deposition policy, and materials-availability statement.
- Re-check preprint policy, embargo policy, AI-use disclosure, competing-interests and funding disclosure.
- Re-check ethics/consent/registration requirements for human or vertebrate-animal studies.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence explaining why this result matters to scientists outside the immediate subfield — a biologist would ask "so what?" about a physics paper, and vice versa; that answer must be in paragraph one.
- [ ] The contribution is framed as a conceptual advance or new phenomenon, not as "the first study to use method X on system Y."
- [ ] The manuscript does not depend on prior field-specific jargon in the title, abstract, or opening paragraph.
- [ ] Extended Data carries all essential validation; the main figures tell the complete narrative with no gaps.
- [ ] Reporting summary (where the field requires one), data/code availability, and ethics/consent documentation are complete before submission.
- [ ] The cover letter explicitly names the cross-disciplinary readership that will benefit.

## Common desk-reject triggers

- Significance is specialist-level only: "important advance in field X" without a compelling reason for a broader scientist to care.
- The paper is the fifth study of its kind rather than a decisive, paradigm-opening result.
- Core results buried in Supplementary Information; the main figures alone do not tell the story.
- Methods section is inadequate for reproducibility; no reporting summary where the field requires one, or incomplete statistics reporting.
- Framing is technical ("we develop a method for ...") rather than discovery-based ("we discover that ...").
- A result that belongs in a Nature portfolio journal (nature-genetics, nature-methods, nature-materials, nature-medicine) — appropriate specialization is not a weakness.

## Re-routing decision

- Strong result, specialist framing or specialist audience → the appropriate Nature portfolio journal: `nature-genetics`, `nature-methods`, `nature-cell-biology`, `nature-materials`, `nature-medicine`, `nature-physics`, `nature-chemistry`, `nature-neuroscience`.
- Comparable cross-disciplinary significance, aimed at the AAAS general-science weekly instead → `science`.
- Solid, complete advance of broad-discipline interest, not exceptional → `nature-communications`, `science-advances`, or `pnas`.
- Cell-biology or molecular-mechanism advance with deep validation → `cell`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Nature
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the result clear the broad cross-disciplinary significance bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type / word limit / reporting summary / Extended Data / data-code / ethics / embargo>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
