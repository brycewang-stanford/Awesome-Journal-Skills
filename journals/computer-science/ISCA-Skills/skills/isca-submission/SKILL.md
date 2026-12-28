---
name: isca-submission
description: Use when running the final pre-deadline audit of an ISCA submission — the two-step abstract-then-paper gate a week apart, the 11-page text limit with unlimited references, the template check, the double-blind sweep including PDF metadata and anonymized artifact links, and HotCRP form completion before AoE.
---

# ISCA Submission

This audit assumes the deadline is days away and the PDF nearly final. Every hard
rule cited below is from the ISCA 2027 Call for Papers and Submission Guidelines,
read 2026-12-27. The 2027 gate has closed and no ISCA 2028 call exists yet, so confirm
each line against the next edition's `iscaconf.org` pages before trusting it.

## The two-step gate

ISCA 2027 collected **abstracts November 9** and **full papers November 16,
2026** (2026 edition: November 10 and 17, 2025) — a seven-day gap with different
stakes at each step:

- The abstract step registers title, abstract text, authors, topics, and
  conflicts in HotCRP. **Title, abstract, and the full author list must be final
  here**: authors cannot change afterwards except to fix an honest error with chair
  approval, placeholder abstracts are not allowed, and a paper that departs
  substantially from its registered title or abstract may be desk-rejected.
- The paper step uploads the reviewed PDF. New submissions cannot appear at this
  step — no abstract, no paper.
- Industry-track submissions ran on their own later pair (December 6 / December
  13, 2026); confirm which track's dates govern you.
- The form also asks for a **reserve reviewer**: at least one senior author per paper,
  or "exempt" if the paper meets an exemption in the call.

Treat the abstract deadline as the real deadline for *decisions* (title, claim,
topic areas, author list, conflicts) and the paper deadline as the real deadline
for *evidence and prose*.

## Hard-format checklist, 2027 rules

| Item | 2027 rule | Check |
|---|---|---|
| Body length | ≤ 11 pages of single-spaced two-column text; only references are uncounted, so **an appendix counts** | Total pages minus reference pages |
| References | Any number of pages; **every entry lists all authors** — "et al." in the bibliography is grounds for rejection | Never cut citations or author lists for space |
| Template | **ACM** `acmart`: `\documentclass[sigconf, screen, review]{acmart}` (the 2026 edition used an IEEE template) | Margins, fonts, line spacing unmodified |
| Page furniture | Page numbers (`\settopmatter{printfolios=true}`) and a title-page banner with submission number and confidentiality notice | Visible on the uploaded PDF |
| File | Printable PDF, US Letter; colors distinguishable in grayscale | Fonts embedded; prints without errors |
| Portal | HotCRP (`isca2027.hotcrp.com`; industry track has its own site) | Account, form, and upload confirmed — not just saved |
| Author cap | At most **8 main-track submissions per author** | Excess is desk-rejected at random |
| Change note | Work previously rejected at ISCA, HPCA, ASPLOS, MICRO, or **any** venue needs a separate note (about one page) | Omitting it risks desk rejection |
| AI use | Disclose substantive generated content in an acknowledgments-style statement; language editing, code help, and literature search need none | Inside the 11 pages |

A Phase 0 compliance check covers formatting, figure font size, page limits,
anonymity, concurrent submission, prior publication, and AI disclosure, and clear
violations are desk-rejected.

Page-limit recovery should come from cutting content, not squeezing geometry:
committees can and do check formatting mechanically, and a paper that reads as
crammed invites the question of what a revision could even absorb.

## Double-blind sweep — the four rules

The verified guidelines make four demands that trip authors coming from other
venues:

1. **No author names on any submitted document** — they exist only in the HotCRP
   form fields.
2. **PDF metadata must not give away authors.** LaTeX toolchains embed usernames
   and file paths; scrub and verify.
3. **Artifact links must be fully anonymized** (an anonymized repository service,
   not your lab's GitHub) — while **references must not be anonymized or
   omitted**. Blind the voice and the links, never the bibliography (details in
   `isca-related-work`). Remove any link that cannot be fully anonymized.
4. **A preprint needs a different title.** If the work is on arXiv (or in CAL or a
   workshop without archived proceedings), the ISCA version must carry a different
   title, and the earlier version is declared on the submission form.

```bash
# Mechanical anonymity + format pass on the final PDF
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'     # metadata fields
pdftotext paper.pdf - | grep -nEi \
  'github\.com/|gitlab|acknowledg|funded by|grant' | head  # AI-use statement is fine
pdftotext -f 1 -l 1 paper.pdf - | head -5                  # no names under title
pdffonts paper.pdf | awk 'NR>2 && $(NF-4)=="no"'           # non-embedded fonts
# body-page count: note the page where references begin, compare to 11
pdftotext paper.pdf - | grep -n 'REFERENCES\|References' | head -1
```

Also sweep content-level identity: named internal clusters, institution-specific
trace names, acknowledgment stubs, and "as we showed in [7]" phrasing.

## The HotCRP form is a second document

Draft every field at the abstract step and re-verify at the paper step:

- **Title/abstract** — must match the PDF exactly; mismatches confuse bidding
  and look careless at the PC meeting.
- **Topics** — choose for the reviewer pool you want; a memory-hierarchy paper
  tagged only "accelerators" gets accelerator reviewers.
- **Authors and conflicts** — complete conflict declaration for *every* author:
  advisors, recent coauthors, institutional conflicts. Missing conflicts
  discovered later are an integrity problem, not a typo. Over-declaring to dodge
  specific reviewers is likewise detectable and sanctionable.
- **Declared coverage** — any dual-submission, prior-workshop, or extended-abstract
  history the current cycle's form asks about, answered literally.

## Final-72-hours run order

1. Freeze experiments; tag the repo at the commit producing every number in the
   PDF (`isca-reproducibility`).
2. Full read-through by a coauthor against the self-check lists in
   `isca-writing-style` and `isca-experiments`.
3. Run the mechanical pass above on the *final* build, not a near-final one —
   metadata regenerates on every compile.
4. Complete every HotCRP field; upload; confirm status shows submitted.
5. Download the PDF back from HotCRP and open it cold on another machine. The
   uploaded artifact, not your local file, is the submission.
6. Calendar the rebuttal/revision window now (February 16 - March 8, 2027 in the
   2027 cycle) so the team is staffed when reviews land (`isca-author-response`).

## Common last-week failures, ranked by frequency

- Abstract step missed entirely — authors tracking only the paper date.
- Metadata leak from a coauthor's build environment (fixed by one designated
  build machine).
- Un-anonymized artifact URL in a footnote added late.
- Topics chosen in five seconds, misrouting review assignment.
- HotCRP "draft saved" mistaken for "submitted" at 11:58 PM AoE.

## Audit output template

Fill this in and circulate to all coauthors before each of the two deadlines:

```text
[Gate] abstract step / paper step         [Deadline] <date, AoE-converted>
[Format] pages excl. references: __ /11 (appendix included) · refs: all authors listed ·
         template: official · page numbers + banner
[Blinding] names=form-only · metadata=clean · artifact-links=anonymized ·
           references=INTACT
[HotCRP] title/abstract match PDF · author list final · topics deliberate ·
         conflicts complete · reserve reviewer · change note · status=SUBMITTED
[Freeze] repo tagged at figure-producing commit · env image stored
[Open risks] <anything unresolved, with owner and hour-of-day plan>
```

Every rule above is one edition's snapshot from
`../../resources/official-source-map.md`. If the live pages disagree with
this file, the live pages win.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue isca-skills   # from a clone of the AJS repository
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
