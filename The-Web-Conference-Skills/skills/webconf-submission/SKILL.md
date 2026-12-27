---
name: webconf-submission
description: Use when auditing a Web Conference (WWW) research-tracks submission before the abstract or full-paper deadline, covering track choice among the twelve WWW 2027 research tracks, the single-PDF 8+references+appendix page arithmetic within 12 pages, OpenReview profile completeness, the author-list freeze, the cap of 7 submissions per type, and double-blind checks.
---

# Web Conference Submission

The Web Conference splits its abstract and full-paper deadlines by exactly one week
(2027: October 18 and October 25, 2026, AoE, explicitly strict). Several of the
checks below can only be fixed inside that week, and one — the author list — locks
shut at the *abstract* deadline. Treat every number here as a 2027-edition anchor
and reopen the current research-tracks CFP first.

## The three gates, in order of irreversibility

1. **Author-list freeze.** At the abstract deadline the author list and its ordering
   become final: no additions, removals, or reordering afterward, only spelling and
   affiliation corrections. Settle authorship disputes *before* registering the
   abstract, not during the review cycle. This is stricter than most ML venues and
   catches teams every year.
2. **Track declaration.** A submission goes to exactly one of the research tracks
   (twelve in 2027); the track determines which chairs and reviewer pool see the paper. A graph
   learning paper sent to "Web Mining, Multimedia and Multilingual Content Analysis" instead of "Graph
   Algorithms and Modeling for the Web" gets reviewers who ask different questions.
   If the track is contested inside the team, run `webconf-topic-selection` first.
3. **The 7-submission cap.** In 2027 the cap applies per submission type: at most
   seven long papers and, separately, seven short papers per author (industry papers
   count as one or the other). Papers beyond the first seven by submission ID are
   desk-rejected. Count every draft your name is on across all collaborations *now*.

## The first-page relevance rule

The call requires every submission to state **on the first page** how the work is
relevant to the Web *and to the chosen track*. Papers that merely use a Web artifact —
a dataset, an API, a social network — without a Web-specific research question are
declared out of scope and desk-rejected.

## Page arithmetic (2027 long papers; unchanged from 2026)

One PDF, three zones, hard total:

| Zone | Limit | Reviewer obligation |
|---|---|---|
| Main paper | 8 pages | Read fully |
| References | no separate cap | Consulted as needed |
| Optional appendix (proofs, pseudo-code, reproducibility) | fills remainder | **Not required to read** |
| Whole PDF | 12 pages total | — |

The binding constraint most teams miss: references and appendix *share* the
remaining 4 pages. A 2.5-page bibliography — common in survey-adjacent web papers —
leaves only 1.5 pages of appendix. And because reviewers may stop at page 8, any
result, ablation, or ethics statement that carries a claim must live in the main
paper. The appendix is for *verification*, not *persuasion*.

## Format and anonymity

```latex
% WWW 2027 research-tracks setting (reconfirm against the current CFP)
\documentclass[sigconf, anonymous, review]{acmart}
% sigconf   -> ACM two-column proceedings layout
% anonymous -> suppresses the author block for double-blind review
% review    -> line numbers for reviewer reference
% Word authors: the ACM "Interim Template" is accepted.
```

