---
name: fse-submission
description: Use when auditing an ESEC/FSE research-track submission for HotCRP readiness, covering any paper-registration step, the ACM Primary Article Template page budget, double-anonymous "heavy" anonymity, the open-science Data Availability statement, PACMSE publication, and desk-reject triage before the AoE cutoff.
---

# FSE Submission

Run this audit before uploading to the FSE HotCRP site. FSE research papers are published as
**journal articles in PACMSE** (Proceedings of the ACM on Software Engineering), so the
submission is judged like a journal manuscript that also earns a conference slot. Every number
below was re-read from the FSE 2027 research-papers call on 2026-11-24 by direct fetch of the
`conf.researchr.org` URL (see `resources/official-source-map.md`); treat them as a one-cycle
snapshot and reopen the live call first.

## Registration and submission deadlines

FSE 2026 separated **paper registration** from **paper submission**, both AoE; FSE 2027 lists only
the paper deadline:

- **Registration** locks in title, abstract, authors, and conflicts a week early (FSE 2026:
  4 September 2025). Where the step is mandatory, missing it means no submission.
- **Submission** uploads the anonymized PDF (FSE 2026: 11 September 2025). FSE 2027's single
  research deadline was 2 October 2026, extended to 3 October 2026 AoE after a HotCRP outage; its
  dates page lists only the full-paper deadline, so check whether a separate registration step
  exists in the cycle you target.

Register with the *real* title and abstract, not a placeholder — the abstract drives reviewer
bidding, and a registered abstract that diverges from the final paper quietly worsens your PC
match.

## Format and page budget

- **ACM Primary Article Template**, unmodified, in the single-column review format:
  `\documentclass[acmsmall,screen,review,anonymous]{acmart}`, numeric or author-year citations.
  Non-compliant papers are desk-rejected. This is the ACM path, not IEEE — do not carry an
  IEEEtran habit over from a sibling venue.
- **Page budget (verify per cycle):** FSE 2027 posts **≤18 pages** for all text and figures plus
  **4 pages** for references only (a major revision gets 20 + 4). The required **Data
  Availability** section after the Conclusion does not count. There is no separate unlimited
  appendix; anything reviewers must read to judge the paper lives inside the budget.
- **Generative AI:** under the ACM authorship policy, AI used in the research must be described in
  the methods section; writing assistance need not be disclosed. Fabricated or unverifiable
  references are desk-rejected; hidden prompt-injection text is prohibited.
- Margins, font size, and spacing are fixed by the template; editorial compression, not template
  tampering, is how you recover space.

## Double-anonymous "heavy" sweep

FSE runs **heavy** double-anonymous review: anonymity is preserved through *all* reviewing and
discussion, and even a later Major Revision response letter must stay anonymous. Because SE papers
lean on tools, repositories, and mined data, the leak surface is wide:

```bash
# Mechanical pass on the submission PDF and any anonymized artifact archive
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|gitlab|zenodo\.org/record|acknowledg|grant' | head
unzip -l artifact.zip | grep -Ei '\.git/|\.DS_Store|/home/|/Users/' | head
grep -rni 'university\|@[a-z0-9.]*\.edu\|our (tool|group|lab)' artifact/ --include='*.md' | head
```

The SE-specific leaks: a tool named after your lab, a screenshot showing a username, a data-
availability link pointing at a personal GitHub, commit metadata inside a zipped repository, and
issue-tracker URLs in the evaluation. Re-host artifacts behind an anonymizing service *before*
upload. Preprints are allowed, but an arXiv version must not say it was submitted to FSE 2027, and
the FSE 2027 How to Submit page recommends posting only after the notification.

## Open science at submission time

FSE expects sharing by default under an open-science policy. Concretely for the submission:

- Provide an **anonymized** artifact link or upload anonymized material, and add a **Data
  Availability** statement describing what exists and where it will live after acceptance.
- If you genuinely cannot share (industrial confidentiality, human-subjects limits), say so and
  why — the call requires the statement, and reviewers will notice a missing one.
- Cache LLM outputs and pin mining provenance now; these cannot be reconstructed at review time.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Main text over the page budget | Desk-reject-grade | Cut or move to the artifact; reference pages do not absorb body text |
| Template altered (margins, shrunk font) | Named desk-reject ground | Recompile clean, recover space editorially |
| Identity leak in PDF, artifact, or tool name | Anonymity violation | Re-anonymize and re-host; scrub PDF metadata |
| Abstract/paper not registered by the earlier date (cycles that have one) | No submission slot exists | Nothing fixes this post-AoE — calendar it now |
| No availability statement, no artifact | Breaks the open-science policy | Add the statement + an anonymized package |
| Same study under review elsewhere | Dual-submission exposure | Withdraw one venue; verify the current concurrent-submission wording |

## Final-week order of operations

1. Freeze the body early; references can churn, the argument cannot.
2. Register title/abstract/authors/conflicts well before the first cutoff.
3. Build the anonymized artifact and place its link and Data Availability statement in the paper.
4. Run the mechanical anonymity checks on the *final* PDF and the *final* archive, not drafts.
5. Fill every HotCRP field — topics that match your evidence, conflicts for every coauthor's
   institution and recent collaborators — a day early; late conflicts are the classic midnight
   failure.
6. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- Whether the year runs one deadline or two (FSE 2024 used two; 2025-2027 post one).
- The page budget and which ACM template revision is required.
- Supplementary handling, artifact-track timing, dual-submission wording, and any AI-disclosure
  rule — all cycle-volatile; none should be assumed stable.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue fse-skills   # from a clone of the AJS repository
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
[FSE submission status] ready / blocked / needs work
[Registration] title/abstract/authors/conflicts locked by the earlier deadline, if any? yes/no
[Format] pages used (body/refs), ACM template compliance
[Anonymity] clean / leaks: <where>
[Open science] artifact link present? Data Availability statement present?
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
