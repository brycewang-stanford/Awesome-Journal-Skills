---
name: iccv-submission
description: Use when auditing an ICCV submission in the weeks before the early-March deadline, covering OpenReview enrollment and profile completeness, the paper deadline and the separate supplement deadline a week later, the page-limit and author-kit check, the per-author submission limit, reviewer service, anonymity and media-embargo rules, and desk-reject triage.
---

# ICCV Submission

This is the pre-flight audit for an ICCV upload. The **ICCV 2027** Call for Papers is
live (checked 2026-12-27) and fixes the dates; the ICCV 2027 **Author Guidelines are not
yet available**, so format, anonymity and rebuttal rules below are ICCV 2025's and are
labelled so. Re-read https://iccv.thecvf.com/Conferences/2027/AuthorGuidelines before
acting on any of those.

## ICCV 2027: three dates, all Anywhere on Earth

| Step | ICCV 2027 deadline |
|---|---|
| Paper enrollment (fixed, no extension) | **March 4, 2027 AoE** |
| Paper submission (fixed, no extension) | **March 11, 2027 AoE** |
| Supplementary materials | **March 18, 2027 AoE** |

The consequences for your audit:

- **No enrollment, no submission.** Treat March 4 as the day the title, abstract and
  author list are settled. In ICCV 2025 no author could be added or removed after the
  equivalent date; the 2027 wording is not published yet, so assume the same.
- **Profiles take time.** Every co-author needs an up-to-date OpenReview profile. A new
  profile without an institutional email is moderated, which can take **up to two weeks**:
  create it by mid-February, not on March 4.
- **The supplement has its own week again** (ICCV 2025 had one shared deadline). Use it to
  finish the archive, not to move decision-critical content out of the paper: reviewers
  judge the PDF you froze on March 11.
- **Dual-submission window:** no substantially similar paper under submission to another
  conference or workshop from March 11 to June 9, 2027 AoE. ICCV 2025 also covered journals and
  the IEEE policy linked from the 2027 call covers any refereed publication, so do not leave the
  paper under journal review either.

## The three caps to check mechanically

| Cap | ICCV 2025 value | ICCV 2027 status (2026-12-27) | Consequence of violation (2025) |
|---|---|---|---|
| Page budget | 8 pages including figures and tables; extra pages for cited references only | Not published yet | Rejected without review |
| Per-author submissions | 25 registered papers per author | "May be restricted"; details promised by February 1, 2027 | Excess submissions desk-rejected by the PCs |
| Rebuttal (later) | One page, official template | Window published (May 5-12, 2027 AoE); length and format not | Longer responses not read — plan evidence density now |

Re-check the submission limit in the first week of February 2027: it may be lower than 25.
Confirm every senior coauthor's count *before* enrollment day.

## Reviewer enrollment is part of this form

By submitting to **ICCV 2027**, all authors commit to serve as reviewers, area chairs or
senior area chairs **when invited by the program chairs**; exemptions are for truly
exceptional circumstances, disclosed in advance and approved by the chairs. (ICCV 2025
enrolled every author unless they held another role or were new to / outside the vision
community.) The 2027 penalties are not published yet, but 2025 enforcement was
real: the 2025 PCs desk-rejected 29 papers because 25 of their authors reviewed irresponsibly (one-sentence reviews, LLM-generated reviews,
reviews ignoring most of the paper), including 12 papers that would otherwise have
been accepted. Your submission audit therefore includes a people audit: which
coauthors will carry review load between March 11 and May 5, 2027, and who checks their drafts.

## Anonymity (ICCV 2025 wording; the 2027 guidelines are pending)

- Double-blind throughout paper and supplement: no author names, affiliations,
  acknowledgements, grant numbers, or identifying dataset paths.
- **arXiv is explicitly tolerated**: posting a preprint is not an anonymity
  violation on the authors' part, and reviewers are instructed accordingly.
- **Your public codebase is different**: the 2025 guidance says do not cite it —
  write "code will be made publicly available" instead of linking a repo whose
  owner field is your lab.
- **Media embargo**: papers under review may not be pitched to or discussed with
  media until acceptance; a violation removes the paper from the conference and
  proceedings.
- GitHub documents are not publications under the dual-submission policy — a
  public repo does not make your work "previously published," and equally does not
  license a substantially similar manuscript under review elsewhere.

## AI-generated content (IEEE policy linked from the ICCV 2027 call)

