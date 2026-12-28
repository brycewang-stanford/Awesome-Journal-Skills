---
name: phg-submission
description: Use when running the final pre-submission preflight for Progress in Human Geography (PiHG) via SAGE Track — genre selection, double-anonymous preparation, the ~8,000-word inclusive cap, the ~100-word abstract, 5+ keywords, SAGE Harvard style, ORCID, the mandatory AI-use declaration, and ethics declarations. Final checks; it does not draft content.
---

# Submission Preflight (phg-submission)

The last check before pressing submit on **SAGE Track**. PiHG is **double-anonymous** and has a **short,
inclusive word cap**, so the two most common avoidable failures are an **under-anonymized** manuscript and
an **over-length** one — plus the fatal misfit of sending an **empirical study** to a review journal.
Verify volatile specifics on the official pages before relying on them (检索于 2026-12-27；以官网为准).

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata SAGE Track expects
- Confirming the essay is a review (not an empirical study), within cap, and anonymized

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** **SAGE** (PiHG founded 1977 at Edward Arnold).
- **Portal:** **SAGE Track** (ScholarOne-based), via the SAGE journal page.
- **Genre:** free-standing **review article** (open submission) vs. commissioned **Progress Report**
  (~4,000 words, invited — do not submit cold). SAGE states the journal **no longer publishes** Viewpoints,
  Forums, regular book reviews, or the PiHG annual lectures; environmental-geography reviews now belong to
  *Progress in Environmental Geography*. Confirm the piece is a **critical review**, not an
  empirical study — **PiHG does not publish empirical results or detailed cases**.
- **Review model:** **double-anonymous** peer review. Anonymize the manuscript; provide a separate title page.
  Two independent reviews are needed for a Revise or Accept decision; the journal does not take reviewer
  recommendations from authors.
- **Length:** review article **~4,000–8,000 words**, **incl. endnotes**, **excl. bibliography**
  ("should NOT EXCEED 8000 words").
- **Abstract & keywords:** **unstructured abstract ~100 words**; **minimum 5 keywords**, listed after the abstract.
- **Style:** **SAGE Harvard** author–date referencing, consistent throughout.
- **ORCID:** the submitting author's ORCID iD is listed among the information **required for submission**;
  co-authors are strongly encouraged to link theirs before acceptance.
- **Title page (separate file):** carries acknowledgments plus a **"Statements and Declarations"** section with
  every sub-heading present — ethical considerations, consent to participate, consent for publication,
  conflicting interests, funding, data availability — writing "Not applicable" where one does not apply.
  An Author Contributions (CRediT) heading follows the acknowledgments, and roles are entered during submission.
- **AI declaration:** under PiHG's own 2026 policy statement **every submission needs a detailed declaration of
  AI use or non-use**, covering preparation, writing, and formatting/presentation separately. AI help with
  writing may amount at most to editing and proofreading. This is stricter than SAGE's general policy, which has
  AI use disclosed **on the title page and within the main manuscript**; where a non-use declaration goes is
  not confirmed, so check the live page.
- **Ethics:** **COPE** member; follow SAGE research-integrity policies. Positionality where relevant.
- **Fee:** **no fees to submit or publish**; optional open access is paid through SAGE Choice or covered by an
  institutional agreement.

## Preflight checklist

### Genre, fit & length
- [ ] Piece is a **critical review / theory essay**, not an empirical study (delete-the-data test passed)
- [ ] Genre correct: review article (open) vs. Progress Report (invited only); not a discontinued format
- [ ] Within **~8,000 words including endnotes** (excl. bibliography); count computed over the whole essay
- [ ] One-line statement of the intervention/contribution ready for the cover letter

### Abstract, keywords & style
- [ ] Unstructured abstract **~100 words**, stating the intervention (not just the topic)
- [ ] **5+ specific keywords** present
- [ ] SAGE Harvard referencing, consistent; reference list complete

### Anonymity (double-anonymous)
- [ ] No author names, affiliations, or acknowledgments in the manuscript
- [ ] Self-citations neutralized; no "as we argued in…"
- [ ] File metadata stripped (document properties, comments)
- [ ] Separate, non-anonymous title page prepared as a distinct file, with the "Statements and Declarations" section complete

### Metadata, exhibits & compliance
- [ ] ORCID ready for the submitting author (required)
- [ ] Conceptual exhibits meet format specs (vector, grayscale-legible) — see `phg-tables-figures`
- [ ] Cover letter states the genre, the intervention, and fit with PiHG
- [ ] Competing interests and funding declared on the title page even if none; positionality where relevant
- [ ] **AI-use or non-use declaration** written for preparation, writing, and formatting; placement checked on the live page
- [ ] For a structured/systematic review: search documented (databases, dates, queries) if applicable

## The misfit trap (PiHG-specific)

The fastest rejection is **an empirical paper sent as a review**. Before upload, re-confirm: the essay's
spine is an **argument about a literature**, its conclusion **exceeds any single cited work**, and there is
**no findings section**. If any of these fails, this is the wrong journal — do not submit.

## File set for SAGE Track (verify current requirements)

- Anonymized main manuscript (no identifiers, clean metadata)
- Separate, non-anonymous title page (authors, affiliations, acknowledgments, Statements and Declarations)
- Conceptual figures/exhibits at required resolution (vector where possible)
- Cover letter (genre, intervention, fit); any supplementary material; the AI declaration; preprint DOI if posted

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue phg-skills   # from a clone of the AJS repository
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

- Sending an empirical study "framed as a review" (top desk-reject cause)
- Overrunning the short cap once endnotes are counted
- Leaving author identifiers in text, self-citations, or file metadata
- Topic-only abstract; fewer than 5 keywords; non-Harvard citations
- Submitting an uncommissioned "Progress Report"

## Output format

```
【Genre / fit】review article / Progress Report(invited) · is-a-review-not-a-study? [Y/N]
【Word count】total incl. endnotes vs. ~8,000 cap (excl. bibliography)
【Abstract / keywords】~100-word intervention abstract + 5 keywords? [Y/N]
【Anonymized】text + self-refs + metadata clean? [Y/N]
【Style / ethics】SAGE Harvard + ORCID + disclosures? [Y/N]
【Next】await decision → phg-review-process (what to expect) → phg-rebuttal on revision
```

## Supplementary resources

- [`./templates/checklist.md`](./templates/checklist.md) — copy-paste preflight checklist
- [`./templates/manuscript_template.md`](./templates/manuscript_template.md) — review-essay skeleton in PiHG shape
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official SAGE/PiHG URLs behind every fact
