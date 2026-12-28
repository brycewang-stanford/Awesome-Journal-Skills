---
name: popdevr-submission
description: Use when running the final pre-submission preflight for Population and Development Review (PDR, Wiley / Population Council) via Wiley Research Exchange — article-type selection, Free Format first-round submission, double-anonymized preparation, the data availability statement, ORCID, and confirmation that there are no author fees (no APC). Final checks; it does not draft content.
---

# Submission Preflight (popdevr-submission)

The last check before pressing submit on **Wiley Research Exchange**. PDR is **double-anonymized**, so the
most common avoidable failure is a manuscript that still identifies its authors. PDR uses **Free Format**
for the first round — strict formatting is deferred to revision — but the science, the anonymization, and
the statements must be in order. Verify volatile specifics on the Wiley author page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata Research Exchange expects
- Confirming the manuscript is anonymized and the right article type/length is chosen

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** **Population Council** (owner) / **Wiley** (publisher); quarterly; founded 1975.
- **Portal:** **Wiley Research Exchange**, https://authors.wiley.com/journal/PADR (linked from the author
  guidelines). The journal has left ScholarOne; an older Wiley instructions page still names it.
- **Review model:** **double-anonymized** — papers indicating authorship are not sent out; remove all identifying information about all co-authors; do
  not name yourself as author in the text or metadata.
- **Free Format (first round):** simplified submission — references may be in **any consistent style**,
  with journal formatting applied when a revision is invited and **Harvard style** once accepted.
- **Article types:** Research Article (typically ~8,000–10,000 words), Notes & Commentary (short),
  Data & Perspectives. Book reviews are committee-written or invited; Archives is not open to submissions.
- **Front matter:** an abstract is required. An older Wiley instructions page asks for **150 words** and a title
  within 70 characters; the current author guidelines state no limit (read 2026-12-28).
- **Fees:** **no author fees** — no submission fee and **no article-processing charge (APC)** under the
  standard model (open-access/Online Open options carry a separate optional Wiley APC, USD 3,190 in
  Wiley's December 2026 price list).
- **Title page (separate file):** author details plus the ethics and integrity statements: **data
  availability, funding, conflict of interest, ethics approval, patient consent, permissions**. Keep them out
  of the anonymized manuscript (see `popdevr-transparency-and-data`).
- **Cover letter:** include a confirmation of authorship. **ORCID** is on the journal's "you will need" list
  (Wiley's own compliance table only says "encouraged").
- **Preprints:** allowed at any time; link the preprint to the published article.
- **AI use:** disclose in Acknowledgments (drafting, editing, translation), Methods (research use) or figure
  captions (visuals).

## Preflight checklist

### Type & length
- [ ] Article type chosen and its length norm met (Article ~8,000–10,000 words; Note short)
- [ ] Abstract present (aim for 150 words) and keywords if the portal asks
- [ ] Exhibit set kept tight; extended material moved to supporting information

### Anonymity (double-anonymized)
- [ ] No author names, affiliations, or acknowledgments in the manuscript file
- [ ] No self-identifying references ("as we showed in…"); self-citations neutralized
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate (non-anonymous) title page prepared, carrying the statements listed above

### Format & metadata (Free Format first round)
- [ ] References in one **consistent** style (Harvard style once accepted)
- [ ] Figures/tables self-contained and accessible (see `popdevr-tables-figures`)
- [ ] ORCID provided for the submitting author

### Compliance & files
- [ ] **Data availability statement** drafted; materials staged for a FAIR repository
      (see `popdevr-transparency-and-data`)
- [ ] Funding / conflict-of-interest / ethics declarations complete
- [ ] Confirmed: **no submission fee or APC** under the standard model (note any Online Open choice)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue population-and-development-review-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks double-anonymized review)
- Sending a long paper to the Notes & Commentary track, or padding a Note to Article length
- Assuming a Wiley APC applies — under the standard model PDR has **no author fees** (verify)
- Skipping the data availability statement because "it's only needed at acceptance"
- Over-formatting the first round when Free Format is accepted (waste of effort; just keep it consistent)

## Compliance pre-screen: what the desk checks first (by article type)

PDR's editors/committee screen for fit and rigor before review; getting the basics right keeps the focus
on the science. Map your type to its norms (confirm current numbers on the Wiley author page):

| Item | Research Article | Notes & Commentary | Data & Perspectives |
|------|------------------|--------------------|---------------------|
| Length (norm) | ~8,000–10,000 words | short | focused on the data/indicator |
| Abstract | required (150 words on an older page) | required | required |
| Double-anonymized | required | required | required |
| Data availability statement | required | required | required (central) |
| ORCID (submitting author) | have one ready | have one ready | have one ready |

## Referee/editor pushback at the desk and the submission-side fix

- *"Self-identifying references compromise the double-anonymization."* -> Neutralize self-citations
  ("prior work [Author] showed" not "as we showed"), strip document-property metadata, split off a
  non-anonymous title page.
- *"This Note exceeds the short-form norm."* -> Trim to a focused Note or move it to the Research Article
  track; do not submit an over-length Note.
- *"The data availability statement is missing."* -> Stage the statement and FAIR-repository deposit now
  (see `popdevr-transparency-and-data`).
- *"Was this submitted through the right portal?"* -> Use Wiley Research Exchange; a ScholarOne link for PDR is
  out of date.

## Output format

```
【Type】Article / Note / Data & Perspectives (length norm met? Y/N)
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Abstract】present, near 150 words? [Y/N]
【Free Format】references consistent (Harvard once accepted)? [Y/N]
【Data statement + ORCID】drafted + repo staged + ORCID? [Y/N]
【Fees】confirmed no submission fee / APC under standard model? [Y/N]
【Next】await decision -> popdevr-rebuttal on R&R
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — the pre-submission self-check as a copyable list
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, FAIR repositories
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official PDR / Wiley URLs behind every fact in this pack
