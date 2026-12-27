---
name: wsdm-submission
description: Use when auditing a WSDM submission before the August deadlines - Microsoft CMT setup, the abstract-then-paper week, the appendix-inclusive page budget, the ethical-considerations section the call asks for, anonymization that survives Associate-Chair metadata visibility, and desk-reject exposure at a no-rebuttal venue.
---

# WSDM Submission

Audit a paper headed for WSDM's single annual deadline. The stakes are unusual:
WSDM historically runs **no rebuttal** (the 2027 call mentions none), so whatever enters the portal in August is
the entire case reviewers will ever see. A fixable-in-rebuttal weakness at other
venues is a terminal weakness here. Every number below is a 2027-edition anchor
(20th WSDM, Hong Kong) unless labelled; reopen the current edition's CFP before quoting any of it.

## The two-deadline week

WSDM pairs an abstract registration with a full-paper deadline one week later
(2027: abstracts August 17, papers August 24, 2026, both 11:59 pm AoE, Microsoft CMT;
the 2026 edition used EasyChair).
Use the gap deliberately:

- The abstract you register steers bidding at a venue with a compact, expert PC.
  A vague abstract lands the paper with the wrong specialists; at a no-rebuttal
  venue you cannot later explain what the paper "really" meant.
- Placeholder titles or abstracts ("TBD") were an explicit desk-reject trigger in
  the 2026 calls (long and short) - assume the same hygiene standard everywhere.
- The author list locks at the abstract deadline: the 2027 call permits no
  additions or removals afterwards. Confirm every
  coauthor's CMT account and conflict declarations that week, not on
  deadline night.
- Describe AI use where ACM wants it: AI used to conduct the research (design, data,
  code, experiments, analysis, figures) goes in detail in the methods section, inside
  the 9 pages; AI used only to help with writing needs no disclosure (ACM authorship
  policy updated May 14, 2026, linked from the call).
- Count papers per person: at most **10 full papers** per author, and separately 10
  short papers, in 2027. Later ones are rejected without review.

## The Findings outcome (new in 2027)

Every main-track submission is also considered for **Findings of WSDM**: sound work
that misses the main-conference bar, including incremental, specialized or negative
results. There is nothing extra to submit. If offered Findings, you may commit to
publication or withdraw. Findings papers are poster-only. Agree the team's answer
before notification, because publishing in Findings ends the paper's life as a fresh
submission elsewhere.

## Page-budget arithmetic: appendices live inside the cap

The 2027 full-paper rule (same as 2026): **9 pages including diagrams, tables, and appendices**,
with unrestricted space only for references and the ethical-considerations
section. The 2025 rule was 8 pages plus at most 2 shared by references and
ethics. Two consequences that surprise people arriving from KDD or NeurIPS:

1. There is no unlimited appendix to absorb overflow. A proof, a prompt listing,
   or a hyperparameter table "moved to the appendix" still spends the same budget.
2. The only uncounted prose you control is the ethics section - and chairs read
   it as ethics, not as a smuggling route for extra experiments. Abusing it is a
   credibility hit in front of the same SPC who writes your meta-review.

```latex
% WSDM 2027 documented setting (same in 2025 and 2026)
\documentclass[sigconf,anonymous,review]{acmart}
% sigconf   : ACM two-column conference layout (WSDM is an ACM conference)
% anonymous : suppresses the author block for double-blind review
% review    : line numbers for reviewer reference
% Never patch \baselineskip, margins, or fonts: a tampered acmart is visible
% to any chair who compiles the reference template next to your PDF.
```

Budget the 9 pages backwards: fix the space for the evaluation section first
(WSDM reviewers weigh it heaviest), then the method, then shrink the
introduction to what remains. Cutting evaluation to preserve a long method
narrative is the classic losing trade at this venue.

## Anonymization under hybrid blinding

