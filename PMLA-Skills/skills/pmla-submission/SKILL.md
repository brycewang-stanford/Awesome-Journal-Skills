---
name: pmla-submission
description: Use when running the final pre-submission preflight for PMLA (Publications of the Modern Language Association) via the ScholarOne site — venue selection, MLA-membership eligibility, anonymous preparation, word range, MLA style, cover sheet, and AI-content disclosure. Final checks; it does not draft content.
---

# Submission Preflight (pmla-submission)

The last check before submitting on **PMLA's ScholarOne site** (`mc.manuscriptcentral.com/pmla`). PMLA
is **anonymous (blind)**, so the most common avoidable failure is a self-identifying manuscript — and
the most common eligibility failure is a non-member author. Verify volatile specifics on the official
page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata ScholarOne expects
- Confirming the word range is met and the manuscript is properly anonymized

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** Modern Language Association (MLA) / Cambridge University Press.
- **Portal:** **PMLA's ScholarOne** (`mc.manuscriptcentral.com/pmla`); submit a **Word file**.
- **Eligibility:** the author and **all coauthors must be MLA members**; the essay must be
  **unpublished** (in any language) and **not under consideration elsewhere**; a revised version of a
  previously submitted PMLA manuscript is **not** considered. The MLA also reserves the right to refuse
  a submission while you have another under review at PMLA, and to **desk-reject** one sent **within a
  year** of your previous submission.
- **Out of scope:** book reviews and new works of fiction.
- **Language:** manuscripts not in English need a detailed English summary (generally 1,000–1,500 words)
  and must be translated if recommended to the board; **translate every non-English quotation**.
- **Preprints:** the journal allows preprints anywhere at any time, and an institutional-repository
  deposit is not prior publication — but a public copy can weaken your anonymity.
- **Review model:** **anonymous (blind)** — anonymize the manuscript; supply a separate cover sheet
  with your name, address, and the title.
  Each eligible article is **sent to at least two reviewers**; recommended articles go to the **PMLA
  Editorial Board, which meets periodically with the editor to make final decisions** (the **Advisory
  Committee reports on articles** submitted). Until a final decision, the **author's name is not made
  known to readers, board members, or the editor**, and any reader/board member/editor with a possible
  conflict **recuses** themselves.
- **Venues:** regular article (6,000–9,000 words) is the only one you submit as a finished essay on
  spec. The rest start with a **proposal to the Editorial Board**:
  - **Theories and Methodologies / The Changing Profession** — a **coordinator proposes a cluster** of
    typically **6–10 essays**; a single essay cannot be submitted alone. The proposal (2–3-page
    description and rationale, contributor list, **abstracts of at most 100 words each**) is **emailed**
    to pmlasubmissions@mla.org; the pages give an annual **15 October** deadline (check the current
    year's). Each contribution is at most **3,500 words** (incl. discursive endnotes, excl. translations
    and works cited).
  - **Criticism in Translation / Little-Known Documents** — a member's proposal through **ScholarOne**:
    copy of the original, extended English summary, introductory statement as a Word file (**about 2,500
    words** on the MLA page, about 1,000 on Cambridge's page — ask which applies), copyright
    status, and a 1,000-word translation sample. The text itself stays within 9,000 words.
- **Word count:** **6,000–9,000 words** for articles; **includes discursive notes**; **excludes** the
  list of works cited and translations.
- **Fee / open access:** Cambridge states there are **no fees or charges** for publishing in PMLA; the only
  cost is MLA membership. Its open-access page for PMLA describes green OA and preprints and sets out no
  gold OA option, and PMLA is not on Cambridge's 2027 APC price list (read 2026-12-27).
- **Decision rate / timeline:** the MLA says **about twenty percent** of articles are recommended to the
  editorial board (not an acceptance rate); no time-to-decision is stated.
- **Style:** **MLA style** per the most recent **MLA Handbook** (in-text + Works Cited).
- **AI disclosure:** fully **cite in the manuscript, at submission, all content created by an AI tool**
  (text, images, data, or other). The MLA policy also asks authors to indicate **how** AI was used and
  offers a template "AI Use Statement"; Cambridge exempts basic spelling checks and minor formatting. AI
  tools cannot be authors.
- **Competing interests:** Cambridge requires a declaration covering all authors on the **title page**
  ("Competing interests: The author(s) declare none" if so). For PMLA's anonymous review, put it with
  the **cover sheet**, not in the anonymized essay.
- **Third-party material:** written permission, print and electronic, for quotations beyond fair use,
  illustrations, and other graphics.
- **Abstract:** none requested for regular articles; abstracts (≤ 100 words) belong to special-feature
  proposals.

## Preflight checklist

### Venue & length
- [ ] Venue chosen; word range met (article 6,000–9,000; accepted special-feature contribution ≤ 3,500)
- [ ] Count includes discursive notes; excludes Works Cited and translations
- [ ] If proposing a special feature: cluster description, contributor list, abstracts ≤ 100 words each, current deadline checked

### Anonymity (blind review)
- [ ] No author name in the manuscript text or notes; acknowledgments removed
- [ ] References to your own prior work are in the **third person**, not first
- [ ] Identifying **file metadata stripped**; separate **cover sheet** (name, address, title) prepared
- [ ] **Competing-interests declaration** included with the cover sheet, not in the essay

### Eligibility & format
- [ ] Author and all coauthors are **current MLA members**
- [ ] Essay is unpublished and not under review elsewhere; not a resubmitted prior PMLA manuscript
- [ ] No other submission of yours under review at PMLA, and none sent there within the past year
- [ ] AI use (if any) fully cited and described in the manuscript at submission
- [ ] MLA style per the current MLA Handbook; in-text ↔ Works Cited consistent (see `pmla-citation-and-style`)
- [ ] Quotations exact; every non-English quotation translated; submitted as a Word file per ScholarOne

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue pmla-skills   # from a clone of the AJS repository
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

- Leaving author name, acknowledgments, or first-person self-references in the manuscript (breaks anonymity)
- Submitting without MLA membership for every author
- Sending a stand-alone essay to a special feature (these are proposed as clusters by a coordinator)
- Resubmitting a previously declined PMLA manuscript as a "revision"
- Using a non-MLA citation style

## Output format

```
【Venue】article / Theories & Methodologies / Changing Profession / Translation / Little-known Documents (range met? Y/N)
【Eligibility】all authors MLA members? unpublished? not under review elsewhere? [Y/N]
【Anonymized】no name/first-person self-ref; metadata clean; cover sheet ready? [Y/N]
【Word count】6,000–9,000 (notes counted; Works Cited/translations not)?
【MLA style + AI disclosure】[Y/N]
【Competing interests】declared with the cover sheet? [Y/N]
【Next】await decision → pmla-revision-and-response if asked to revise
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — ScholarOne portal, MLA-style and anonymization tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official PMLA URLs behind every fact in this pack
