---
name: cell-citation
description: Use to convert references to Cell Press numbered style — superscript numbers in text, a reference list in order of first citation, surname-first author lists ("et al." only after 10 names) with DOIs. Replaces the author–date style that Cell dropped in October 2022.
---

# Reference Style (cell-citation)

## When to trigger

- In-text citations are author–date "(Smith et al., 2021)" or bracketed/italic numbers and must become superscript numbers.
- The reference list is alphabetical instead of in order of first citation.
- Author lists are cut to "et al." before the 10th name.
- You are porting a manuscript from an author–date journal, or from a Cell template older than October 2022.

## Cell Press citation mechanics

- **In-text: superscript numbers** running consecutively, e.g. "Multiple reports support this observation¹,²" or "This observation is supported by Smith et al.¹" (Cell final file requirements, 2025-06 archive capture read 2026-12-28).
- **Reference list: numbered in order of first citation** — NOT alphabetical.
- **Author lists:** surname first; "et al." only after 10 author names (stated on Cell Press revision pages).
- **Journal articles** carry the author list, year, article title, journal abbreviation, volume, page range, and DOI. Articles published online ahead of an issue need the online date and DOI.
- Only **published or in-press** articles go in the list; unpublished data and personal communications are cited in the text only.
- A **single reference list** covers the main text, STAR Methods, and supplemental figures with their legends. References cited in any other supplemental item or its legend go in a separate supplemental list, cited as [S1], [S2], … in order of citation there, even when they also appear in the main list.

> Cell Press moved its life-science and medical journals, *Cell* included, from author–date to numbered citations for new and revised submissions from **October 2022**. Papers and templates from before that date still show the old style. *Science* is also numbered, but its in-text form and list format differ.

## Reference formats (shape)

- **Journal article:**
  `1. Author, A.B., Author, C.D., and Author, E.F. (2021). Title of the article. Journal Abbrev. Volume, pages. DOI.`
- **Book:**
  `2. Author, A.B. (2020). Book Title, edition (Publisher).`
- **Chapter:**
  `3. Author, A.B. (2020). Chapter title. In Book Title, C.D. Editor, ed. (Publisher), pp. xx–yy.`
- **Dataset/code:** cite with repository, accession/DOI, and year (consistent with `cell-data`).
- **Preprint:** include the server (e.g., bioRxiv) and DOI; cite the published version instead once there is one.

> Surname precedes initials in the list; "and" before the final author; year in parentheses after the author list. Use a current Cell Press CSL/EndNote style file to enforce this.

## Common conversion fixes (→ Cell numbered style)

| From                               | To (Cell)                                      |
|------------------------------------|------------------------------------------------|
| "(Smith et al., 2021)" in text     | superscript number                             |
| "*(12)*" in text (Science)         | superscript number                             |
| List **alphabetical** by author    | list in **order of first citation**            |
| "A. B. Author, …" (initials first) | "Author, A.B., …" (surname first)               |
| "et al." after a few names         | full list up to 10 names                       |
| Merged notes-and-references list   | references only; move notes to the text        |
| One number covering several papers | one article per reference                      |

## Worked conversion (author–date → Cell)

An author–date sentence and its list entry:

> Loss of XYZ1 expands the stem pool (Smith et al., 2020).
> Smith, A.B., Lee, C.D., and Wong, E.F. (2020). Title of the article. Cell *180*, 233–247.

Converted to Cell Press style, with this as the seventh source cited in the paper:

> Loss of XYZ1 expands the stem pool.⁷
> 7. Smith, A.B., Lee, C.D., and Wong, E.F. (2020). Title of the article. Cell *180*, 233–247. https://doi.org/…

Note the mechanical traps this exposes: the entry moves from "S" to its citation position, a/b year suffixes disappear, and every later number shifts when a citation is inserted. Let the reference manager do the numbering and re-run it after the last text edit.

## STAR Methods and the single list

Cell uses **one** reference list for the main text and STAR Methods, including citations that appear only in STAR Methods (protocols, algorithms, prior reagents). Do not build a separate methods bibliography. A common failure when porting from a journal that footnotes methods is orphaned method citations that never made it into the list — sweep the STAR Methods text and confirm each citation resolves. Software and datasets cited in the Key Resources Table follow `cell-data` conventions (repository, accession/DOI, version) rather than the journal-article shape.

## Tooling

- Use Zotero/EndNote with the current **Cell Press** CSL/style (numeric since 2022; an old local copy may still give author–date); do a final manual pass on author lists, journal abbreviations, and DOIs.
- Verify every superscript number has a matching entry, and that numbers first appear in ascending order.
- Watch narrative citations: "Smith et al.¹ showed…" keeps the name in the text and only the number as superscript.

## Output format

```
【Style detected】 author–date / Science / Nature / other → Cell numbered superscript
【In-text】 superscript numbers, consecutive? yes/no
【List order】 by first citation? yes/no
【Author lists】 full up to 10 names? surname-first? yes/no
【DOIs】 present for journal articles? yes/no
【Unresolved citations】 [...]
【Next】 cell-submission
```

## Anti-patterns

- **Do not** leave "(Author, year)" citations in a Cell manuscript.
- **Do not** order the reference list alphabetically — Cell numbers by first citation.
- **Do not** cut author lists to "et al." before 10 names.
- **Do not** copy the style of a pre-2022 *Cell* paper — it used author–date.

> Initial submission is format-free, so this pass matters most for revised and final files.
> Sources: Cell final file requirements, https://web.archive.org/web/20250601115528/https://www.cell.com/pb-assets/journals/EM/MasterFFCs/CELLFFC-1748635145927.pdf, and Cell Press announcement, https://www.cell.com/news-do/Cell-Press-referencing-style (search rendering), both 2026-12-28.
