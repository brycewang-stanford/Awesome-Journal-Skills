---
name: joc-submission
description: Use when running the final pre-submission preflight for the Journal of Communication (JoC) via Manuscript Central — format selection, double-anonymous preparation, page/abstract caps, APA-7th formatting, Word (.docx), the Data Availability Statement, and declarations. Final checks; it does not draft content.
---

# Submission Preflight (joc-submission)

The last check before pressing submit on **Manuscript Central**. JoC is **double-anonymous**, so the
single most common avoidable failure is an under-anonymized main document or supplement. Verify
volatile specifics on the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata Manuscript Central expects
- Confirming the page/abstract caps are met and the manuscript is properly anonymized

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** International Communication Association (ICA) / Oxford University Press.
- **Portal:** **Manuscript Central** (`mc.manuscriptcentral.com/jcom`).
- **Review model:** **double-anonymous** — anonymize the main document **and** supplemental materials;
  provide a separate title page.
- **Files:** one main document, one title page (contact information and a brief biographical statement
  for each author), and at most **one** supplemental-materials document, all in Word.
- **Formats:** original research article (main document ≤ 35 pages), **JoC Forum** (review essays on
  three or more books, 3,000–6,000 words; contact the Forum editors first), special-issue submissions.
  Responses to articles are by invitation only.
- **Abstract and keywords:** **≤ 150 words**, on page 1 with the title and **at least 5 keywords**.
- **Length:** main document **≤ 35 pages**, including the abstract, main text, references, tables,
  figures, and endnotes; the supplemental document does not count. Effect sizes should be supplied when
  appropriate. Provide **alt text** for figures.
- **Style & file:** **APA 7th edition**; **Microsoft Word (.docx)** (PDF not accepted); 12-pt Times New
  Roman, double-spaced, 1.0-inch margins.
- **Self-citations:** written in the **third person**.
- **Transparency:** **Data Availability Statement required for published articles**, under the heading
  "Data availability"; **preregistration is not required** — if you have one, document it in the cover
  letter and keep author information out of the public record; use the cover letter also to explain any
  overlap with your other papers on the same primary data; **Open Science Badges** are supported for open data, open
  materials, and preregistration (submit the badge application form with the manuscript). The guidelines describe no **Registered Reports** (Stage 1/Stage 2) track
  (read 2026-12-28) — do not assume one exists.
- **AI use:** the JoC guidelines have no AI section; OUP's journals-wide ethics page requires AI use
  (content, images, code, data processing, translation) to be disclosed **both in the cover letter and in
  the Methods or Acknowledgements**. AI tools cannot be authors. Acknowledgments are
  stripped for anonymous review, so Methods is the practical place (this pack's advice).
- **Review process:** **double-anonymous**; an editor-in-chief or associate editor acts as action editor.
  The number of reviewers is not stated; the editors-in-chief screen for format, quality and fit with the
  journal's mission, and reject at once papers that closely resemble your published articles.
- **Fee & open access:** the author guidelines mention no submission fee (read 2026-12-28); **hybrid open-access** option —
  authors may pay an OA fee (APC) to make the accepted manuscript freely available. **Read-and-Publish
  agreements may cover the APC**; OUP's Research4Life and discretionary waivers apply only to fully open
  access journals, not to hybrid JoC. The exact APC amount/currency is maintained separately by OUP and changes — confirm the
  current figure on the live OUP charges page.
- **Decision timeline:** "in most instances" within **90 days** for initial submissions; may vary.
- **Editors:** handover in progress — new editors-in-chief since September 2026, full responsibility from
  January 2027. Re-read the author guidelines at upload; the new team may revise them.

## Preflight checklist

### Format & length
- [ ] Format chosen and its cap met (article ≤ 35 pages / Forum review essay 3,000–6,000 words)
- [ ] Page count includes abstract, text, references, tables, figures, endnotes
- [ ] Page 1 = title, abstract ≤ 150 words (question + approach + finding), **≥ 5 keywords**

### Anonymity (double-anonymous)
- [ ] No author names, affiliations, or acknowledgments in the **main document**
- [ ] **Supplemental materials also anonymized** (no identifying links/paths)
- [ ] **Self-citations in the third person** ("Smith and Lee (2024) showed…", not "as we showed…")
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate (non-anonymous) title page with contact info + brief bio prepared as a distinct file

### Format & metadata
- [ ] APA 7th edition formatting; consistent author-date citations
- [ ] **Word (.docx)**, 12-pt Times New Roman, double-spaced, 1.0-inch margins
- [ ] Figures/tables self-contained, accessible (see `joc-tables-figures`)

### Compliance & files
- [ ] Ethics / IRB / human-subjects compliance
- [ ] **Data Availability Statement** included; preregistration noted in cover letter if applicable
- [ ] AI use, if any, disclosed in the cover letter **and** in Methods/Acknowledgements (OUP policy)
- [ ] Open Science Badge materials staged if a badge is claimed (see `joc-open-science-and-transparency`)

## Desk-reject and return-to-author patterns (avoidable before upload)

JoC's editors-in-chief screen for format, quality, and fit before review. The table is this pack's
view of avoidable failures, not a published list of editor actions — fix them in the preflight:

| Trigger seen at intake | Editor action | Preflight fix |
|------------------------|---------------|---------------|
| Author name in main doc or file properties | returned for anonymity | strip metadata; identity to the title page |
| Abstract > 150 words | returned for format | cut to ≤ 150; question + approach + finding |
| Main document > 35 pages (all elements counted) | returned for length | move robustness grids and codebooks out |
| PDF uploaded as main file | rejected at upload | submit Word (.docx) |
| No Data Availability Statement | cannot be published without one | add the DAS (repository + identifier, or exemption) |
| "Too narrow / platform-specific" intro | declined without review | reframe to field-wide reach |

## Calibration anchor: what "ready" means at JoC (hedged)

A JoC-ready submission clears three bars at once: a **theory-advancing** contribution (not a bare
effect), **valid message/exposure measurement** an expert referee will trust, and **broad
significance** legible to ICA's readership. Volatile specifics — page rules, badge mechanics, exact
APC amount, decision timeline — drift; **confirm against the current submission
guidelines**.

## Worked micro-example: a 5-minute anonymity sweep (illustrative)

Before upload, a content-analysis manuscript runs the sweep: (1) search the main doc for the author
surname — two first-person self-cites get rewritten in the third person; (2) an OSF link in the
supplement resolving to a named project page is swapped for an anonymized one (private Figshare link,
Dataverse Anonymous Preview URL, or, for an existing OSF project, a view-only link created before 2027-02-19); (3) clear
the author field in document properties; (4) confirm the codebook and intercoder-reliability report
sit in the supplement, not the main text. Any of the four could get the paper returned.

OSF: no new OSF projects since 2026-11-16, and all become read-only after 2027-02-19 (https://www.cos.io/osf-changes, read 2026-12-28).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue joc-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, supplements, or file metadata (breaks anonymity)
- First-person self-references ("as we previously found") instead of third-person
- Submitting a PDF when JoC requires Word (.docx)
- Abstract over 150 words; main document over 35 pages
- Omitting the Data Availability Statement

## Output format

```
【Format】Article / JoC Forum / Special issue (cap met? Y/N)
【Anonymized】main doc + supplements + file metadata clean? [Y/N]
【Self-citations third person】[Y/N]
【Abstract】word count (≤150)
【Length】≤ 35 pages incl. refs/tables/figures/endnotes? [Y/N]
【APA 7th + Word .docx】[Y/N]
【Data Availability Statement】included? [Y/N]
【Next】await decision → joc-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official JoC URLs behind every fact in this pack
