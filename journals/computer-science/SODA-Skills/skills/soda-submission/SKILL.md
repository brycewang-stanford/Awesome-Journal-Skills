---
name: soda-submission
description: Use when preparing or auditing a SODA (ACM-SIAM Symposium on Discrete Algorithms) submission — the no-page-limit full-version norm, the title-page abstract, 11-point single-column letter format, lightweight double-blind rules, generative-AI disclosure in the Acknowledgements, HotCRP entry, and the July AoE deadline with its summary-rejection triggers.
---

# SODA Submission

Anchor cycle: SODA 2027, the ACM-SIAM Symposium on Discrete Algorithms in
Philadelphia, January 24-27, 2027, jointly sponsored by the SIAM Activity Group on
Discrete Mathematics and ACM SIGACT. Facts below were re-checked 2026-12-27 against the
SIAM SODA27 submission page (read via search rendering; `siam.org` refuses direct
fetches) and `soda27.hotcrp.com`. The 2027 paper deadline was **July 9, 2026,
anywhere on Earth** and has passed; no SODA 2028 page was found. Re-verify every
number on the live SIAM page for any later cycle.

## Submit the full version — SODA means it

SODA imposes **no page limit** and the CFP encourages authors to submit the full
version of the paper. This inverts the instinct trained by page-capped venues:

- Do not amputate proofs to look "conference-length." A SODA submission missing a
  proof invites the referee to assume the gap is real.
- The document still needs an act structure. Committee members triage hundreds of
  submissions; the ones they champion make the result and the technique graspable
  before page 5, with the complete proofs behind that front matter.
- Material beyond the abstract, references, and the **first ten pages** after the title
  page is read at the committee's discretion, so the case must close inside them.
- The title page carries the title plus an abstract of one to two paragraphs
  summarizing the contributions — this abstract is the bidding surface for the PC,
  so it must state the theorem, the prior bound it beats, and the new idea.

## Format floor (2027 wording)

