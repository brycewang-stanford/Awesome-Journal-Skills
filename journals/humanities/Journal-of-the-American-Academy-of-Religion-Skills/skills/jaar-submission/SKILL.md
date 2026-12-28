---
name: jaar-submission
description: Use when running the final pre-submission preflight for the Journal of the American Academy of Religion (JAAR) via ScholarOne / Manuscript Central — anonymized main document plus separate title page, the broad-significance framing, length and abstract limits, in-text citation style, and house conventions. Final checks; it does not draft content.
---

# Submission Preflight (jaar-submission)

The last check before submitting through **ScholarOne / Manuscript Central**
(`mc.manuscriptcentral.com/jaarel`). Two avoidable failures to rule out first are a **subfield-only
framing** (returned before review) and an **under-anonymized** document (it is double-blind). Verify
volatile specifics on the official page first.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files Manuscript Central expects (anonymized main document + title page)
- Confirming framing, length, abstract, citation style, and anonymity are in order

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** American Academy of Religion (AAR) / Oxford University Press.
- **Portal:** **ScholarOne / Manuscript Central**, `mc.manuscriptcentral.com/jaarel`. Upload uses a
  **Main Document (anonymous)** designation plus a separate **Title Page** (and Figure/Table/
  Supplementary as needed). The upload page asks for **.doc, .rtf or .ps** and discourages LaTeX.
- **Review:** **double-blind (double-anonymous).** Average time to a **first decision ≈ 106 days**
  (as of 2022); a final decision can take **up to ~6 months**. **Rejection rate ≈ 90%** (~8 articles
  per issue, ~32/year) — the broad-significance gate is the first hurdle.
- **Length:** roughly **8,000–12,000 words including references and footnotes** (the page says
  "roughly").
- **Abstract:** **≤ 150 words.**
- **Framing:** the article must address a question of **broad and fundamental interest to the study of
  religion** and reach beyond its subfield, or it is **returned for reframing before review**.
- **Citations:** **in-text author-date**, NOT footnote citations; footnotes for substance only;
  alphabetized year-keyed reference list. Page numbers follow a **comma**: `(Wolf 1996, 33)`, not the older
  colon form. Otherwise the sheet follows the **Chicago Manual of Style, 18th edition** (see
  `jaar-citation-and-style`).
- **Funding:** authors must **name their funding sources, or state that there are none, during the
  submission process** (a portal field, not the anonymous main document).
- **AI use:** JAAR follows OUP's AI policy. Disclose generative-AI use in the **cover letter and the
  Acknowledgements** (and in the methods discussion if AI was part of the method); grammar correction and
  reference formatting are exempt. Keep the acknowledgement on the title page while the paper is anonymous.
- **Preprints:** allowed; a preprint does not bar submission, but its record must be updated with the
  published DOI on acceptance.
- **Data:** sharing data and code is strongly encouraged where ethically feasible; no data-availability
  statement is required. Public datasets are cited in the reference list.
- **House conventions:** gender-neutral language, serial comma, italicized foreign terms, consistent
  transliteration.
- **Fees / open access:** no submission fee is stated on the author pages (read 2026-12-27); an **optional open-access
  license** carries an OA charge alongside the standard license, and OUP **Read & Publish** agreements
  may cover it. OUP sets the exact APC on its live charges page — confirm there.

## Preflight checklist

### Framing & fit
- [ ] Introduction states broad, field-level significance (passes the reframing gate)
- [ ] The essay "has a point" — a contestable thesis, not description

### Length & abstract
- [ ] Within ~8,000–12,000 words **including references and footnotes**
- [ ] Abstract ≤ 150 words

### Anonymity (double-blind)
- [ ] **Anonymized main document** — no author name/affiliation; self-citations neutralized ("a prior
      study," not "my prior study")
- [ ] **Separate title page** with author info prepared as its own file
- [ ] Identifying **file metadata stripped** (document properties)
- [ ] Acknowledgments/funding moved off the anonymized document; funding sources (or "none") ready to enter
      in the portal
- [ ] Any generative-AI use disclosed in the cover letter and Acknowledgements

### Style & files
- [ ] **In-text author-date** citations; footnotes substantive only; reference list keyed and alphabetized
- [ ] Gender-neutral language, serial comma, foreign terms italicized, consistent transliteration
- [ ] Images (if any) with permissions; high-resolution where reproduced

### Ethics
- [ ] Original work; not under review elsewhere
- [ ] Fieldwork consent/positionality handled (see `jaar-sources-and-evidence`)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jaar-skills   # from a clone of the AJS repository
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

- A subfield-only introduction (triggers the pre-review reframing return)
- Author identifiers left in the main document or its metadata (breaks double-blind)
- Footnote citations instead of in-text author-date
- Abstract over 150 words; manuscript over the length range with bloated notes
- Planning a book-review submission — JAAR does **not** accept unsolicited reviews and does **not**
  publish reviews from **graduate students**; reviews are **commissioned** via the Book Review Editor

## Output format

```
【Framing】broad field-level significance + a "point"? [Y/N]
【Length/abstract】within ~8,000-12,000 incl. notes/refs; abstract ≤150? [Y/N]
【Anonymized】main doc + self-cites + metadata clean; separate title page? [Y/N]
【Citations】in-text author-date; footnotes substantive only? [Y/N]
【House conventions】gender-neutral + serial comma + foreign-term italics? [Y/N]
【Next】await decision → jaar-revision-and-response
```

## Desk-return ledger: why JAAR submissions bounce before review

JAAR itself states three of them: framing that is not broad enough, a better fit elsewhere, and unsolicited
book reviews. The others are style, length or anonymity breaches worth fixing first. Clear all of these before you press submit.

| Bounce trigger | Pre-empt by |
|----------------|-------------|
| Subfield-only framing | Open with field-level stakes (`jaar-topic-selection`) |
| Author identity in the main file | Anonymize body + strip document properties |
| Footnote citations | Convert to author-date (`jaar-citation-and-style`) |
| Over length / bloated notes | Prune notes; cite in-text |
| Abstract over the limit | Trim to the limit (≤150 words) |
| Unsolicited book review | Don't — reviews are commissioned via the Book Review Editor; not accepted unsolicited, and not from graduate students |
| Wrong fit (advocacy or pure area study) | Re-pitch as analytic study of religion, or choose another venue |

## Worked vignette: a clean preflight on a comparative essay

The comparative-offerings article is ready. The author runs the two-file check that ScholarOne /
Manuscript Central expects for double-anonymous review:

- **Main Document (anonymous).** "In my 2019 study" becomes "in a prior study"; the acknowledgments
  and a grant line are removed to the title page; document properties are cleared so no author name
  rides along in the metadata.
- **Separate Title Page.** Author name, affiliation, contact, acknowledgments, and funding live here,
  as their own file.
- **Framing line.** The first paragraph names what the comparison teaches the study of religion (the
  transactional-devotion analytic), so the office does not bounce it to reframe.
- **Style sweep.** In-text author-date throughout; serial commas; *dargah* and *ex voto* italicized
  and glossed; one transliteration system; abstract trimmed to the cap.

Hedged calibration: the portal (ScholarOne / Manuscript Central at `mc.manuscriptcentral.com/jaarel`),
the AAR/Oxford University Press ownership, and the double-anonymous model are stable anchors; the word
range, the abstract cap, file-designation labels, and the funding/AI rules were read on 2026-12-27 and can
change — recheck them on the journal's submission guidelines before this final pass.

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers and study-of-religion research tools
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official JAAR URLs behind every fact in this pack