The call has no author-side LLM rule of its own yet, but it links the
[IEEE submission policies](https://conferences.ieeeauthorcenter.ieee.org/author-ethics/guidelines-and-policies/submission-policies/):
AI-generated text, figures, images or code must be disclosed in the acknowledgments, naming the
system, the sections concerned and the level of use. For editing and grammar help, disclosure is
recommended rather than required. Acknowledgements are normally left out of a double-blind PDF,
so keep any disclosure free of identifying detail and check the 2027 Author Guidelines for where
it goes. ICCV 2025 added that citations of non-existent material lead to rejection.

## Contemporaneous work (ICCV 2027 call)

Papers that appeared online **on or after January 11, 2027** generally count as
contemporaneous: you need not compare to them. Anything that influenced your submission is
prior work whatever its date and must be cited (`iccv-related-work`).

## Mechanical sweep, deadline week

```bash
# Run against the final PDF and the supplement archive together
pdftotext iccv_final.pdf - | grep -niE 'acknowledg|grant no|our (code|repo) at|github\.com/[a-z]' | head
pdfinfo iccv_final.pdf | grep -iE 'author|creator|title'         # metadata identity
unzip -l supplement.zip | grep -iE '\.git|DS_Store|home/|users/' # path leaks in the archive
grep -rn 'setlength\|newgeometry\|baselinestretch' *.tex          # style tampering tells
pdftotext iccv_final.pdf - | grep -c ''                           # >0 lines: text layer intact
```

Every hit is a blocker, not a judgment call: formatting violations and identity
leaks are rejected without review at CVF venues, and no discussion phase exists to
appeal a desk reject.

## Form fields that bite at midnight

OpenReview fields deserve a dry run a full day early. The abstract you registered
on enrollment day drives reviewer assignment — if the paper's framing shifted since,
update the field to match the PDF exactly. Subject areas route the paper to its
reviewer pool: pick the areas whose reviewers you *want*, not every area the paper
touches. Conflicts must be complete for all authors; a missing conflict discovered
in May cannot be fixed. ICCV 2027 uses **AoE** (UTC-12), not the HST clock of 2025. The
call gives no clock time, so read the minute off the OpenReview form when it opens, and put
the *converted local time* in the calendar with a two-hour pad.

## Triage table for the final 48 hours

| Finding | Action | Deadline sensitivity |
|---|---|---|
| A coauthor's OpenReview profile incomplete | That author completes it now; a new profile without an institutional email can take two weeks to clear | Hard stop at enrollment (March 4, 2027 AoE) |
| Body runs past the page limit (8 in 2025; check the 2027 kit) | Recut; in 2025 only references could overflow | Hard stop at paper deadline (March 11, 2027 AoE) |
| Supplement references "Sec. F" that does not exist | Add the section by March 18, 2027 AoE; the pointer itself freezes with the paper | Supplement deadline |
| Repo link in a footnote | Replace with availability statement | Paper deadline |
| Senior coauthor over the 2027 submission limit | Withdraw one before the PCs choose for you | Enrollment day |
| Abstract field ≠ PDF abstract | Paste PDF version into form | Paper deadline |

## Withdrawal is also a form action

If the paper must come out of the pool — a fatal bug found in April, a
dual-submission conflict discovered late — withdraw through OpenReview rather
than silently abandoning it: an unwithdrawn broken paper still consumes three
reviewers' labor at a venue that measures reviewer load in the tens of
thousands, and it stays attached to your OpenReview identity. Withdrawn ICCV
2025 papers with at least one completed review round also fed the Findings
pipeline (`iccv-review-process`), so withdrawal timing can affect that option.

## Cycle-volatility ledger

Published for ICCV 2027: dates, time zone, OpenReview group, dual-submission window,
reviewer commitment, contemporaneous-work date. Still unpublished on 2026-12-28, so reopen the
pages for: the Author Guidelines and author kit (page limit, template, anonymity, author
LLM rule); the per-author limit (by February 1, 2027); supplement size/format limits
(the 2025 guidelines mention a size limit without its value); reviewer-duty penalties; and whether a Submission
Checklist page appears as it did in 2025.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue iccv-skills   # from a clone of the AJS repository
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
[Submission verdict] go / go-with-fixes / no-go
[Enrollment] profiles+authors+abstract locked by: <date>
[Caps] pages OK / author-counts OK / template untouched — against 2027 rules or 2025 fallback?
[Anonymity] sweep hits: <none or list>
[Supplement] ready by its own deadline: yes/no; pointers resolve: n/m
[Duty exposure] reviewing coauthors identified: yes/no
[Fix order] <blockers first, then risks>
```