Typeset in 11-point or larger font, single column, single-spaced between lines with
ample spacing throughout, 1-inch margins on all sides, letter-size (8.5 x 11 inch)
paper. The CFP warns that a submission deviating from the guidelines "risks summary
rejection without consideration of its merits." Upload a PDF without security restrictions
on copying or printing. The page also encourages references at the very end and all authors'
surnames instead of "et al." in citations. A compliant skeleton:

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb,amsthm,thm-restate}
% Lightweight double-blind: omit \author entirely; keep all citations intact.
\title{Faster Algorithms for X via Y}
\date{}
\begin{document}
\maketitle
\begin{abstract}
One to two paragraphs: problem, prior bound, new bound, technique.
\end{abstract}
% Sections 1-3: result, technique overview, comparison to prior bounds.
% Remainder: full proofs. No page limit; completeness is expected.
\end{document}
```

## Lightweight double-blind, SODA flavor

The 2027 cycle uses what the CFP calls a fairly lightweight double-blind process.
The operational rules differ from heavyweight-anonymity venues and getting the
flavor wrong hurts in both directions:

| Rule | What it means in practice |
|---|---|
| No author names, affiliations, or emails on or in the submission | Delete the author block; scrub `\thanks`, grant lines, and PDF metadata |
| Dissemination stays free | Authors may share ideas and draft versions "as they normally would"; the SODA 2023 call named arXiv and talks explicitly |
| Important references must not be omitted or anonymized | Cite your own prior work normally, in third person — hiding it is the violation |
| Anonymity is best-effort, not forensic | Reviewers who recognize the arXiv version are not a policy problem; a signed PDF is |

Sweep before upload: `pdfinfo paper.pdf` for metadata, thanks and grant lines
removed, self-references rewritten from "we showed in [7]" to "as shown in [7]."

## Generative AI: disclosed in the Acknowledgements

The SODA27 page has its own AI section. All listed authors must be human and take full
responsibility for the work. Limited language editing (grammar, style) needs no
acknowledgment; **any other use of AI, LLMs included, must be disclosed in the
Acknowledgements** — which tool, how it was used, and what content it generated or
changed. Misrepresented or undisclosed use may lead to rejection or further action.
Reviewers may not upload papers under review to any generative AI tool.

This collides with the usual anonymity habit of deleting the section: if there is AI use
to disclose, keep an Acknowledgements section holding *only* that disclosure, with no
names, grants or thanks.

## Prior and concurrent work constraints

Results previously published in another conference proceedings or journal, or scheduled
for publication before SODA, are not accepted, and simultaneous submission to **another conference with
published proceedings** is not allowed. Journals are handled at signing: the author must
affirm, with SODA's copyright transfer agreement, that no such agreement permitting a
similar paper elsewhere has been signed. The page does not list parallel *journal review*
as barred, so ask the PC chairs before relying on that. The dangerous overlap cases for an
algorithms group are ESA, ICALP, STOC, and FOCS windows — a paper still alive at one of
these when SODA's deadline closes is a dual submission.

## HotCRP mechanics

- Site: `soda27.hotcrp.com`. Create the record days early; first-time HotCRP
  accounts, conflict-of-interest entry, and topic tagging consume an evening.
- The form's title and abstract must match the PDF's title page; the form abstract
  is what PC members see first while bidding.
- Declare conflicts against the PC honestly and completely — the algorithms
  community is small, and an undeclared advisor relationship is an integrity flag.
- Upload, then download the stored PDF and re-open it. Confirm the compile you
  intended is the compile they have.

## The final 48 hours, hour-ordered

AoE means the deadline passes only when July 9 ends at UTC-12 — but treating
that as slack is how groups discover HotCRP outages at the worst moment.

1. **T-48h:** freeze mathematics. Any theorem edit after this point requires
   re-running the drift check in `soda-reproducibility`.
2. **T-36h:** compile the candidate PDF; run the mechanical audits below.
3. **T-24h:** upload a complete draft to HotCRP. From here on, every improvement
   is a *re-upload*, never a first upload.
4. **T-12h:** least-involved coauthor reads title page + overview cold and
   states the headline bound back to you. Mismatch means the abstract fails.
5. **T-2h:** final re-upload; download the stored PDF; page through it.

Mechanical audit commands worth scripting once per group:

```bash
pdfinfo paper.pdf | grep -iE 'author|title|producer'   # metadata leaks
pdffonts paper.pdf | awk 'NR>2 && $5=="no"'            # unembedded fonts
pdftotext paper.pdf - | grep -inE 'full version|supplementary|anonym'
pdftotext paper.pdf - | grep -inE 'acknowledg|grant no|we thank'   # an AI-only disclosure may stay
```

Each grep hit is either a leftover from another venue's template or an
anonymity leak; both are five-minute fixes at T-36h and unfixable at T+1.

## Failure triage

| Failure | Consequence | Recoverable after July 9? |
|---|---|---|
| Missed AoE deadline | No submission; next stop STOC (November) or wait a year | No |
| Two-column or 10-point formatting | Summary-rejection risk per CFP | No |
| Author names in PDF or metadata | Double-blind violation, chair discretion | No |
| AI use beyond language editing not disclosed | Rejection or further action | No |
| Key lemma unproved "for space" | Reviewers treat the result as unestablished | No — there was no space constraint to blame |
| Abstract oversells vs. theorem | Credibility damage during rebuttal | Partially, in the September response |

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue soda-skills   # from a clone of the AJS repository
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
[SODA readiness] Ready / Needs fixes / Not ready
[Format audit] <font/column/margins/title-page findings>
[Anonymity audit] <names, metadata, self-citation phrasing>
[AI disclosure] <none needed / anonymized Acknowledgements entry present>
[Completeness audit] <unproved claims, missing comparisons>
[HotCRP audit] <record, conflicts, form-PDF mismatches>
[Fix order] <ranked actions before the AoE cutoff>
```
