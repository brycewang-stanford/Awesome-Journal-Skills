---
name: apsr-submission
description: Use when running the final pre-submission preflight for the American Political Science Review (APSR) via Editorial Manager — track selection, double-anonymous preparation, word/abstract caps, APSA-style formatting, ORCID, and declarations. Final checks; it does not draft content.
---

# Submission Preflight (apsr-submission)

The last check before pressing submit on **Editorial Manager**. APSR is **double-anonymous**, so the
single most common avoidable failure is an under-anonymized manuscript. Verify volatile specifics on
the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata Editorial Manager expects
- Confirming the chosen track's caps are met and the manuscript is properly anonymized

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** American Political Science Association (APSA) / Cambridge University Press.
- **Portal:** **Editorial Manager** (`editorialmanager.com/apsr`).
- **Review model:** **double-anonymous** — anonymize the manuscript file; author details go in Editorial Manager
  (the official pages ask for an anonymous file and mention no separate title page).
- **Tracks:** Regular Article — listed as "Research Articles" on the Cambridge page — (most expected < 11,000 words; APSR states no strict limit), Research Note (< 7,000 words — see 需复核 on the exact
  cap), Replications and Reappraisals, Syntheses, Registered Reports.
- **Abstract:** **≤ 150 words.**
- **Word count:** put it on the **front page**; counts **include tables, figures, and printed
  footnotes**, **exclude** the reference list and online appendices.
- **Style:** references in the **Chicago Manual of Style 17th ed. author-date** system with authors'
  full first and last names (Cambridge "Preparing your materials", re-verified 2026-11-24); the
  submission page also points to the APSA Style Manual. Initial submissions need not meet APSR's
  stylistic requirements, but **every reference must be real** — references are checked before review
  and a cited work that cannot be found means desk rejection with no resubmission.
- **Cover letter:** discouraged — use the Comments field only for issues not handled in the manuscript.
- **Author Questionnaire:** affirm human-participants ethics (discussed in text/appendix), APSA
  human-subjects principles, conflicts of interest, **funders**, and the commitment to post data and
  code on the APSR Dataverse (or a justification in the text/appendix).
- **AI use:** declare generative or analytic AI use (acknowledgments/footnote, methods, or figure
  captions) with tool, version, dates and description; minimal spelling/grammar use is exempt.
- **ORCID:** required for the **corresponding author** (submissions after 1 Jan 2019).
- **Fee:** no submission fee and no APSA-membership requirement (verified 2026-06-22). Hybrid Cambridge journal; post-acceptance Gold OA APC is optional — Cambridge 2026 standard **£2,610 / US $3,655** plus tax (re-verify the current rate before submission).

## Anonymization deep-audit (the failure that actually happens)

Under double-anonymous review the manuscript file itself must not identify you. Beyond deleting the
byline, sweep these known leak points:

- **Self-citations.** Keep the citations (omitting them distorts the literature) but voice them in
  the third person: *"as we demonstrated (Author 2021)"* → *"as Author (2021) demonstrates."* Avoid
  a wall of "Anonymized (2021)" placeholders — a cluster of redactions identifies you almost as
  reliably as a name.
- **Acknowledgments, grant numbers, IRB protocol numbers** — take out of the manuscript file (funders
  are declared in the Author Questionnaire); an IRB number is traceable to an institution.
- **File metadata** — author fields, tracked-changes and comment names, PDF creator strings. Strip
  in the source *and* re-check the compiled PDF.
- **Links** — replication or preregistration URLs on a named account; use anonymized views until
  acceptance.
- **Prose tells** — "our earlier fieldwork," a dataset only one team possesses, thanks to a named
  RA. Do one full read asking only: *could a reviewer in my subfield guess?*

## Computing the word count

Count the body **plus tables, figures, and printed footnotes** (captions and cell text included);
**exclude** the reference list and online appendix; print the number on the **front page**. Leave a
few hundred words of headroom — revisions grow papers, and an R&R should not burst the track's cap.

## Submission-day sequence

1. Freeze the manuscript; run the anonymization sweep above on the frozen file.
2. Compile the anonymized manuscript file, plus any supplementary appendices.
3. Log in to Editorial Manager under the corresponding author's **ORCID-linked** account; choose
   the track deliberately (caps and reviewer expectations differ by track).
4. Enter metadata — title, ≤150-word abstract, any keywords it asks for — matching the manuscript exactly.
5. Proof what the system builds for reviewer view **before approving**: metadata stripped, no
   author details, exhibits render.

## Preflight checklist

### Track & length
- [ ] Track chosen and its expected length met (Article < 11,000 / Note < 7,000)
- [ ] Word count on the front page (includes tables/figures/footnotes; excludes refs + appendix)
- [ ] Abstract ≤ 150 words, states question + approach + finding

### Anonymity (double-anonymous)
- [ ] No author names, affiliations, or acknowledgments in the manuscript
- [ ] No obvious self-references ("as we showed in…"); self-citations neutralized
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Anonymized pre-analysis plan / OSF link if preregistration is referenced
- [ ] Author names, affiliations and funders ready to enter in Editorial Manager, not in the file

### Format & metadata
- [ ] Chicago 17th author-date references, full first names; every cited work verifiable
- [ ] Corresponding-author **ORCID** ready
- [ ] Figures/tables self-contained, accessible (see `apsr-tables-figures`)

### Compliance & files
- [ ] Ethics / IRB / human-subjects compliance per APSA principles
- [ ] Original work; preprint status checked against Cambridge preprint policy
- [ ] Reproducibility package staged for the APSR Dataverse at conditional acceptance
      (see `apsr-transparency-and-data-policy`)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue apsr-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks anonymity)
- Abstract over 150 words; no word count on the front page
- Sending a long paper to the Research Note track
- Choosing Registered Reports after results exist
- Budgeting for a submission fee that is not charged (none as of 2026-06-22; only optional post-acceptance Gold OA APC)

## Output format

```
【Track】Article / Note / Replication / Synthesis / Registered Report (caps met? Y/N)
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Abstract】word count (≤150)
【Word count on front page】incl. tables/figures/footnotes? [Y/N]
【APSA style + ORCID】[Y/N]
【Repro package】staged for APSR Dataverse? [Y/N]
【Next】await decision → apsr-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official APSR URLs behind every fact in this pack
