---
name: mind-submission
description: Use when running the final pre-submission preflight for Mind via ScholarOne — preparation for triple-anonymous review, length proportionate to the point made (no formal limit since the 8,000-word cap was dropped), the abstract, line numbering, the one-article-per-12-months rule, file format, and the MIND house style. Final checks; it does not draft content.
---

# Submission Preflight (mind-submission)

The last check before submitting on **ScholarOne**. Mind is **triple-anonymous**, so the single most
common avoidable failure is a manuscript that is not properly prepared for anonymous review — the
editorial office checks this first and sends the paper back for changes. Verify volatile specifics on the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files / settings ScholarOne expects
- Confirming the length, abstract, line numbering, and anonymization are all in order

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** Mind Association / Oxford University Press.
- **Portal:** **ScholarOne** (`mc.manuscriptcentral.com/MIND`); submit in any
  common format such as **PDF or Word**. Mind recommends (does not require) a **single file with
  figures and tables embedded**; separate high-resolution figures and Word/LaTeX source are asked for
  only on acceptance. The submitting author needs an **ORCID iD** and picks one area of philosophy.
- **Review model:** **triple-anonymous** across all papers — author identity is not revealed to
  the Editors, Associate Editors, or reviewers, who in turn stay anonymous to the author. The
  editorial office checks anonymization and line numbering before an editor is assigned and may ask
  for changes. Never write to the Editors directly; use ScholarOne or the editorial office.
- **Scope / what they accept:** **quality is the sole criterion of publication, with no area, no
  style, and no school of philosophy excluded**. Open submission covers two types only: **Papers** and
  **Discussions** (short discussions of work previously published **in Mind**, not elsewhere).
- **Reviews and critical notices are commissioned only:** uninvited ones **will not be read**. If
  invited: reviews at most **4,000 words**, critical notices at most **6,000**, both counting front
  matter and references, and both in house style from the first version.
- **Volume / competitiveness:** roughly **900 submissions each year**; **most are desk-rejected
  without comments**, "even highly creditable" ones. The rest typically go to **two** specialist
  reviewers (reports asked for within 6 weeks; decision aimed for within four months). No acceptance
  rate is stated.
- **Length:** **no formal limit** (Mind dropped its 8,000-word cap). The journal still sets "a high
  premium on article length", thinks most published papers over 8,000 words would have been better
  shorter, and asks in review whether the length is **proportionate to the point being made**.
  Discussions: an upper limit of **4,000 words** "is a good guide".
- **Abstract:** **required with the initial submission** — it is what potential reviewers rely on when
  deciding whether to accept. **50–200 words** is the stated range for publication of Papers and
  Discussions; no separate, longer submission-abstract length is stated.
- **Submission limit:** **no more than one article may be submitted by any corresponding author
  during any twelve-month period**. Resubmissions must be declared; **uninvited resubmissions will not
  be read**, so do not resend a paper Mind has rejected. Current Editors, Associate Editors, and
  Reviews Editors may not submit.
- **Declarations:** conflicts of interest and funding sources (or their absence) go in the
  **submission system**, not in the anonymized manuscript. The **cover letter** must disclose related
  preprints, dissertations, and overlapping papers, with copies and how this one differs.
- **AI use:** disclose it (content or image generation, code, data processing, translation) in the
  **cover letter** and in the Methods or Acknowledgements section; AI tools cannot be authors. Initial
  submissions carry no acknowledgements, so at that stage the cover letter does the work.
- **Line numbering:** **required** for the review copy, running **continuously** through the document
  rather than restarting on each page (LaTeX `lineno`; Word line-numbering option). Do **not**
  double-space; use 1.15 or 1.5 line spacing.
- **Style:** any **consistent** citation format is fine at initial submission; the **MIND house style**
  applies to the **accepted** final version. At acceptance authors sign either the standard licence
  (exclusive licence to OUP, no charge, author keeps copyright) or an open-access one.
