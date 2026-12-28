---
name: stoc-submission
description: Use when auditing a STOC (ACM Symposium on Theory of Computing) submission for HotCRP readiness — the abstract + table-of-contents + first-12-pages reading rule, single-column 11-point format, named (non-anonymous) authorship and the five-submission cap, public posting and the required author video introduced for STOC 2027, the AI methodology statement, the SIGACT prior/simultaneous-publication policy, and deadline-week sequencing before the November cutoff.
---

# STOC Submission

Run this audit before uploading to the STOC HotCRP site. Anchor cycle: STOC 2027
(59th ACM Symposium on Theory of Computing, Atlanta, June 6-10, 2027), whose CFP set
the paper deadline at Monday, November 2, 2026, 11:59pm AoE and a second deadline two
weeks later for a required author video (checked 2026-12-27 at
`acm-stoc.org/stoc2027/stoc2027-cfp.html`). That deadline has passed; no STOC 2028 call
was linked from `acm-stoc.org` on that date. STOC 2027 labels several of its rules "policy
experiments", so reopen the live CFP for the cycle you are actually targeting before
trusting any number below.

## The reading contract, not a page limit

STOC does not cap submission length. Instead, the 2027 CFP (like 2026) guarantees committee
attention only to the **abstract, the table of contents, and the first twelve
pages** after the title page (a contents page placed right after the title page does not
count toward the twelve); everything after that is read at the committee's discretion. That is a
contract about where your persuasion must happen, and it has three consequences:

- Every theorem you want credit for must be *stated* inside the first twelve pages,
  even if its proof lives at page 40.
- The table of contents is a reviewed object. A submission without one, or with one
  that does not reveal the proof architecture, wastes a guaranteed-read surface.
- Proofs beyond page twelve are a courtesy to the diligent reviewer, not a
  substitute for a convincing overview inside the guaranteed pages.
- The 2027 CFP adds that papers "may be desk rejected based on their low exposition
  quality": the main ideas must be clear within the first 10-12 pages.

## Format floor (2027 wording, unchanged from 2026)

