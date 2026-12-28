---
name: aerj-submission
description: Use when running the final pre-submission preflight for the American Educational Research Journal (AERJ) via ScholarOne Manuscripts — masked preparation, length and abstract limits, APA 7th-edition formatting, ORCID, and a separate title page. Final checks; it does not draft content.
---

# Submission Preflight (aerj-submission)

The last check before pressing submit on **ScholarOne Manuscript Central**. AERJ is **masked**, so the
single most common avoidable failure is an under-anonymized manuscript or identifying metadata. Verify
volatile specifics on the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata ScholarOne expects
- Confirming length/abstract limits, masking, and APA compliance

## Process facts (re-verified 2026-12-27 against the guidelines page as archived 2026-12-23; re-check live page before upload)

- **Owner / publisher:** American Educational Research Association (AERA) / SAGE. AERJ is the
  **flagship journal of AERA**.
- **One integrated journal — do NOT choose a section.** AERJ was *formerly* divided into **Social and
  Institutional Analysis** and **Teaching, Learning, and Human Development** sections, but the
  integrated AERJ began receiving new manuscripts on **July 1, 2015** and publishing on
  **January 1, 2016**. Submit to the single integrated journal; do not pick between the former sections.
- **Portal:** **ScholarOne Manuscripts** at **https://mc.manuscriptcentral.com/aerj**.
- **Review model:** **double-anonymous / masked** — names only on the **separate title page file**, which must
  carry every author's name, affiliation, street address, e-mail, and phone number. **Funding sources must be
  removed** from the manuscript as well as names and affiliations.
- **Self-citations:** the guidelines ask you to cite your own work as "Author, year" (first inside the
  parentheses; "Author & --, year" with outside co-authors) and to list these entries at the **top** of the
  reference list with no title or journal. Do not cite in a way that signals ownership.
- **Length:** manuscript **maximum 50 pages**, double-spaced, 12-pt, 1" margins, **inclusive** of tables,
  figures, notes, and references; 8.5" x 11" paper.
- **Abstract:** **100–120 words**, plus keywords (AERA journals typically list **3 to 5**).
- **Style:** **APA 7th edition** for the whole manuscript, **including the reference list** ("All references
  should follow APA style"). It is not SAGE Harvard.
- **Files:** Word, or LaTeX submitted with the corresponding PDF. Tables on separate sheets after the
  references, editable; figure captions on their own sheet; one high-quality file per figure.
- **Appendices:** count toward the 50 pages. Anything beyond goes in a separate file headed "ONLINE
  SUPPLEMENTARY MATERIALS" with "online" in the file name.
- **ORCID:** the AERJ guidelines do not mention it (read 2026-12-28); have an iD ready in case ScholarOne asks.
- **AI use:** the AERJ guidelines do not mention AI. Sage's publisher-wide policy requires material AI use
  (e.g., analysis, coding, literature synthesis, translation, code, figures) to be disclosed on the title page
  **and** in the main manuscript; spelling, grammar, and formatting help is exempt.
- **Fee:** the SAGE guidelines state there is **no fee to publish or submit**; gold OA via **SAGE Choice** is optional (USD 3,640 on Sage's 2026 price list; recheck each year).
- **Decision timeline / acceptance rate / AERA-membership-to-submit:** not stated in the SAGE author
  guidelines (read 2026-12-28); do not quote a figure.

## Preflight checklist

### Fit & length
- [ ] Dominant education-research lens named for **integrated** AERJ fit (one journal; do **not** pick a former section)
- [ ] Manuscript within the 50-page maximum, including tables/figures/notes/references
- [ ] Abstract **100–120 words**, stating purpose + method + finding + significance

### Masking (anonymous review)
- [ ] No author names/affiliations/acknowledgments/**funding sources** in the manuscript file
- [ ] No identifying citations, references, or footnotes; own work cited as "Author, year" and listed first in the references
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate **title page file** with all author/affiliation/contact details; corresponding author marked
- [ ] Anonymized preregistration / OSF link if referenced

### Format & metadata
- [ ] **APA 7th edition** formatting throughout, including the reference list, with DOIs
- [ ] Double-spaced, 12-pt, 1" margins
- [ ] Keywords supplied (typically 3 to 5)
- [ ] Corresponding-author **ORCID** ready (not stated as a requirement in the guidelines text)
- [ ] Figures/tables self-contained, accessible, anonymized (see `aerj-tables-figures`)

### Compliance & materials
- [ ] IRB / human-subjects / consent compliance per AERA ethics
- [ ] Reporting meets the AERA standard for the method (see `aerj-transparency-and-data-policy`)
- [ ] Data/code availability or access plan documented
- [ ] Material AI use, if any, disclosed on the title page and in the manuscript (Sage policy)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue aerj-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks masking)
- Abstract outside 100–120 words; manuscript over the page limit
- Letting the manuscript read as a specialty-journal paper with no field-wide AERJ fit
- Mixing citation styles instead of clean APA 7th
- Budgeting for a submission fee that is not charged (verify)

## Desk-reject triggers at upload (AERJ-specific)

ScholarOne screening and the editors catch avoidable failures before review. This table maps
the most common pre-submission errors to their consequence so you can clear each one.

| Failure at upload | What it breaks | Avoidable fix |
|-------------------|----------------|---------------|
| Author name in text/metadata | Masked review | Strip identifiers; move them to the title-page file |
| No clear AERJ fit | Editor/reviewer match | Name the dominant education lens and field-wide significance |
| Abstract over the limit | Format compliance | Trim to the stated word range; verify the figure |
| Over-length manuscript | Inclusive page count | Cut to the page limit counting tables/figures/refs |
| Mixed citation styles | APA-7 compliance | Run a single clean author-date pass |

## Worked preflight vignette (illustrative)

A team is uploading a **mixed-methods evaluation of a community-schools initiative** to AERJ. The
preflight catches three things: an acknowledgments line thanking a named foundation
(breaks masking), an abstract of **134** words (illustrative, over a 100–120 target), and a figure
note citing "our prior district study" (a self-citation tell). Fixing all three before submission —
moving funder thanks to the title page, trimming the abstract to **118** words, neutralizing the
self-reference — converts a likely desk return into a clean send-out. Confirm the exact length and
abstract limits against the journal's current submission guidelines.

## Referee/editor pushback the preflight pre-empts

- *"This is not anonymized."* → Strip text, self-citation, and file-metadata identifiers before upload.
- *"The paper reads too narrow for AERJ."* → State the dominant education lens and field-wide stake in the introduction (the guidelines do not mention a cover letter; repeat it there only if you send one).
- *"Reporting materials missing."* → Have the AERA-standard reporting and data-availability plan ready
  at submission, not after acceptance.

## Output format

```
【AERJ fit】dominant lens + field-wide stake stated? [Y/N]
【Masked】text + self-refs + file metadata clean + separate title page? [Y/N]
【Abstract】word count (100–120)
【Length】within limit incl. tables/figures/refs? [Y/N]
【APA 7th + ORCID】[Y/N]
【Reporting + data plan】ready? [Y/N]
【Next】await decision → aerj-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — APA reference managers, anonymization, repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official AERJ submission facts
