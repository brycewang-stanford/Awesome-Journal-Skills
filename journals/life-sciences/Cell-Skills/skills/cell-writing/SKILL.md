---
name: cell-writing
description: Use when structuring a Cell Article and holding its length — Summary, Introduction, Results, Discussion, Resource Availability, figure legends, STAR Methods, references — with main-text length and display-item budgets, and Results subheadings driving the single arc.
---

# Main-Text Writing & Structure (cell-writing)

## When to trigger

- Unsure how a Cell Article is structured.
- The main text is over length, or the Discussion repeats the Results.
- The Methods are written as a free-text section (Cell uses STAR Methods).
- Results wander instead of advancing the single narrative arc.

## Cell Article structure (in order)

1. **Summary** — single paragraph, ≤ 150 words (`cell-summary`).
2. **Introduction** — ≈3–4 short paragraphs setting up the hypothesis (`cell-framing`).
3. **Results** — the bulk; organized by the arc, **with descriptive subheadings**.
4. **Discussion** — concise interpretation, significance; does **not** re-list results; closes with a "Limitations of the study" subsection.
5. **Resource Availability** — lead contact, materials, data and code (`cell-star-methods`, `cell-data`); followed by Acknowledgments, Author Contributions, and Declaration of Interests.
6. **Figure legends** — each stands alone (title + per-panel + statistics).
7. **STAR Methods** — Structured, Transparent, Accessible Reporting (separate skill, `cell-star-methods`).
8. **References** — numbered superscript style (`cell-citation`).
9. **Supplemental information** — supporting figures/tables/videos.

> Cell does **not** use a free-text Methods section — methods live in **STAR Methods** with a Key Resources Table. This is non-negotiable for Cell Press.

## Length and display-item budget

- **Research article**: under **7,000 words**, including the title page, Summary and main figure legends but excluding STAR Methods, supplemental legends and references (Cell article types and final file requirements, 2026-12-28). **Short article**: up to 4,000 words and 4 display items.
- **Display items**: no more than **seven** figures and/or tables; additional supporting items go to Supplemental Information, with no more supplemental figures than main items and at most twice as many supplemental items in total (14 for 7).
- STAR Methods and references are outside the main-text word budget but have their own expectations.

> The principle behind the limits: Cell Articles are full stories but tightly written; supporting detail goes to Supplemental Information and STAR Methods.

## Results: subheadings that carry the arc

- Use **descriptive subheadings** that read as mini-claims ("Protein X is required for Y", not "Microscopy experiments").
- Each Results block: **claim sentence first**, then the evidence (figure callout + numbers + statistics), then the inference.
- Order by the **logic of the argument** (phenomenon → mechanism → causality → generality), not by chronology of experiments.
- Each subheading should map to one or two figures.

## Discussion discipline (concise)

- Interpret — don't recap. State what the mechanism means for the field.
- Address the **main alternative explanation** and how you exclude it.
- State **limitations** honestly (builds credibility and pre-empts reviewers).
- End on the broad significance / open question — not "more work is needed" filler.

## Length discipline tactics

- One idea per paragraph; lead with the claim.
- Move validation, controls, and orthogonal confirmations to Supplemental Information (cited as "Figure S3", "Table S1").
- Cut "In order to" → "To"; cut "It is worth noting that" and throat-clearing.
- Demote any result that doesn't serve the single arc.

## Cross-references

- Main figures: "Figure 1" (Cell spells out "Figure"); panels "Figure 1A".
- Supplemental: "Figure S1", "Table S1", "Video S1".
- STAR Methods sections are referenced by name (e.g., "see STAR Methods").

## Output format

```
【Sections present】 Summary / Intro / Results / Discussion / Resource Availability / legends / STAR Methods / refs
【Methods format】 free-text (FIX → STAR Methods) / STAR Methods (ok)
【Main-text length】 N words incl. legends → over/under 7,000
【Display items】 N → within 7? main vs Supplemental split
【Results subheadings】 claim-style + argument-ordered? yes/no
【Discussion】 interpretive (not a recap)? limitations stated? yes/no
【Next】 cell-figures
```

## Anti-patterns

- **Do not** write a free-text Methods section — Cell requires STAR Methods.
- **Do not** let the Discussion re-list the Results.
- **Do not** order Results chronologically when an argument order is clearer.
- **Do not** keep arc-irrelevant results in the main text to look comprehensive.

> Confirm exact length and item caps against current Cell Press author guidelines.
