---
name: conbio-submission
description: Use when running the final pre-submission preflight for Conservation Biology via Wiley's ScholarOne Manuscript Central — article-type selection, double-blind preparation, word/abstract caps, separate cover page (impact statement, keywords, AI-use statement), Transparency checklist, data-availability statement, and declarations. Final checks; it does not draft content.
---

# Submission Preflight (conbio-submission)

The last check before pressing submit on **Wiley ScholarOne Manuscript Central**
(`mc.manuscriptcentral.com/conbio`). *Conservation Biology* is **double-blind**, so the single most
common avoidable failure is an under-anonymized manuscript. Check upload-week specifics on the official
page before relying on them (per-type caps can change — see `resources/official-source-map.md`).

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata ScholarOne expects
- Confirming the chosen article type's caps are met and the manuscript is properly anonymized

## Process facts

- **Owner / publisher:** Society for Conservation Biology (SCB) / Wiley.
- **Portal:** **Wiley ScholarOne Manuscript Central** (`mc.manuscriptcentral.com/conbio`; the address in the
  journal's Instructions and on SCB's journal page).
- **Review model:** **double-blind** — anonymize the manuscript and author identities; provide a
  separate cover page. Self-citations may stay; cover-page information must not appear in the manuscript.
- **Article types & word limits:** Contributed Paper 7,000; Review and Systematic Review 8,000; Essay
  5,000; Research Letter 3,500 (Research Note is no longer listed); Practice and Policy 5,000; Methods 5,000 in
  the May 2025 PDF but 7,000 in a rendering of the web page (check); Registered Report ~3,500 (stage 1)
  and 7,000 (stage 2); Comment 2,000; Diversity 2,000; Letter 1,000. Manuscripts substantially over the
  limit are not sent for review.
- **Abstract:** **≤ 300 words** per the Style Guide (none for Letters, Comments, or Diversity).
- **Word count:** runs from the **Abstract through the Acknowledgments**; **excludes** the reference
  list, table and figure legends, and the body of tables.
- **Free format at first submission:** number all lines; IMRAD without combined Results/Discussion (not
  required for Essays, Diversity, or Practice and Policy); author-year citations; tables and figures
  after the references; no text boxes. The full Style Guide applies at revision.
- **Exhibits:** the 2023 Style Guide allows about **one table/figure per 1,000 words**.
- **Cover page (separate file):** title, article impact statement (≤ 140 characters), 5-8 keywords,
  word count, affiliations, one corresponding author, Acknowledgments text, preprint link if any, and
  the AI-use statement below.
- **AI use:** the current web Instructions ask for a cover-page statement in **every** case: either that
  AI was not used, or which section, tool/version/provider, human review, and effect on results. AI may
  help find data and literature, streamline analysis, and improve English; it should not create data,
  interpret literature or data, or compose the manuscript.
- **Also required:** the Transparency, Openness, and Reproducibility Checklist, ORCID, a conflict-of-interest
  declaration in ScholarOne, and suggested reviewers (6 in the May 2025 PDF, at least 4 in a rendering of
  the web page).
- **Costs:** the subscription route has **page charges** of US$150 per page (US$120 for SCB members;
  paid-up members may request a full waiver); optional open access is US$3,570 on Wiley's Journal Finder and open-access
  page but US$3,400 in the Instructions (check), less 20% for SCB members.
- **Cover letter:** use it to describe any data, figures, or text already published, in press, or submitted
  elsewhere.
- **Data:** **data-availability statement** for research/synthesis articles; the journal-specific Wiley
  tier encourages data sharing, so archive shareable data/code in a DOI-capable repository and document
  restrictions for sensitive data.

## Preflight checklist

### Article type & length
- [ ] Article type chosen and its word cap met (count Abstract → Acknowledgments, references excluded)
- [ ] Abstract ≤ 300 words, states problem + approach + finding (omit where the type forbids it)
- [ ] Exhibit count within ~one per 1,000 words; extras moved to Supporting Information