Typeset in 11-point or larger font, single-column, single-spaced with generous
spacing, 1-inch margins on letter-size paper. There is no mandatory class file in
the STOC submission stage — this is looser than ACM camera-ready format, and
authors coming from two-column ML venues routinely misjudge how few words twelve
single-column pages hold. A minimal compliant preamble:

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amsthm,amssymb}
\usepackage{hyperref}            % cross-reference links are encouraged
% STOC 2027 is NOT anonymous: names and affiliations are required.
\title{Your Title}
\author{Author One (Affiliation) \and Author Two (Affiliation)}
\date{}
% References: \bibliographystyle{alpha} or {alphaurl}, placed at the very end.
```

The CFP prefers alphanumeric reference keys (`alpha`/`alphaurl`) over plain numbers and
asks authors to avoid "et al." in favour of every author's surname.

## Authorship is open in 2027, not blind

STOC 2026 was double-blind; **STOC 2027 reversed that and "will not use anonymous
submissions."** Names and affiliations of all authors must appear on the title page, all
listed authors must be human, and an individual may appear on **at most five
submissions**. Reviews and PC deliberations stay confidential. Undo anything left over
from a 2026-style draft:

- restore the author block, affiliations and any reference you had neutralised;
- check every coauthor's STOC submission count before registering;
- do not assume the next edition keeps this: re-read the CFP's author-identification
  paragraph every cycle.

## Three obligations that are new in 2027

1. **Public posting.** The organizers make every submitted paper publicly available, and
   authors must consent in HotCRP — so a submission is also a publication decision
   for all coauthors (and for any patent or embargo question). Posting on arXiv, ECCC or
   ePrint as well is recommended, not required.
2. **Author video.** A 20-30 minute recording, presented by at least one listed author who
   is visible in it, uploaded to HotCRP two weeks after the paper deadline. Without it the
   paper is treated as **withdrawn**. It must not add claims, fix an error, or supply a
   missing proof; the author, not an AI tool, must present; it is not made public. The
   instructions allow reviewers to reject a paper on a poor talk alone.
3. **AI methodology statement.** Substantive generative-AI use must be disclosed in a
   statement at the end of the paper naming the tool and the affected parts; copy-editing
   of your own text is exempt. Authors also consent to reviewers using LLMs on the
   public submission.

## SIGACT prior/simultaneous-publication policy

The 2027 CFP applies SIGACT's standing rule: work already published, or scheduled
to appear before the conference (for STOC 2027: prior to July 2027), in another
conference proceedings or a journal is ineligible, and simultaneous submission to
such venues is barred. The stated exception is publication in **Science or
Nature**. arXiv and ECCC preprints do not count as prior publication.

## Desk-risk and damage triage

| Finding at upload time | Consequence at STOC | Can it be repaired after the deadline? |
|---|---|---|
| Main theorem stated only after page 12 | Committee may never register the result | No — the guaranteed-read window is fixed |
| Names or affiliations missing (STOC 2027) | Violates the author-identification rule | No |
| No video by the video deadline (STOC 2027) | Paper considered withdrawn | No |
| Sixth submission by one author (STOC 2027) | Over the five-submission limit | No |
| Simultaneous submission to SODA/FOCS/a journal | Policy violation; rejection at both ends | No |
| Missing table of contents | Loses a guaranteed-read surface; sloppy signal | No |
| Font/margin shrinking to fake density | Read as circumventing the reading contract | No |
| Overloaded notation, no overview section | Survives, but converts reviewers to skeptics | Only before the deadline |

## Deadline-week sequence

1. Freeze all theorem statements and check each appears within the twelve pages after the title page.
2. Rebuild the table of contents so section titles narrate the proof strategy.
3. Confirm the author block, affiliations, the per-author submission count, and every
   coauthor's consent to public posting (STOC 2027).
4. Verify the abstract in HotCRP matches the PDF abstract exactly.
5. If the cycle offers the opt-in automated pre-submission feedback (STOC 2027 used
   Google DeepReview, one review per registered submission, visible to authors only),
   decide deliberately — it needs an essentially finished paper before the deadline.
6. Upload a day ahead. STOC 2027 used an AoE deadline; STOC 2026 used 4:59pm US-Eastern,
   so check the clock as well as the date.
7. Book the video recording for the following week. For STOC 2027 the official pages
   disagreed on its date (CFP header and conference page: November 17; CFP dates list and
   video instructions: November 16) — work to the earlier one.

## What the portal itself will ask

Beyond the PDF, the HotCRP form has its own fields, and mismatches between form
and PDF are chair-visible:

- Title and abstract entered on the form must match the PDF; the form abstract
  is what PC members read while bidding, so it does the first-impression work.
- Topic selections drive assignment — choose the sub-areas whose reviewers you
  actually want, not every box that vaguely applies.
- Conflicts of interest against PC members must be complete and honest;
  under-declaring is an integrity problem, over-declaring shrinks your
  qualified-reviewer pool.
- Author list and order are entered on the form and, in 2027, visible to reviewers;
  settle them before submitting; the CFP describes no process for changing authors later.

## Habits from other venues that break here

| Imported habit | Why it fails at STOC |
|---|---|
| Two-column conference template | Wrong format; the submission stage wants loose single-column 11-point |
| Deferring all proofs to a "supplementary file" | No such channel exists; one PDF carries everything |
| Waiting for the rebuttal to clarify | There is no rebuttal (`stoc-author-response`) |
| Anonymizing by reflex | STOC 2027 requires names and affiliations |
| Assuming last year's clock | 2026 closed at 4:59pm US-Eastern, 2027 at 11:59pm AoE |
| "Paper in, we are done" | STOC 2027 has a second, binding video deadline two weeks later |

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue stoc-skills   # from a clone of the AJS repository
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
[STOC readiness] Ready / Needs fixes / Not ready
[Guaranteed-read audit] <theorems or claims currently outside abstract/ToC/first 12 pages>
[Authorship findings] <names/affiliations present, submission count per author, posting consent>
[Video] recorded / scheduled / missing, against the earlier of the published dates
[AI methodology statement] present / not needed / missing
[Policy findings] <prior/simultaneous-publication conflicts>
[Fix order] <ordered actions before the November deadline>
```