- Strip acknowledgements, grant numbers, and identifying self-citations ("our prior
  system [12]" where [12] names your platform); refer to your own published work in
  the third person.
- Preprints: anonymized work already on arXiv or SSRN may be submitted *without
  citing it*. A WWW 2027 notice (November 3, 2026) also asks authors to refrain from
  posting papers under review on public preprint servers during the review period, so
  post before submission or after the decision, and do not advertise it in between.
- AI use: LLMs may rephrase your text but cannot be authors. Under ACM's authorship
  policy (updated May 14, 2026), AI used to conduct the research — design, data, code,
  experiments, analysis, figures — must be described in detail in the methods section;
  AI used only to help with writing needs no disclosure.
- Web papers leak identity through data: an internal dataset name, a crawler
  user-agent string in the appendix, or a screenshot showing a logged-in session can
  each de-anonymize. Sweep figures and dataset descriptions, not just the header.

## OpenReview profile gate

The 2027 tracks run on OpenReview (the 2026 research tracks used EasyChair), and
require an up-to-date profile — current and past institutional
affiliations plus conflict information — for **every listed author**. The 2026
industry call warned that new OpenReview profiles without an institutional email can
wait up to two weeks for moderation. The 2027 call also expects authors to review when
asked; ignoring assigned reviews can lead to desk rejection. Because the
author list freezes at the abstract deadline, incomplete co-author profiles and
authorship questions must both be resolved in the same pre-abstract sweep. Confirm
which platform the current edition uses before sending co-authors instructions.

## Failure-severity ledger

| Failure | When it becomes unfixable | Typical outcome |
|---|---|---|
| Wrong author list | Abstract deadline | Live with it or withdraw |
| Over 12 total pages / over 8 main pages | Paper deadline | Desk rejection |
| Identity leak (text, figures, data names) | Paper deadline | Desk rejection |
| Web relevance not stated on page 1 | Paper deadline | Desk rejection risk |
| Track mismatch | Paper deadline | Hostile or confused reviews (2027 chairs can often transfer the paper) |
| Key evidence only in appendix | Paper deadline | Reviewers may never see it |
| 8th submission of one type under one name | Paper deadline | Desk rejection of the extra papers |
| Missing co-author OpenReview profile | Abstract deadline | Submission blocked |

## Deadline-week runbook

1. Day 7 (abstract day): register title, abstract, track, and the final author list;
   verify all profiles; recount the per-author submission tally.
2. Day 5: rebuild the PDF from a clean `acmart` checkout; check page zones; confirm
   nothing claim-bearing sits past page 8.
3. Day 3: anonymity sweep — text, references, figures, dataset names, PDF metadata,
   any linked repository.
4. Day 1: upload with hours of margin. The 2027 call says no extensions,
   regardless of circumstances, and forbids placeholder abstracts.

## Vignette: the abstract-week authorship dispute

A four-person team plans to add a fifth author "if their experiments make it in."
At most venues this is safe procrastination; here it is a trap. The experiments
land on October 21 — three days after the abstract deadline froze the list. The
options are now all bad: publish without credit, withdraw and lose the cycle, or
ask chairs for an exception the CFP explicitly rules out. The audit lesson: at
T-2 weeks, force the question "who could conceivably deserve authorship by
camera-ready?" and register the inclusive list — trimming never becomes necessary
(contribution statements can scope credit), but adding becomes impossible.

## Cross-lane edge cases

- **Downgrading to a short paper after the research deadline** is a rewrite into a
  different submission type (4 pages *including* references and appendix in 2027,
  November deadlines), not a resubmission — the earlier abstract does not carry over.
- **There is no Web4Good fallback in 2027**; that special track ran in 2026 only.
- **Industry papers use the same OpenReview long/short forms** in 2027 — set the
  "Industry Paper" field to Yes. They are double-blind too, though company details
  needed to evaluate the work may stay. The originality rule bars submitting the same
  work as both an industry and a research paper.
- **Short papers are double-blind in 2027.** The 2026 short-paper call was
  single-blind with named authors; do not reuse a 2026 template option set.
- **Resource Track papers are the opposite**: 4 pages including references, named
  authors, Companion Proceedings.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue the-web-conference-skills   # from a clone of the AJS repository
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
[WebConf readiness] Ready / Needs fixes / Not ready
[Track] <one of the current research tracks> (source: current CFP)
[Page zones] main=<n>/8, total=<n>/12, claim-bearing content past p.8: yes/no
[Author gates] list frozen OK / at risk; per-type author cap: OK / violated
[AI use] research use described in the methods section, or none: yes / no
[Anonymity] text / figures / data names / metadata: pass or fail each
[Fix order] <ordered actions before the AoE deadline>
```