WSDM's CFP describes "a combination of single-blind reviewing and double-blind
reviewing": the PDF must be fully anonymized for PC and senior PC members, while
Associate Chairs can see submission metadata (including authorship) to check
conflicts. Practical readings:

- Do not treat AC metadata visibility as permission to be sloppy - the people
  scoring the paper still must not be able to guess the authors.
- Industry papers leak identity through infrastructure nouns: an internal system
  name, a proprietary metric, a "our platform serves X million queries" figure
  that uniquely identifies one company. Rewrite to role descriptions ("a large
  commercial search engine") and round figures that fingerprint you. This is the
  pack's stricter advice: the 2027 call lets a manuscript name companies that
  provided datasets, hosted experiments, or deployed solutions.
- Self-citations go in third person; a cited anonymous repository must have a
  history-free remote, no institutional paths, and no author handles in configs.
- WSDM's anonymization seriousness is not folklore: the venue hosted the 2017
  controlled experiment showing single-blind reviewers favor famous affiliations,
  and its policy is written in that shadow.

## Desk-level exposure table

| Failure | Why it is severe at WSDM | Recoverable? |
|---|---|---|
| Over the 9-page inclusive cap | Explicit CFP bound; appendices count | No, after AoE |
| Missing ethical-considerations section | The call says manuscripts "should include" it, before the references | No |
| Identity leak in PDF or linked repo | Explicitly revealing authorship = rejection without review | No |
| Non-standard fonts not embedded | Named PDF requirement; unreadable files may be rejected | No |
| Wrong or "TBD" registered abstract | Bad bidding + placeholder desk-reject rule (stated in the 2026 calls) | Only in the abstract-paper gap |
| Claim answerable only "in rebuttal" | There is no rebuttal to answer it in | Only by rewriting before the deadline |
| Ethics section used as overflow appendix | Read by SPC as bad faith | Only before the deadline |

## Vignette: the platform paper that fingerprinted itself

A search-quality team anonymizes diligently - author block gone, citations in
third person, repository scrubbed - and a reviewer still guesses the employer
(illustrative; the call does not forbid naming a company). The leak chain:
the paper reports "our engine's 2.3 billion daily queries in 41 languages,"
names an internal experiment platform in a figure caption, and evaluates on a
locale mix only one company serves. No single item names the employer; the
conjunction does. The repair pass that would have caught it:

- Read the paper asking "how many organizations could have written this
  sentence?" - any sentence with answer "one" gets generalized or rounded.
- Rename internal systems to functional labels ("the interleaving platform").
- Report locale/scale details in buckets wide enough to cover several
  plausible platforms, with exact values deferred to the camera-ready.

This is also why the audit below schedules the anonymity sweep *after* the
content freeze: anonymity is a property of the final text, and every late
paragraph reopens it.

## Final-week order of operations

1. Freeze scope: anything not already in the evaluation cannot be promised later.
   Delete forward-looking claims ("we will additionally verify...").
2. Recompile from a clean `acmart` checkout; check the page count with references
   and ethics excluded from the 9, everything else included.
3. Run the self-containment pass: for each likely reviewer objection, verify the
   answer is physically in the PDF (see `wsdm-author-response` for the objection
   inventory method).
4. Sweep metadata: PDF author fields, figure-embedded usernames, dataset paths,
   acknowledgements, grant numbers, repository history.
5. Submit the PDF with hours of AoE margin, then open the stored copy in CMT: the
   call asks authors to verify it.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue wsdm-skills   # from a clone of the AJS repository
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
[WSDM submission audit] Ready / Needs fixes / Blocked
[Budget] 9-page-inclusive check: pass / over by N (appendices counted?)
[Ethics section] present and substantive: yes / no
[AI use] research use described in the methods section, or none: yes / no
[Anonymity] PDF / repo / metadata / infrastructure-noun leaks found: <list>
[Self-containment] objections lacking in-PDF answers: <list>
[Abstract-week actions] <items only fixable before the paper deadline>
```
