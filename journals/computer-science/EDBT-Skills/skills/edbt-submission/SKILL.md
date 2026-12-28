---
name: edbt-submission
description: Use when auditing an EDBT research-track submission for Microsoft CMT readiness, covering the cycle choice, the paper shape (Regular / short / Experiments-&-Analysis / Vision), the host A4 LaTeX template and per-shape page budget, the 12-month resubmission ban, the required Artifacts section, and desk-reject triage before the cycle deadline.
---

# EDBT Submission

Run this audit before uploading to **Microsoft CMT** for an EDBT cycle. EDBT is the European
database-systems flagship; its papers are published **open access on OpenProceedings.org** under a
**CC-BY-NC-ND** license, and it runs a **multiple-cycle rolling model** rather than one annual
deadline. Every number below was read directly from the EDBT 2027 (Lille) research call on
2026-12-27 (see `resources/official-source-map.md`); treat them as a one-edition snapshot and
reopen the live call first.

## Pick the cycle and the paper shape first

Two decisions precede the audit, and both change the checklist:

- **Which cycle?** EDBT runs three submission/publication cycles a year (since 2022), and the
  2027 call presents papers accepted in all three at the same conference. Choose the cycle your evidence is actually ready for — a rushed submission into an early
  cycle wastes a *revise* opportunity you could have earned with two more weeks of measurement.
  (EDBT 2027 cycle deadlines were 4 Feb, 10 Jun and 7 Oct 2026; all have passed, and no EDBT 2028
  call was published as of 2026-12-27.)
- **Which shape?** EDBT distinguishes **Regular** research papers, **Experiments & Analysis** papers
  (where the benchmarking/repeatability study *is* the contribution), **short** research papers, and
  **Vision** papers. The last three need a title prefix: "[EA&B]", "[Short Paper]", "[Vision
  Paper]". The shape sets the page budget and what reviewers weigh — do not submit an Experiments & Analysis
  paper as a Regular one or vice versa.

## Format and page budget

- **Host LaTeX template**, unmodified. The EDBT 2027 template is new: an **A4** adaptation of ACM
  `sigconf` with its own `edbt-macros.tex`. Use the file linked in the call, not a stock US-letter
  `acmart` file or `IEEEtran` carried over from another venue.
- **Page budget (EDBT 2027):** **Regular** and **Experiments & Analysis** papers are **≤12 pages**;
  **short** and **Vision** papers are **≤6 pages**. Extra pages are unlimited **for references
  only**; figures, tables, and all appendices count. The required **Artifacts** section does not.
- One PDF; wrong length, file type, or formatting is desk-rejected.
- Margins, font size, and spacing are fixed by the template; editorial compression, not template
  tampering, is how you recover space.

## The resubmission-ban check (EDBT-specific)

EDBT enforces a **12-month resubmission ban**: work rejected or withdrawn from an EDBT track cannot
be resubmitted to any EDBT track **in the same paper format** for 12 months. Before you submit:

- Confirm this exact work has not been rejected/withdrawn from an EDBT track in the past year in the
  same format. A Regular paper reworked as a Vision paper is a different format — but do not guess
  the boundary; check the current wording.
- The EDBT 2027 call words it by round: a paper rejected in any round cannot return in the two
  subsequent rounds, so a round 2 rejection may come back only in round 2 of the next year.
  That wording has no same-format exception, so do not count on a format change to shorten the wait.
- Each author may be on at most three submissions per cycle.
- This is not a dual-submission rule (that is separate); it is EDBT's own re-entry cooldown, a
  direct consequence of the rolling-cycle model, where nothing stops rapid re-tries otherwise.

## Blind policy and identity

- EDBT 2027 is **single-blind**: list author names and affiliations; reviewers stay anonymous. Do
  not anonymize the paper or the artifact.
- All authors register in CMT with an ORCID, and the CMT author list must be identical to the PDF.
  Wrong or incomplete author or conflict data risks immediate rejection.
- Titles and author lists are frozen after submission, except rare revision cases approved by the PC
  chairs.
- An artifact link must sit on a page **without access monitoring**, to protect the reviewers'
  anonymity. Still scrub stale paths and credentials from the package:

```bash
unzip -l artifact.zip | grep -Ei '\.git/|\.DS_Store|/home/|/Users/' | head
```

## Reproducibility at submission time

EDBT's community values inspectable, reproducible work, and the published record is open access:

- **Supplemental material is required** (EDBT 2027): upload one ZIP or give a link; if you cannot,
  document why during submission.
- **The paper must have a section named "Artifacts" right before the references**, explaining access
  and use, or why there are none. It is not counted against the page limit.
- Aim for a **runnable artifact**: what exists, the workloads and dataset versions, the
  hardware/cluster configuration, and where the package will live.
- For an **Experiments & Analysis** paper artifacts are mandatory — the repeatability of the
  measurements is the contribution, so the package and the paper must line up exactly.
- Pin dataset versions, query/workload provenance, and engine build/commit now; these cannot be
  reconstructed after the cycle closes.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Body over the per-shape page budget | Desk-reject-grade | Cut or move to the artifact; references do not absorb body text |
| Wrong template (stock US-letter `acmart` or `IEEEtran` instead of the host A4 file) | Desk-reject-grade | Recompile in the correct template |
| Paper shape mismatched to contribution | Mis-routed review | Re-declare Regular / short / Experiments-&-Analysis / Vision, with the right title prefix |
| Work under the 12-month EDBT ban in this format | Ineligible | Do not submit; wait out the cooldown; a format change helps only if the PC chairs confirm it (the 2027 round rule states no such exception) |
| CMT author list differs from the PDF, or conflicts incomplete | Immediate-rejection risk | Match names, order, ORCIDs and conflicts before the deadline |
| No "Artifacts" section or supplemental material | Required item missing (mandatory for Experiments & Analysis) | Add the section and a runnable package, or an explicit, justified exception |
| Same work under review elsewhere | Dual-submission exposure | Withdraw one venue; verify the concurrent-submission wording |

## Final-week order of operations

1. Freeze the body early; the argument and the measurements cannot churn late.
2. Confirm the cycle, the paper shape, and the resubmission-ban status against the live call.
3. Build the artifact and pin every workload, dataset version, and hardware detail.
4. Compile clean in the host/OpenProceedings template; check the per-shape page budget.
5. Fill every CMT field — subject areas that match your evidence, conflicts for every coauthor's
   institution and recent collaborators — a day early; late conflicts are the classic midnight
   failure.
6. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- The number of cycles and the exact per-cycle deadline, author-feedback, and revision dates.
- The page budget, template revision, and title prefix per paper shape.
- The review mode, the Artifacts requirement, and the AI rule. For 2027: generative AI cannot be an
  author, and content it created must be fully disclosed in the paper (basic language tools exempt).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue edbt-skills   # from a clone of the AJS repository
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
[EDBT submission status] ready / blocked / needs work
[Cycle + shape] cycle N (<deadline>) / Regular | short | Experiments-&-Analysis | Vision
[Eligibility] resubmission-ban clear? yes/no
[Format] pages used (body), template compliance, per-shape budget met?
[Identity] single-blind: names + affiliations present, CMT list identical to PDF?
[Artifacts] "Artifacts" section before references? supplement uploaded? provenance pinned?
[Fix queue] <ordered, with owners and dates before the cycle deadline>
```
