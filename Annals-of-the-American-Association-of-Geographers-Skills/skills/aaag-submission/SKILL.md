---
name: aaag-submission
description: Use when running the final pre-submission preflight for the Annals of the American Association of Geographers via ScholarOne Manuscripts — area/article-type selection, double-anonymous preparation, the 11,000-word inclusive cap, Chicago style, keywords, ORCID, and declarations. Final checks; it does not draft content.
---

# Submission Preflight (aaag-submission)

The last check before pressing submit on **ScholarOne Manuscripts**. The Annals is **double-anonymous**
and caps almost everything against the word limit, so the two most common avoidable failures are an
under-anonymized manuscript and an over-length one. Verify volatile specifics on the official pages
before relying on them (检索于 2026-12-27；以官网为准).

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata ScholarOne expects, or which area/type to pick
- Confirming the chosen type's cap is met and the manuscript is properly anonymized

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** American Association of Geographers (AAG) / **Taylor & Francis (Routledge)**.
- **Portal:** **ScholarOne Manuscripts** (via the Taylor & Francis journal page).
- **Review model:** **double-anonymous** for Articles, Special Issues, Forums, and Commentaries — by
  **one to three referees, one of which is the editor or a designate**. **Commentary Responses** get
  **single-anonymous** review. The Instructions for Authors ask for an **anonymous title page** inside
  the manuscript; author names, affiliations and contact details are entered in ScholarOne, and
  acknowledgments and bio sketches wait for the final files after acceptance.
- **Areas (four + a cross-track):** declare one — **Geographic Methods; Human Geography; Nature and
  Society; Physical Geography, Earth, and Environmental Sciences** — plus a **General Geography /
  cross-disciplinary** track. A **subject editor leads each area** (plus a **Cartography Editor**), all
  on **four-year terms**; your area routes the manuscript. **Current area editors (AAG page, read
  2026-12-27):** Human Geography — **Paul Adams** (since Jan 2024); Nature and Society —
  **Brian King** (since Jan 2024); General Geography / cross-discipline — **Rachel Franklin** (since
  Jan 2025); Physical Geography, Earth & Environmental Sciences — **Michaela Buenemann** (since Jan
  2025); Geographic Methods — **Anthony Howell** (since Jan 2026). AAG is
  recruiting new Human Geography and Nature and Society editors for terms starting 1 January 2028; re-confirm on the AAG page.
- **Article types & caps:** **Article (regular) ≤ 11,000 words** (incl. abstract, references, notes,
  tables, figure captions); **Forum** intro 2,500 + papers 5,000 each, ≤ 25,000 total; **Commentary**
  < 2,000 incl. references, responding to one published Annals article within a year of its publication;
  **Special-Issue papers ~5,000 words**, by invitation after an open call for abstracts. Forums start from
  a proposal by the organizer. (AAG page, read 2026-12-27)
- **Style:** **Chicago Manual of Style, author-date**; **unstructured abstract of 200 words** (Instructions for
  Authors, 2024-03-15 archive copy) + **3-5 italicized, alphabetized keywords**; no numbered headings (4.1, 4.2);
  discursive endnotes discouraged.
- **ORCID:** requested "where available", not mandatory, in that archived copy.
- **Fee:** the archived Instructions state **no submission fees, publication fees or mandatory page
  charges**. Print color is free for four figures, then **$200** per additional figure (AAG page, read
  2026-12-27). Open access is optional; the APC amount is not verified here (待核实).

## Preflight checklist

### Area, type & length
- [ ] Area declared (Geographic Methods / Human / Nature and Society / Physical, Earth & Environmental / General-cross)
- [ ] Article type chosen and its cap met (Article ≤ 11,000 / Forum ≤ 25,000 / Commentary < 2,000 / Special-Issue ~5,000)
- [ ] Total word count **includes** abstract, references, notes, tables, and figure captions
- [ ] Unstructured abstract of about **200 words** + **3-5 keywords**, italicized and alphabetized at the abstract's end

### Anonymity (double-anonymous)
- [ ] No author names, affiliations, or acknowledgments in the manuscript
- [ ] No obvious self-references; self-citations neutralized
- [ ] Identifying **file metadata stripped**; study-site detail not de-anonymizing
- [ ] Title page inside the manuscript is **anonymous**; author details ready to enter in ScholarOne; no names in file names

### Format, exhibits & metadata
- [ ] Chicago author-date formatting; consistent reference list
- [ ] Maps/figures meet **Graphics Guidelines** (projection, legend, resolution) — see `aaag-tables-figures`
- [ ] ORCID ready; cover letter notes the area and contribution

### Compliance & data
- [ ] Ethics / IRB / consent and **geoprivacy** handled (see `aaag-transparency-and-data`)
- [ ] Disclosure (competing-interest) statement included in the article, even if there is nothing to declare, in non-identifying wording
- [ ] Data-availability statement drafted; provenance + CRS documented
- [ ] Original work; preprint status checked against Taylor & Francis policy; any generative-AI use disclosed in the article (tool name + version, how and why used)

## Geography-specific anonymity trap

Double-anonymous review is harder in geography because the **study site can identify the author**. A
single-county study by the only group working there, named field stations, or distinctive local data can
de-anonymize as effectively as a name in the header. Mitigations:

- Generalize identifying site descriptors where the argument allows ("a mid-sized county in the US
  Southeast" rather than naming a tiny home county) — or note the unavoidable in the cover letter.
- Cite your own prior fieldwork in that site in the third person; strip acknowledgments to funders/locals.
- Remove GPS metadata and identifying coordinates from figures and attached files.

## File set for ScholarOne (verify current requirements)

- Anonymized main manuscript in Word (LaTeX: PDF plus source files), double-spaced and paginated, in this
  order: anonymous title page, abstract, keywords, main text, endnotes, references, appendices
- Tables, figures and captions **embedded in the text** near where they are discussed for peer review; separate
  high-resolution files per the Graphics Guidelines are for the accepted version
- Author names, affiliations, contact details and ORCIDs typed into ScholarOne, not placed in the manuscript
- Cover letter (area, contribution, fit; not a stated requirement); data-availability statement if a dataset
  is associated; any supplementary materials

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue annals-aag-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Anti-patterns

- Counting only the body and overrunning once captions/notes/tables/refs are added
- Leaving author identifiers in text, acknowledgments, study-site detail, or file metadata
- Submitting to the wrong area (lands with the wrong editor/reviewers)
- Non-Chicago citations; missing or non-italicized keywords
- Maps that fail the Graphics Guidelines (projection/legend/resolution)

## Output format

```
【Area / type】GeogMethods/Human/Nature&Society/Physical-Earth-Env/General-cross · Article/Forum/Commentary/Special-Issue (cap met? Y/N)
【Word count】total incl. abstract/refs/notes/tables/captions vs. cap
【Anonymized】text + self-refs + metadata + study-site detail clean? [Y/N]
【Style】Chicago author-date + 3-5 italicized keywords? [Y/N]
【Data/ethics】geoprivacy + IRB + data-availability statement? [Y/N]
【Next】await decision → aaag-rebuttal on revision
```

## Supplementary resources

- [`./templates/checklist.md`](./templates/checklist.md) — copy-paste preflight checklist
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Annals/AAG/Taylor & Francis URLs behind every fact
