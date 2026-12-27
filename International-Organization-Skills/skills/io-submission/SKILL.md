---
name: io-submission
description: Use when running the final pre-submission preflight for International Organization (IO) via Editorial Manager — article-type selection, double-blind preparation (third-person self-citation), word caps, separate abstract/word-count/acknowledgments, proofs and survey instruments due at first submission, supplementary material (~20 pages), ORCID, and the Data Availability Statement. Final checks; it does not draft content.
---

# Submission Preflight (io-submission)

The last check before pressing submit on **Editorial Manager**. IO is **double-blind**, so the single
most common avoidable failure is a manuscript that reveals the author through first-person
self-references. Verify volatile specifics on the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata Editorial Manager expects
- Confirming the chosen article type's cap is met and the manuscript is properly anonymized

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** **IO Foundation** / **Cambridge University Press**.
- **Portal:** **Editorial Manager** (`https://www.editorialmanager.com/io`; confirmed 2026-12-27).
  **All co-authors need accounts** in the IO system before submission.
- **Office breaks:** manuscripts submitted after 18 December 2026 are processed from 4 January 2027; the
  next announced break is 15–26 March 2027.
- **Review model:** **double-blind** — anonymize the manuscript; provide a separate title page.
- **Article types:** Research Article (**≤ 14,000 words**), Research Note (**≤ 8,000**), Essay
  (**≤ 10,000**). Word limits **include tables, figures, and notes**; **exclude the bibliography**.
- **Abstract / word count / acknowledgments:** submitted **separately** from the manuscript, with no
  identifying information in the abstract. IO states **no numeric abstract cap** (checked 2026-12-27).
- **Self-citation:** after the title page, **omit identity-revealing self-references**; cite your own
  work in the **third person**.
- **Footnotes / style:** any generally accepted citation style is fine at submission; **accepted**
  manuscripts must convert to **short author-date footnotes**. Figures and tables go in the main file.
- **Supplementary material:** **should rarely exceed twenty pages**, especially at initial submission;
  editors accept longer files when needed for a full survey instrument, protocol, or formal proof.
- **Required at first submission where applicable:** **complete proofs** for formal models; all relevant
  **survey instruments and experimental protocols**. You will also be asked for a pre-analysis-plan link
  (preregistration is strongly encouraged) and must answer research-ethics questions.
- **Declarations:** the submission page asks for **competing-interests** and **funding** declarations under
  their own headings at the back of the manuscript. Cambridge's linked anonymising guide keeps funding and
  disclosures out of the reviewer file, so put identifying wording on the title page; ask
  `managingeditor@iojournal.org` if unsure.
- **AI use:** declare AI that generated text or images (translation included) or analysed data — tool,
  version, dates, how used; drafting help must also be noted in the **cover letter**. Basic
  spelling/language checks are exempt; AI cannot be an author.
- **Originality:** IO does not evaluate revised versions of papers it has already considered, nor papers
  with half or more of their material published or under review elsewhere. Preprints are allowed.
- **ORCID:** required for the **corresponding author**.
- **Data:** **none at initial submission**; requested at **conditional acceptance**; verified by IO
  staff before final acceptance; **Data Availability Statement** (quantitative articles) before the
  reference list.
- **Fee:** no submission fee listed (fees page re-read 2026-12-27). Hybrid Cambridge journal; post-acceptance Gold OA is optional — Cambridge 2026 standard APC **£2,610 / US $3,655** plus tax, often covered by institutional agreements or waivers (re-verify the current rate before submission).

## Preflight checklist

### Article type & length
- [ ] Type chosen and its word cap met (Article ≤ 14,000 / Note ≤ 8,000 / Essay ≤ 10,000)
- [ ] Word count **includes tables/figures/notes; excludes bibliography and supplement** — recomputed on
      that basis (IO counts PDFs with the Monterey Language Institute tool)
- [ ] Abstract, word count, and acknowledgments prepared as **separate** items

### Anonymity (double-blind)
- [ ] No author names, affiliations, or acknowledgments inside the manuscript
- [ ] **Third-person self-citation** after the title page; no "as we showed in…"
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Anonymized pre-analysis plan / OSF link if preregistration is referenced
- [ ] Separate (non-anonymous) title page prepared as a distinct file

### Format & metadata
- [ ] One generally accepted citation style, complete reference list (IO footnote style comes at acceptance)
- [ ] Corresponding-author **ORCID** ready; every co-author registered in Editorial Manager
- [ ] **Data Availability Statement** placed before the reference list (quantitative papers)
- [ ] Competing-interests, funding, and any AI-use declarations written without breaking anonymity
- [ ] Supplementary material within the ~20-page norm; figures/tables self-contained (see `io-tables-figures`)

### Compliance & verification-readiness
- [ ] Ethics / IRB / human-subjects compliance where applicable
- [ ] Original work; preprint status checked against Cambridge preprint policy
- [ ] **Formal model? Complete proofs included now** — IO requires them at initial submission
- [ ] **Survey/experiment? Full instruments and protocols included now**; pre-analysis-plan link ready
- [ ] Reproducibility package **staged** so IO staff can verify after conditional acceptance (see `io-transparency-and-data-policy`)

## Avoidable-rejection triage (catch these before upload)

Some failures are administrative, not intellectual, and IO's double-blind, word-counted process punishes
them disproportionately. Rank your final pass by severity:

| Severity | Failure | Where it bites |
|----------|---------|----------------|
| Fatal | author identity leaks (first-person self-cite, acknowledgments, metadata) | double-blind integrity |
| Fatal | word count omits tables/figures/notes; paper is actually over cap | desk return for length |
| Medium | no Data Availability Statement before the references | transparency-policy gap |

The two fatal rows are the most common avoidable IO rejections; both are caught by a clean-room read of
the anonymized PDF and a recomputed word count.

## Worked preflight vignette (illustrative)

A treaty-compliance study is "ready." The recompute: body 12,400 words, but two dyadic tables and three
figures add ~1,900 word-equivalents and footnotes another ~400, so the true count nears 14,700 — *over*
the 14,000 Research Article cap (figures illustrative; recount on IO's stated basis). The fix is not
prose-trimming alone: move one robustness table and the balance table into supplementary material (within
the ~20-page norm). The clean-room pass then catches "as we showed in Author 2021" — a first-person
self-reference — rewritten in the third person. Only then does it go to Editorial Manager. Confirm every
numeric cap and the current portal against the journal's current submission guidelines before relying on them.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue io-skills   # from a clone of the AJS repository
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

- First-person self-references or author identifiers left in the text/metadata (breaks double-blind)
- Counting words without tables/figures/notes (IO includes them; bibliography is excluded)
- Putting the abstract/acknowledgments inside the manuscript instead of submitting them separately
- Sending a long paper into the Research Note (≤ 8,000) type
- Supplementary material far over ~20 pages at initial submission
- Uploading before a clean-room read of the anonymized PDF (the cheapest catch for the fatal failures)

## Output format

```
【Type】Research Article / Research Note / Essay (cap met? Y/N)
【Anonymized】third-person self-cites + metadata clean? [Y/N]
【Abstract/word-count/acknowledgments separate】[Y/N]
【Word count basis】incl. tables/figures/notes, excl. bibliography? [Y/N]
【ORCID + co-author accounts + declarations + DAS】[Y/N]
【Proofs / survey instruments / protocols included now】[Y/N/NA]
【Repro package staged for verification】[Y/N]
【Next】await decision → io-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official IO URLs behind every fact in this pack