- **Fee:** the author guidelines **mention no submission fee**. Open access is **optional and charged**
  (CC BY-NC-ND; GBP 3,187 excluding tax on OUP's charges page, snapshot of 2026-05-18), and Read and Publish funding
  requires the corresponding author's qualifying institution to be their primary affiliation **at
  submission**.

## Triple-anonymous failure audit

Mind's anonymity rule is not a cosmetic check; the editorial office screens for it. Run a
failure audit with three passes:

1. **Text pass.** Search for first-person self-citations, acknowledgements, grant numbers, conference
   versions, appendix URLs, and phrases like "in my earlier paper." Cite your own work by name in the
   **third person**, exactly like anyone else's. Do **not** write "as I argued in ANONYMIZED": Mind
   calls that unacceptable because it lets readers infer who you are.
2. **File pass.** Strip document properties, PDF metadata, tracked-change names, embedded comment
   authors, and LaTeX build paths that reveal a username or institution.
3. **Argument pass.** Make sure anonymization did not make the paper evasive. Self-citations should
   remain intellectually honest, just not identity-revealing — and not excessive: Mind asks for further
   anonymization if you are cited **more often than any other author** or your publications exceed
   **25%** of the bibliography.

Record any unavoidable prior-work clue in a private submission note only if the portal requests it.

## Preflight checklist

### Type & length
- [ ] Content type chosen: Paper, or Discussion of work published in Mind (review / critical notice only if commissioned)
- [ ] Length proportionate to the point made; anything over ~8,000 words earns it (Discussion ≤ ~4,000)
- [ ] Abstract included, stating the contribution, within 50–200 words
- [ ] Subject is in scope — quality is the sole criterion; **no area, style, or school of philosophy is excluded**

### Anonymity (triple-anonymous)
- [ ] No author names, affiliations, acknowledgements, thanks, or funding information in the manuscript
- [ ] No "as I argued in…" and no "ANONYMIZED" placeholders; own work cited in the third person
- [ ] You are not the most-cited author, and your work is ≤ 25% of the bibliography
- [ ] Identifying **file metadata stripped** (document properties)

### Preparation & format
- [ ] **Continuous line numbering** on the document (LaTeX `lineno` / Word); not double-spaced
- [ ] PDF, Word, or similar; preferably one file with figures and tables embedded
- [ ] Consistent citation style (full MIND house-style conversion at acceptance — see `mind-citation-and-style`)
- [ ] Alt text under each figure legend in the manuscript file, preceded by "Alt text:"
- [ ] Conflicts of interest and funding (or none) ready to enter in ScholarOne; ORCID iD linked
- [ ] Cover letter discloses AI use and any related preprint, dissertation, or overlapping paper

### Eligibility & compliance
- [ ] Not in breach of the **one-article-per-12-months** corresponding-author rule
- [ ] Not a paper Mind has already rejected; an invited resubmission is declared as one
- [ ] Original, unpublished work, not under consideration elsewhere
- [ ] If open access is wanted: corresponding author's institution (Read and Publish) settled **before** submitting

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue mind-skills   # from a clone of the AJS repository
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

- Uploading a manuscript that reveals the author (triple-anonymous — the office checks before assigning an editor)
- Sending an uninvited book review, critical notice, or resubmission (none of these will be read)
- Omitting line numbers from the review copy
- A missing abstract, one outside 50–200 words, or an article well over 8,000 words whose point does not need it
- Submitting a second article within twelve months as the same corresponding author
- At acceptance, assuming a default reference export already matches the MIND house style

## Output format

```
【Type】Paper / Discussion (or commissioned review / critical notice) — length proportionate? [Y/N]
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Line numbering】present and continuous? [Y/N]
【Abstract】included; word count (50–200)
【12-month rule】clear? [Y/N]
【Format】single PDF/Word file + alt text ready? [Y/N]
【Declarations】COI + funding in system; AI use / related papers in cover letter? [Y/N]
【Next】await decision → mind-revision-and-response
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — ScholarOne, LaTeX `lineno`, anonymization, the MIND house style
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Mind URLs behind every fact in this pack
