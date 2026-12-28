---
name: smr-submission
description: Use when running the final Sociological Methods & Research (SMR) pre-submission check for ScholarOne — double-anonymization, separate title page, ASA style, required cover letter, ≤150-word abstract without parenthetical citations, anonymized code and materials, availability and preregistration statements, AI disclosure, and file formats. Preflights the submission; does not draft the science.
---

# SMR Submission

Use this immediately before submitting through ScholarOne Manuscripts. Reverify every volatile item on
the live SAGE author page first; portals and policies change.

## Preflight

- Confirm submission goes through **ScholarOne Manuscripts** for SMR; create/log in to the Author
  Center and start a new submission (检索于 2026-12-27；以官网为准).
- **Cover letter (required).** Address it to the editor-in-chief; a submission without one is returned. In
  this order: a statement that all authors approve the manuscript and that it is neither published nor
  under consideration elsewhere; optionally, why it suits SMR; and **six possible reviewers** with
  affiliations and emails (no mentors, students, coauthors, recent collaborators, or colleagues).
- Prepare a **separate title page** and an **anonymized main document** — SMR uses **double-anonymized**
  review, so the main file must carry no author-identifying content.
- Accepted file formats are **Word, LaTeX, or PDF** (检索于 2026-12-27；以官网为准): double-spaced, readable type
  (e.g., 12 point), 1¼-inch margins, **footnotes rather than endnotes**, tables and figures placed in the
  text near their first citation. Title: 20 words at most.
- Citations and references in **ASA** style; dataset references in **DataCite** style.
- **Abstract ≤150 words with no parenthetical citations.** SMR rejects both "(Smith et al. 2015)" and
  "Smith et al. (2015) found…"; "In their 2015 article, Smith et al. found…" is its acceptable example.
- **Provide anonymized code and materials with the submission** (data optional at this stage), by
  anonymous repository link, Anonymous GitHub, or .pdf/.txt/.docx supplementary files.
- **Back matter, before the References, in this order and anonymized:** preregistration statement
  (required in every manuscript); code, materials, and data **availability statement** (required);
  institutional review and consent (human-participant studies); acknowledgements (required when
  third-party writing or editing help was used); declaration of conflicting interests (required);
  **generative-AI declaration** if AI tools were used — if not, none is needed; for substantive uses
  (literature synthesis, translation, code, analysis, figures) SAGE's publisher-wide policy also wants the
  disclosure on the title page. The funding statement
  joins the back matter at conditional acceptance; at submission, enter funding in ScholarOne.
- **Randomized trials** (field, lab, or survey experiments): SMR announced that manuscripts newly submitted
  from July 2026 must be preregistered.
- **Fees**: there is **no fee to publish** under the standard subscription route, and the instructions mention no
  submission fee; open access is
  optional and paid via **Sage Choice** (**US$3,900 plus taxes** as of February 18, 2025 — confirm the
  current charge on the live page before quoting).
- **No word limit**: SMR "does not have target numbers for word count, tables, or figures", but says typical
  articles run around 10,000 words with up to six figures/tables; the rest goes in the online supplement.
- If submitting a **revision**, respond to each reviewer comment by **copying the comment verbatim and
  replying beneath it**, keep author information out of that document, and upload both a tracked-changes and
  a clean version of the manuscript.
- Confirm the **methods-paper completeness**: contribution + derived properties + simulation +
  empirical illustration + released software.

## Final-hour order

1. **Venue facts**: reopen `resources/official-source-map.md` and verify portal, review model, abstract
   limit, citation style, data policy, AI policy, and any fee against live SAGE pages.
2. **Anonymization**: scan the main document, exhibits, code, and PDF metadata for author identity;
   move all identity to the separate title page.
3. **Conformance**: abstract word count and parenthetical-citation check; ASA reference pass; file
   format; figure/table format.
4. **Scientific gate**: read the introduction only — it must state the method contribution, the
   problem it solves, and the evidence types without relying on later sections.
5. **Reproducibility gate**: confirm the availability statement and that the (anonymized) code/scripts
   reproduce the main exhibits.
6. **Administrative gate**: cover letter with six reviewers, ScholarOne metadata (ORCID self-link, table
   and figure counts, preprint DOI), conflict-of-interest declaration, preregistration statement.

## Worked preflight: a missing-data estimator vignette

Illustrative run on a hypothetical new IPW-plus-imputation estimator paper:

1. Venue facts reopened: review model (double-anonymized), abstract rule, and availability policy
   reverified on live SAGE pages; one wording change noted in the source map.
2. Anonymization: the main PDF's metadata still carried the author name and the code README said
   "developed at [University]." Both stripped; identity moved to the title page.
3. Conformance: abstract is 168 words and contains "(Rubin 1987)" — cut to 147 words and rewritten as
   "In his 1987 book, Rubin showed…" ("Rubin (1987)" would also break SMR's rule). ASA reference pass fixes three hand-formatted entries.
4. Scientific gate: the introduction names the incumbent (complete-case / single MI), its failure
   regime (informative missingness), the contribution, and that proofs + simulation + an illustration
   on public survey data support it.
5. Reproducibility gate: the anonymized repository's master script reproduces the grid in a smoke-test
   run; availability statement points to the blinded archive, with the public DOI to be revealed at
   acceptance.
6. Administrative gate: cover letter with six reviewers uploaded; ORCID self-linked; COI and
   preregistration statements ("not preregistered; analyses are illustrative") in the back matter.

Result after fixes: 147-word abstract with no parenthetical citations, fully anonymized files, availability statement
present — submit.

## ScholarOne slip list

- Author identity left in the main document, exhibits, code, or PDF metadata under double-anonymized
  review.
- Abstract over 150 words or containing parenthetical citations, including the "Smith (2015)" form.
- No cover letter, or a cover letter without the six suggested reviewers.
- Preregistration statement missing because "nothing was preregistered" — SMR wants that said.
- Code or materials withheld at submission, or shared through an identifying GitHub/CRAN/personal link.
- References not in ASA style; dataset references not in DataCite style.
- Availability statement missing, vague ("available on request"), or deferred to acceptance.
- AI-use undisclosed where generative tools were used.
- Revision response that paraphrases rather than copies each reviewer comment verbatim before replying.
- ScholarOne metadata (keywords, ORCID, COI, funding) inconsistent with the manuscript.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue sociological-methods-and-research-skills   # from a clone of the AJS repository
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

## Output format

```text
[Submission readiness] Ready / Needs fixes / Not ready
[Anonymization] clean / identity found where
[Format checks] <abstract words/parenthetical cites/ASA/file format>
[Reproducibility] availability statement + code reproduce exhibits? yes/no
[Administrative] <cover letter + six reviewers / ScholarOne metadata / ORCID / COI / preregistration statement / AI disclosure>
[Blocking fix] <one issue to resolve first>
```
