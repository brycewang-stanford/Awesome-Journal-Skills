---
name: ecai-submission
description: Use when auditing an ECAI submission for readiness — the abstract-then-full-paper two-deadline flow, the tight 7-page body budget, double-blind anonymity, the edition-specific template (ECAI 2027 LaTeX template), the 5-paper and 3-lead-author submission limit, the reciprocal-reviewer nomination, the resubmission document, the ethics statement, and desk-reject triage before the AoE cutoff.
---

# ECAI Submission

Run this audit before uploading to the ECAI submission site. The live edition is **ECAI 2027**
(standalone; Athens, 2-7 October 2027). Every ECAI 2027 number below was read from its main-track
call and Important Dates page on 2026-12-27 (see `resources/official-source-map.md`); reopen
https://ecai2027.org/calls/main-track.html before acting.

**Do not carry over an earlier edition's rules.** ECAI 2024/2025 allowed 1 reference page, and
IJCAI-ECAI 2026 ran on IJCAI's template, dates, 8-paper cap and fee. ECAI 2027 has its own set.

## The two-deadline flow (ECAI 2027, 23:59 AoE)

- **Submission site opens:** 14 February 2027.
- **Abstract: 26 April 2027.** Registering a meaningful abstract and keywords is mandatory, and
  placeholders are not permitted. **The author list is final at this deadline:** nobody can be
  added or removed afterwards. Miss it and there is no paper to upload.
- **Full paper: 30 April 2027.** Four days later, not a week. The anonymized PDF goes in here.

An earlier version of the site listed the full paper on 14 April 2027; that date is superseded.

Register with the *real* title and abstract (plain text, normally around 100-300 words): abstracts
and keywords drive reviewer assignment, and only minor edits are expected after the deadline.

## Format and page budget (ECAI 2027)

- **Template:** the **ECAI 2027 LaTeX template** with its double-blind option. The call says it
  "will be published soon"; it was not out on 2026-12-27. Draft in an earlier `ecai.cls` if you
  must, but rebuild in the 2027 files. It is **not** `ijcai.sty`, ACM `acmart`, IEEE `IEEEtran` or
  LNCS.
- **Page budget:** at most **7 pages** of main text, plus up to **2 additional pages** holding
  references and, if needed, an ethics statement. Overlength papers may be rejected without review.
  Anything a reviewer must read to judge the paper lives in the 7-page body.
- **Ethics statement:** optional, in the body or on the reference pages.
- **ORCID** and a complete author profile are required; final details will be on the submission site.
- Do not modify style files, margins, font sizes or layout parameters.

## Reviewer nomination and resubmission document (ECAI 2027)

- **Reciprocal reviewer:** nominate one author with at least three papers in leading AI
  conferences or journals, if the paper has one. If that person's reviews are late or missing
  without an approved exception, **the paper may be desk rejected**, so choose someone available
  from May to July 2027.
- **Rejected elsewhere in the last 12 months?** A revised version of a paper rejected from a
  double-blind conference with archival proceedings must include one anonymised PDF: a 1-page cover
  letter on what changed, the previous reviews and meta-review, and the previous submission.
  Cover at most one previous conference, the most recent.
- **Concurrent submission** to another archival venue is barred from 30 April to 16 July 2027.

## Double-blind sweep

ECAI review is **double-blind**. Because AI papers lean on code, datasets, and named systems, the
leak surface is wide:

```bash
# Mechanical pass on the submission PDF and any anonymized supplement
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|gitlab|zenodo\.org/record|acknowledg|grant|funded by' | head
unzip -l supplement.zip | grep -Ei '\.git/|\.DS_Store|/home/|/Users/' | head
grep -rni 'university\|@[a-z0-9.]*\.edu\|our (system|group|lab)' supplement/ --include='*.md' | head
```

The AI-specific leaks: a method named after your group, a dataset or benchmark you are known for,
an acknowledgements/funding line left in, a repository owner in a supplement, and self-citations
phrased as "in our prior work [X]" instead of neutrally. Anonymize the supplement archive before
upload.

## Per-author cap and topics

- **Submission limit (ECAI 2027):** each person may be on at most **5** papers as co-author and at
  most **3** as lead author. Count every paper across your group before 26 April.
- **Topics/keywords:** select the areas that match your evidence so the paper routes to the right
  area chair and reviewer pool — the single largest lever you control before reviews.
- **Track choice:** a *deployed application* paper may belong in **PAIS 2027** (same deadlines, page
  budget and limits, but **single-blind**), and trustworthy or socially beneficial AI work may fit
  the special **Responsible AI track** — decide before the abstract deadline
  (`ecai-topic-selection`).

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Body over 7 pages | Desk-reject-grade | Cut or move to the supplement; the 2 extra pages hold only references and an ethics statement |
| Wrong template (`acmart`/`IEEEtran`/LNCS) or altered margins | Named desk-reject ground | Recompile in the edition's own template (ECAI 2027: the ECAI 2027 LaTeX template), recover space editorially |
| Identity leak in PDF, supplement, or method name | Anonymity violation | Re-anonymize and re-host; scrub PDF metadata |
| Abstract not registered by the earlier date | No submission slot exists | Nothing fixes this post-AoE — calendar it now |
| Author over the submission limit (5, or 3 as lead) | Breaks a stated policy | Prioritize and withdraw the weakest before the cutoff |
| Missing or extra coauthor found after 26 April 2027 | Author list is final | Nothing; settle authorship before the abstract deadline |
| Link that supplies extra material (project page, video, web appendix) | Not permitted during review | Put the content in the anonymized supplement (up to 50 MB) |
| Coauthor promoting the submission on social media | Stated desk-reject ground when meant to reveal its identity to reviewers | Hold publicity until the decision; a non-anonymous preprint itself is allowed |
| Same work under review elsewhere | Dual-submission violation | Withdraw one venue; check the current concurrent-submission wording |

## Final-week order of operations

1. Freeze the 7-page body early; references can churn, the argument cannot.
2. Register title/abstract/authors/topics before the abstract cutoff.
3. Build the anonymized supplement (proofs, extra tables, code) and reference it from the body.
4. Run the mechanical double-blind checks on the *final* PDF and the *final* archive.
5. Confirm the template and the exact page budget for THIS edition — ECAI 2027 is 7+2, on its own
   template.
6. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- Whether the edition is standalone (ECAI 2027) or joint with IJCAI (2026) — this flips template,
  publisher, and process.
- For ECAI 2027: the template files, submission-site address, publisher and ORCID details, all
  unpublished on 2026-12-27.
- All dates and AoE cutoffs; the submission limit; the ethics-statement and
  generative-AI policy wording.
- Supplementary-material rules and whether an appendix is allowed.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue ecai-skills   # from a clone of the AJS repository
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
[ECAI submission status] ready / blocked / needs work
[Edition] ECAI 2027 rules confirmed on the live call? date checked
[Abstract step] title/abstract/authors/topics locked by the earlier deadline? yes/no
[Format] pages used (body/refs), template compliance
[Anonymity] clean / leaks: <where>
[Caps & tracks] within 5 / 3-lead limit? correct track (main/Responsible AI/PAIS)?
[Duties] reciprocal reviewer named; resubmission PDF needed? yes/no
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
