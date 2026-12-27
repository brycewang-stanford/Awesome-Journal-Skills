---
name: pldi-submission
description: Use when auditing a PLDI submission for HotCRP readiness — the single annual November deadline, the 20-pages-of-text-excluding-bibliography cap in single-column acmsmall format, double-blind hygiene across tool names and repositories, the Data-Availability Statement, AI Use section and Reserve Reviewer rules, and summary-rejection triggers before the cutoff.
---

# PLDI Submission

Run this audit before the upload, not after. The numbers below were read from the
PLDI 2027 Call for Papers on 2026-12-27 (see `resources/official-source-map.md`); they
describe one cycle and must be rechecked against the live CFP for the cycle you are
entering. The PLDI 2027 deadline has passed and no PLDI 2028 call existed at that date.

## The 2027-cycle mechanics

- **One deadline a year, no abstract deadline.** PLDI 2027 papers were due Thursday,
  November 12, 2026, 11:59 PM AoE. A missed November costs twelve months.
- **HotCRP, not OpenReview.** Submission ran at `pldi2027.hotcrp.com` — profile,
  conflicts, and topic areas live there, and each edition gets a fresh instance.
- **Page budget: at most 20 pages of *text*, including any AI Use section** but
  excluding the Data-Availability Statement, references, and supplementary material
  (appendices), in the
  single-column ACM `acmsmall` layout (10 pt font, 12 pt line spacing, text block
  5.478 in x 7.884 in), the format PACMPL publishes in. Build with
  `sample-acmsmall-conf.tex` from the acmart package; the call recommends
  `\documentclass[acmsmall,screen,review,anonymous,nonacm]{acmart}`.
- **Summary rejection is the stated penalty** for a different format — smaller
  fonts, a larger text block, squeezed spacing. The chairs do not negotiate
  margins.
- **Double-blind**, and PLDI has used it for years: reviewers must not learn who
  you are from the PDF or anything it links to.

Four requirements were **new in 2027** and are easy to miss:

- **Data-Availability Statement** — a section with that title right before the references,
  in the *initial* submission: does an artifact exist, what are its limits, will it go to
  artifact evaluation, and (ideally) an anonymized link. If there is no artifact, say why.
- **AI Use** — if AI tools helped create code, proofs, data, tests, or other research
  artifacts, a clearly identifiable "AI Use" section or paragraph in the main text naming
  the tools and their role. Writing assistance alone need not be disclosed. References to
  non-existent work are grounds for desk rejection.
- **Mechanized proofs** — if they are a main contribution, upload the anonymized scripts
  with the paper; proofs missing at submission cannot be produced at author response.
- **Reserve Reviewer** — unless exempt, one senior author per paper must be named on the
  form and registered on TPMS, or the paper risks desk rejection.

## Where PL papers leak identity

Compiler and tool papers leak differently from ML papers. The usual culprits: a
tool name already public on GitHub under your lab, benchmark harness URLs,
`\author` metadata inside the PDF, grant numbers in acknowledgements, and commit
histories inside supplementary archives.

```bash
pdfinfo paper.pdf | grep -Ei 'author|creator'
pdftotext paper.pdf - | grep -niE 'github\.com/[^ ]+|gitlab|acknowledg|grant no' | head
unzip -l supplement.zip | grep -Ei '\.git/|/home/|/Users/' | head
```

Cite your own prior work in the third person. The PLDI double-blind FAQ settles the tool-name
question: if naming the system essentially reveals you or your institution, use a different
name and say that it was changed for double-blind review; a widely used system with many
contributors (LLVM, HotSpot) keeps its name. For a public repository, cite the code but replace
the URL with "link to repository removed for double-blind review". Doubtful cases go to the
Associate Editor before the deadline.

## Summary-rejection and triage table

| Trigger | Consequence at PLDI | Recoverable? |
|---|---|---|
| Modified format (font, text block, spacing) | Summary rejection, stated in the CFP | No, after the deadline |
| Over the text-page cap | Summary rejection risk | No |
| Author identity visible in PDF or links | Desk-level double-blind violation | No |
| Same work under review elsewhere | Dual-submission violation under SIGPLAN/ACM policy | No |
| Evaluation missing baselines or variance | Survives triage, dies in review | Only before submission |
| No Data-Availability Statement | Missing a section the 2027 call asks every submission to carry | No |
| No reserve reviewer named (and not exempt) | "Failure to comply may result in desk-rejection" | No |
| Artifact unplanned | No submission penalty, but AE starts right after acceptance | Yes, but plan now |

## Final week, in order

1. Freeze the claim list; every abstract sentence must have a section that proves it.
2. Rebuild the PDF from a clean tree with the unmodified `acmsmall` class and
   recount text pages against the current cap.
3. Run the leak scan above on the PDF and every supplementary archive.
4. Verify HotCRP conflicts and topics; a stale conflict list misroutes reviewers.
5. Check the CFP's dual-submission and republication wording against anything you
   have on arXiv or under review elsewhere.
6. Submit a day early. HotCRP deadlines are hard cutoffs.

## What this cycle did not settle (recheck each cycle)

The call states no abstract length limit, and no PLDI 2028 date, limit, or policy was
published on 2026-12-28 — read the live CFP rather than carrying the 2027 rules forward.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue pldi-skills   # from a clone of the AJS repository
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
[PLDI readiness] Ready / Needs fixes / Not ready
[Format] acmsmall unmodified? text pages vs cap?
[Anonymity] PDF metadata / links / tool name / supplement
[Policy] dual submission / arXiv posture / reserve reviewer
[Statements] Data-Availability Statement present? AI Use section needed / present?
[Fix order] <ordered list before the November deadline>
```