### Anonymity (double-blind)
- [ ] No author names, affiliations, or acknowledgments in the manuscript
- [ ] Self-references neutralized ("as we showed in…" removed); the preprint, if any, is not cited
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate (non-anonymous) cover page prepared as a distinct file, with impact statement (≤ 140
      characters), 5-8 keywords, word count, Acknowledgments, and the AI-use statement

### Format & content
- [ ] All lines numbered; author-year citations; Style Guide title rules followed (full Style Guide
      formatting is only required at revision)
- [ ] IMRAD order where required; no combined Results/Discussion; no separate Conclusion
- [ ] Figures/tables/maps self-contained and accessible; sensitive localities masked
      (see `conbio-figures-and-tables`)
- [ ] **Conservation relevance** stated explicitly (see `conbio-conservation-relevance-and-implications`)

### Compliance & data
- [ ] Ethics / permits / animal-care / human-subjects compliance stated in Methods
- [ ] Transparency, Openness, and Reproducibility Checklist completed (ScholarOne, Instructions and Forms)
- [ ] **Data-availability statement** drafted; data/code package staged for a public repository
      (see `conbio-reporting-and-data-policy`)
- [ ] Sensitive-species data masked; restricted-data access path provided

## ScholarOne file manifest (stage the upload in this order)

The Instructions ask for the manuscript (Word, PDF, or LaTeX), a separate cover page, Supporting
Information, and an optional graphical abstract. Assemble:

1. **Anonymized main document** — blinded manuscript with the abstract, IMRAD body, references,
   and the Supporting Information paragraph; no names, affiliations, or acknowledgments.
2. **Separate cover page** — the only file with author identities: affiliations, the corresponding
   author, impact statement, keywords, word count, Acknowledgments, and AI-use statement.
3. **Tables, figures, and maps** — placed in the main document after the references; self-contained, colorblind-safe, legible in grayscale, with sensitive
   localities masked (see `conbio-figures-and-tables`).
4. **Supporting Information** — full model output, balance/sensitivity runs, protocols.
5. **Statements (not separate files)** — ethics/permits/animal-care/human-subjects declarations go in
   Methods; conflicts of interest are declared in ScholarOne; have the data-availability statement ready.

Confirm the exact file prompts, declaration wording, and any per-type caps on the live Wiley Instructions
for Authors page during upload week; treat all of them as live-check items.

## Anonymization scrub sequence (the most common avoidable failure)

Run these in order before the blinded document is final:

- Strip **document metadata**: author name in file properties, tracked-change authorship, comment
  initials, and the PDF producer/author fields.
- Neutralize **self-citation**: change "as we showed in (Author 2021)" to "as shown in (Author 2021)";
  keep the reference in the reference list so the argument is intact.
- Blind **fieldwork tells**: an unusual site name, the institution behind a permit, or a lab-specific dataset can
  identify the group as surely as a byline — describe the site generically in the blinded copy, but keep
  permit numbers in Methods, where the Instructions ask for them.
- Move all **acknowledgments and funding** to the cover page; they routinely leak identity.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue conbio-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks double-blind)
- Merging the cover page into the blinded manuscript instead of uploading it as a separate file
- Abstract over 300 words; word count outside the chosen type's cap
- Sending a long paper to the Research Letter or Comment type
- Choosing Registered Reports after results exist
- Submitting with no data-availability statement or with sensitive locations exposed

## Output format

```
【Article type】Contributed Paper / Research Letter / Review / Essay / Practice & Policy / Comment (cap met? Y/N)
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Abstract】word count (≤300, or N/A)
【Word count】within cap (Abstract→Acknowledgments)? [Y/N]
【Cover page】impact statement + 5-8 keywords + AI-use statement? [Y/N]
【IMRAD + title rules】[Y/N]
【Data-availability statement + package staged】[Y/N]
【Next】await decision → conbio-revision-and-rebuttal on revision
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Conservation Biology URLs behind every fact in this pack
