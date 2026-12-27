---
name: sf-submission
description: Use when running the final pre-submission preflight for Social Forces (SF) via ScholarOne Manuscript Central — double-anonymized preparation with a separate title page, the reference-inclusive 10,000-word cap, the 10 tables-and-figure-panels limit, Chicago 17th author-date, the data availability statement, ORCID, and the $50 processing fee. Final checks; it does not draft content.
---

# Submission Preflight (sf-submission)

The last check before pressing submit on **ScholarOne Manuscript Central** (`mc.manuscriptcentral.com/sf`).
SF is **double-anonymized**, so the most common avoidable failures are an under-anonymized manuscript
and a manuscript that misses the **reference-inclusive 10,000-word cap** or the **10-panel** exhibit
limit. Verify volatile specifics on the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata ScholarOne expects
- Confirming length, panel count, anonymization, and the data availability statement are all in order

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** UNC Chapel Hill (Dept. of Sociology) / **Oxford University Press**.
- **Portal:** **ScholarOne Manuscript Central** (`mc.manuscriptcentral.com/sf`); main document in Word or .odt
  (not PDF or LaTeX). No journal formatting is needed at first submission; SF strongly prefers tables and
  figures in line with the text.
- **Review model:** **double-anonymized** — anonymize the manuscript; all identifying info on a
  **separate title page**, which also carries the acknowledgements and the **abstract**.
- **Length:** **≤ 10,000 words including text, endnotes, and references** (references count).
- **Exhibits:** **≤ 10 tables and figure panels**; supplementary materials **≤ 10 pages**,
  mainly tables and figures, submitted with the manuscript.
- **Style:** **Chicago Manual of Style, 17th ed.** (author-date) required at final submission; any readable
  style is fine at first submission.
- **Data availability statement:** authors are **required** to include one in the paper; the page does not say
  it is checked at first submission, so include it now (see `sf-data-and-transparency`).
- **AI:** disclose any AI use both in the **cover letter** and in the **Methods or Acknowledgements**
  section; AI tools cannot be authors. In the anonymized file use the Methods section.
- **Cover letter:** must also disclose, with copies, any similar or related preprint, dissertation or
  paper by the same authors, and how this manuscript differs. Preprints do not bar submission.
- **Conflicts of interest:** declared for all authors at submission, including whether an editor or board
  member is an author.
- **Human subjects:** a Methods statement naming the approving ethics body, or explaining the exemption,
  plus informed consent.
- **ORCID:** encouraged for authors at submission.
- **Fee:** **$50 non-refundable** processing fee (**$20** for manuscripts written solely by students);
  no page charges were stated in June 2026 (not re-confirmed since; post-acceptance OA APCs apply only if you choose Creative Commons — 待核实 amounts).
  *(Fee re-verified 2026-12-27.)* It is also charged on desk rejections, and review does not start until
  it is paid.

## Preflight checklist

### Length & exhibits
- [ ] **≤ 10,000 words including text, endnotes, AND references** (recount with references)
- [ ] **≤ 10 tables and figure panels** total (count multi-panel figures by panel)
- [ ] Supplementary materials ≤ 10 pages
- [ ] Abstract on the title page, **no references** (no length limit is stated)

### Anonymity (double-anonymized)
- [ ] No author names, affiliations, acknowledgements, or funding details in the manuscript
- [ ] All identifying info on a **separate title page** file
- [ ] No obvious self-references; self-citations neutralized
- [ ] Identifying **file metadata stripped** (document properties)
- [ ] Funding sources entered in the ScholarOne fields (not the manuscript)

### Format & metadata
- [ ] One consistent, readable citation style (**Chicago 17th author-date** only at final submission)
- [ ] Main document is Word or .odt; tracked changes accepted; tables and figures in line with the text
- [ ] AI use disclosed in the cover letter and the Methods section; related papers and preprints listed
- [ ] ORCID ready for authors
- [ ] Figures/tables self-contained and accessible (see `sf-tables-figures`)

### Compliance & files
- [ ] **Data availability statement** drafted and included
- [ ] Ethics / IRB / consent (incl. consent to publish data) addressed; data anonymized
- [ ] **$50 processing fee** ready ($20 if student-only) — payable by card

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue sf-skills   # from a clone of the AJS repository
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

- Counting words **without** references and missing the real 10,000-word cap
- Discovering an 11th panel at upload (count panels, not figures)
- Leaving acknowledgements/funding/self-references in the manuscript (breaks anonymity)
- Formatting the **final** version to ASA or an in-house style instead of Chicago 17th author-date
- Submitting without the required data availability statement
- Using AI tools without disclosing them in both required places
- Budgeting the wrong fee (it is $50 / $20-student, not ASR's $25 or AJS's $30)

## Desk-reject triage before upload

Most avoidable SF declines at the screening stage are format and anonymity failures, not science
failures. Triage in priority order — the first failure a screener sees ends the submission before review:

| Screening check | Pass condition | Fails the desk if… |
|-----------------|----------------|--------------------|
| Word count | ≤ 10,000 incl. text, endnotes, refs | Counted without references, over the real cap |
| Panels | ≤ 10 tables + figure panels combined | An 11th panel hides in a multi-panel figure |
| Anonymity | No names/affil/acks/funding in text | Self-references or metadata leak identity |
| Title page | Separate file holds identifying info | Identity baked into the manuscript file |
| Fee | $50 / $20 paid | Unpaid: review does not start |

This table is a working aid; the guidelines do not publish desk-reject criteria. A data availability
statement is required in the paper, so include it now even though it is not a stated screening check.

Calibration (hedged): the fee is reported as roughly $50 ($20 student-only), the portal is ScholarOne,
and the style is Chicago 17th author-date — fees, abstract limits, and OA terms are the volatile items
to confirm against current guidelines.

## Worked vignette (illustrative)

A work-and-occupations manuscript looks "ready" at 9,700 words of text. The preflight catches what a
screener catches first: the reference list adds 1,100 words, pushing the true count to 10,800
(illustrative, over cap); a 3-panel figure plus eight tables makes 11 panels; and an acknowledgements
footnote names a grant. Fix: trim citations under 10,000, fold two tables into one for 10 panels, and
move the acknowledgement to the title page. Now it survives.

Referee fixes: "desk-rejected for length" → recount *with* references and endnotes; "anonymity
compromised" → strip file metadata and word self-citations in the third person.

## Output format

```
【Length】≤ 10,000 words INCLUDING references? [Y/N] (count)
【Exhibits】≤ 10 tables + figure panels? supplement ≤ 10pp? [Y/N]
【Anonymized】text + self-refs + metadata clean; title page separate? [Y/N]
【Word/.odt file + readable citation style + ORCID】[Y/N]
【Cover letter】AI use + related papers disclosed? [Y/N/NA]
【Data availability statement】included? [Y/N]
【Fee】$50 / $20-student ready? [Y/N]
【Next】await decision → sf-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Social Forces URLs behind every fact in this pack
