---
name: colt-submission
description: Use when auditing a COLT (Conference on Learning Theory) submission for portal readiness (CMT in 2025-2026; 2027 not announced), the 12-page PMLR-format main body, single-PDF assembly with unlimited appendix, double-anonymous formatting, the AI usage section, the retroactive submission cap, the parallel-submission ban with its STOC 2027 exception, and the ordered final-week checks before the AoE deadline.
---

# COLT Submission

Run this audit before uploading a learning-theory paper to COLT. Every number below was
checked against the COLT 2027 Call for Papers on 2026-12-27; reopen the current CFP at
learningtheory.org before trusting any of it in a later cycle, because COLT republishes
its rules from scratch each year and edits them mid-cycle (the 2027 call was revised on
2026-12-22).

## What the COLT 2027 call requires

- Platform: not yet announced — the COLT 2027 call says "Submission instructions coming
  soon" (2026-12-27). COLT 2025 and 2026 used Microsoft CMT, not OpenReview; the 2027
  page keeps a past-tense CMT notice but links no portal. COLT has used other systems in the past, so never assume the portal —
  follow the link in the live CFP once it is posted.
- Deadline: January 29, 2027, Anywhere on Earth (the day ends 2027-01-30 11:59 UTC), for COLT 2027, the 40th edition (June
  28 to July 2, 2027, Tokyo). One deadline for the whole manuscript; neither the 2026
  nor the 2027 call has a separate abstract-registration step, unlike NeurIPS-style
  venues. Confirm each year.
- Length: main body at most 12 PMLR-formatted pages excluding references and special
  sections such as Ethics and AI statements, with no page limit on references and
  appendices, all submitted as one PDF.
- Anonymity: submissions must be suitable for double-anonymous review, refer to the
  authors' own prior work in the third person, and carry **no acknowledgments** (add
  them at camera-ready); the official LaTeX template's `anon` option suppresses author
  names.
- LLM use: authors may use LLMs for writing, mathematics and general research, are
  responsible for the quality of the submission, and are asked to declare **any** use in an
  "AI usage" section (contents below). This is new for COLT 2027; COLT 2026 only encouraged
  mentioning unusual model contributions.
- Submission cap: if submissions exceed reviewing capacity, which the chairs expect, a
  per-author cap is imposed **after** the deadline and surplus papers are removed blindly
  at random. The value is not fixed; the chairs expect it to fall between 3 and 5.
- Quality bar: every submission must motivate the problem, contextualise the contribution
  against neighbouring work, and explain the insights gained; reviewers are told to place
  high emphasis on exposition (see `colt-writing-style`).
- Attendance: at least one author of each accepted paper must attend in person.
- Scope: theoretical aspects of machine learning at the intersection of computer
  science, statistics, and applied mathematics, explicitly including theory that
  explains empirical phenomena.

## The AI usage section (COLT 2027)

Write it once the proofs are final, keep it anonymous, and cover what the call asks for:

- whether a model was used for problem finding, for writing support, or both;
- whether it supplied an interesting idea or an imaginative proof, and which one;
- which model was used, and a summary of how it was prompted.

AI statements do not count toward the 12 pages, and the call says acceptance decisions will
not be based on the extent of LLM usage. It does not say whether a paper written without any
LLM needs the section (read 2026-12-27); a one-line "no LLM was used" statement costs nothing.

## Counting papers against the cap

The guarantee is conditional: if the cap is c and you **and every coauthor** submitted at
most c papers, all your papers are reviewed. One prolific coauthor can therefore put the
paper at risk of random removal.

- Ask each coauthor for their total COLT 2027 submission count before the deadline.
- At 3 papers or fewer each, you are inside the chairs' current estimate; at 4 or 5 you
  depend on where the cap lands; above 5 expect removals if a cap is
  imposed. None of this is a hard
  guarantee, so re-read the call for an updated estimate in the final week.

## The single-PDF discipline

Because the appendix rides inside the same PDF as the body, COLT has no separate
supplement portal to forget — but also no second chance to patch a broken proof file.
Treat the appendix as reviewable text, not as an attachment:

- Compile body plus appendix together and check the PDF page count where the 12-page
  boundary falls; references must start after the body, appendices after references.
- Nothing decision-critical may exist only in the appendix. A reviewer who stops at
  page 12 should already believe the theorem statements and the proof strategy.
- Anonymize the appendix with the same care as the body: acknowledgements, grant
  numbers, code URLs pointing at personal repositories, and PDF author metadata all leak.

## Illustrative template skeleton

The exact style file name changes with the year (the official COLT 2026 archive ships a
`colt2026.cls` document class, not a package; on 2026-12-27 the COLT 2027 call lists its style files as "[coming soon]", so
the 2027 class name is not known yet). Shape, not filename, is the stable part:

```latex
\documentclass[anon,12pt]{colt2026}   % 'anon' hides authors for review; the 2026 sample uses 'final' to show them
\usepackage{times}

\title[Short Title]{Tight Rates for a Learning Problem}
\coltauthor{\Name{Anonymous Author} \Email{anon@example.org}}

\begin{document}
\maketitle
\begin{abstract}%
One-paragraph statement of the problem, the main theorem, and the technique.
\end{abstract}
% <= 12 PMLR-formatted pages of body
% \bibliography{refs}  -- references excluded from the limit
% \section*{AI usage}   -- declare any LLM use; excluded from the limit (COLT 2027)
% \appendix            -- full proofs; no page limit, same PDF
\end{document}
```

Download the real template from the current CFP; do not reuse a prior year's file, and
never alter margins, font size, or spacing — layout tampering is a desk-reject risk at
any PMLR venue.

## Parallel-submission rules (verified for COLT 2027)

The COLT 2027 CFP, like the 2026 one, bars submissions substantially similar to papers previously
published, accepted for publication, or in parallel submission to other peer-reviewed
conferences with proceedings or to journals. It also bars sending a paper under COLT
review to a journal until decisions are released or the paper is withdrawn.

**The one exception is STOC'27.** Because the COLT deadline falls before STOC decisions,
COLT allows (duly improved) papers that are under submission to STOC 2027, and removes them
from review if STOC accepts them. Two cautions, both from the STOC 2027 call (read
2026-12-27): STOC's own policy still does not allow simultaneous submission of essentially
the same material to another conference with proceedings, and STOC posts submissions
publicly with author names, while the COLT version must stay anonymous. Neither call
resolves this, so write to both program committees (COLT: pc2027@learningtheory.org) before
relying on the exception. STOC notifies on or before February 1, 2027.

| Situation | COLT 2027 reading | Safe action |
|---|---|---|
| Same results on arXiv | Not addressed by the call; preprints are standard in the theory community | Posting is customary, but keep the submission anonymous: do not cite your arXiv version in a way that de-anonymizes |
| Under review at a journal | Forbidden overlap | Withdraw one venue before the COLT deadline |
| Under submission to STOC 2027 | Allowed by COLT if duly improved; removed from COLT if STOC accepts | Confirm with both committees first; STOC's call does not allow it |
| Submitted to or published at another proceedings venue (e.g., FOCS/ALT/ICML) | Forbidden if substantially similar | Differentiate results substantially or pick one venue |
| Non-archival workshop talk | Generally tolerated in theory culture | Verify the workshop is truly non-archival, then declare if the form asks |
| Journal submission planned after COLT decision | Explicitly allowed once decisions are out | Calendar the journal submission after notification |

## Desk-reject and severity triage

| Trigger | Severity | Window to repair |
|---|---|---|
| Body beyond 12 PMLR pages | Treat as a desk-reject risk (the call states no penalty) | Only before the deadline |
| Author names or acknowledgements left in | Treat as a desk-reject risk (the call states no penalty) | Only before the deadline |
| More papers than the eventual cap, for any coauthor | Random removal without review | Only before the deadline |
| Parallel-submission violation | Rejection at any stage, discoverable late | Withdraw the other venue now |
| Main theorem provable only via a gap-ridden appendix | Review-stage rejection | Fix during the proof-verification pass |
| Missing formal problem setup in the body | Review-stage damage | Fixable in the writing pass |

## Final-week sequence for a COLT paper

1. Freeze theorem and lemma statements; every later edit must be proofread against the
   appendix, because statement-proof drift is the classic COLT correctness kill.
2. Run a full proof-verification pass with a coauthor who did not write the proofs,
   checking each inequality and each invocation of an external result.
3. Rebuild the single PDF and verify the body/references/appendix boundary pages.
4. Sweep for identity: author macros, `\thanks`, metadata, repository links, and
   self-citation phrasing ("in our earlier work [3]" must become third person).
5. Write the "AI usage" section and collect every coauthor's COLT submission count.
6. Enter the portal early (CMT in 2025-2026; confirm for 2027) — create the submission
   record days before the January 29 AoE cutoff, since accounts, conflict entry, and
   subject areas take time on first use.
7. Upload, re-download, and open the PDF that the portal stores; confirm it is the intended
   compile and the appendix rendered.

## CMT logistics worth doing early (if 2027 stays on CMT)

- CMT accounts are per-email; make sure every coauthor's CMT identity uses their
  canonical email, since conflicts and the informed-AC anonymity model key off these
  records.
- Enter domain conflicts and coauthor conflicts completely — at a small venue an
  incomplete conflict list risks an actual conflicted reviewer, not a hypothetical.
- Subject-area selections steer reviewer assignment; pick the narrow area that names
  your subfield over the broad one that flatters the paper.

## Cycle-volatility warnings

- Deadline, portal, template name, page count, and anonymity mechanics are re-decided
  by each year's program chairs. The COLT 2027 facts above are read from the live call, not permanent rules.
- Whether COLT runs an Open Problems track in a given year, and its separate
  deadline and non-anonymous format, must be re-checked in the current CFP
  (2026: due May 25, 4 pages, non-anonymous; none announced for COLT 2027 on 2026-12-27).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue colt-skills   # from a clone of the AJS repository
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
[COLT readiness] Ready / Needs fixes / Not ready
[Blocking checks] <CMT record / 12-page body / single PDF / anonymity / AI usage section / submission cap / parallel submission>
[Proof-integrity risk] <statement-proof drift, unverified lemma, external-result misuse>
[Desk-reject risk] <one issue>
[Fix order] <ordered actions before the AoE deadline>
```
