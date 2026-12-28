---
name: aamas-submission
description: Use when auditing an AAMAS main-track submission for OpenReview readiness, the 8-page-plus-references limit, the Proceedings-versus-Findings option, the reciprocal-reviewer duty, double-blind anonymity, the supplementary zip cap, track fit across the AAAI/JAAMAS/Blue Sky tracks, dual-submission rules, and desk-reject triggers before upload.
---

# AAMAS Submission

Use this for an AAMAS submission audit. Reopen the current-edition Call for Papers, submission
instructions, important-dates page, and OpenReview group before giving deadline-ready advice;
AAMAS rotates hosts yearly and the host page may block automated fetches.

## Pick the track first

AAMAS is a multi-track conference, and choosing the wrong one is a silent rejection.

- Main Technical Track: original agents/multiagent research, submitted as a full-length paper.
  AAMAS 2027 has **no extended abstracts**; papers not selected for the Proceedings are considered
  for the archival Findings of AAMAS 2027 unless the authors opt out in the form.
- AAAI Fast Track (2027 rules): a paper not accepted at the AAAI-27 main track whose human
  reviewers all rated it 5 or higher. One PDF: original submission, all reviews, the revised paper
  in AAMAS format with changes highlighted, a response of at most two pages, and a relevance
  statement.
- JAAMAS Track: in 2026, a 2-page extended abstract (plus one page of references) of a JAAMAS
  article accepted or published in the 12 months before the notification date. No 2027 call was
  posted as of 2026-12-27.
- Blue Sky Ideas, Demo, Competitions: visionary positions, live systems, and contests, each
  with its own page rule and deadline.

## Submission audit

- Confirm the target is the intended AAMAS track, not a workshop, tutorial, or a neighbor
  conference sharing the deadline season.
- Verify OpenReview profiles, coauthor list, conflicts, subject-area keywords, title, and the
  short plain-text abstract that is due before the paper deadline.
- Apply the current style file with no margin, spacing, or font hacks. AAMAS 2027 main-track
  papers are at most 8 pages **plus any number of reference pages**; LaTeX is mandatory, and an
  appendix inside the PDF counts toward the 8 pages.
- Decide the Findings option deliberately: Findings papers are full-length, archival and citable,
  so opt out in the form if you would rather resubmit elsewhere.
- Name a qualified author as reciprocal reviewer (or declare an exemption) by the abstract
  deadline, and have them accept the invitation by the paper deadline; otherwise the paper may be
  desk-rejected.
- If AI helped create hypotheses or methodology, give the prompt, tool and version in the paper or
  supplement. AI tools cannot be authors.
- Package supplementary material as one zip within the current cap (25 MB in 2026 and 2027).
- Enforce double-blind anonymity: compile with the class's `anonymous` option, which puts the
  submission number in place of author names, remove acknowledgements, and strip identifying metadata, paths, and
  repository owners from the PDF, code, and supplement.
- Check the dual-submission and prior-publication rules for the chosen track before upload.

## Blocking risks

- Late abstract or paper upload against an AoE deadline.
- Overlength main text, including an appendix that pushes the PDF past 8 pages.
- No reciprocal reviewer accepted and no valid exemption declared.
- Identity leak in the PDF, supplement, code paths, or metadata.
- Supplement zip over the size cap or in a rejected format.
- Wrong track, or a concurrent archival submission the track forbids.
- An interaction claim with no multiagent evidence, or weak opponent/baseline coverage.

## Desk-reject and triage table

| Trigger | Severity at AAMAS | Repair window |
|---|---|---|
| Overlength 8-page body | Desk reject | None after the deadline |
| Style-file tampering | Desk reject or chair flag | None |
| Author identity leak in PDF or code | Desk reject | None |
| Wrong track (e.g. AAAI-Track rules unmet) | Return without review | Only before that track's deadline |
| Interaction claim without multiagent experiment | Review-stage damage | Fixable only before the deadline |

## Final-week sequence for a MARL-plus-theory paper

1. Freeze the game definition, agent objectives, and any equilibrium claims; reviewers
   cross-reference them.
2. Regenerate every learning curve and payoff table from seeded scripts so PDF and supplement
   cannot diverge.
3. Confirm the opponent/population set and evaluation protocol are stated in the body, not
   buried in the appendix.
4. Strip PDF metadata, notebook authorship, and repository owner strings from the supplement.
5. Confirm the OpenReview abstract matches the PDF abstract exactly, and the track is correct.

## Format anchors

- AAMAS uses a two-column proceedings layout; wide algorithm blocks, extensive-form game
  figures, and multi-panel learning curves that fit a one-column draft routinely overflow, so
  compress early rather than on deadline night.
- The page and supplement numbers above describe the 2027 cycle; treat every value as
  provisional and recheck the current CFP before relying on it.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue aamas-skills   # from a clone of the AJS repository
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
[AAMAS readiness] Ready / Needs fixes / Not ready
[Track] main (Findings opt-in/opt-out) / AAAI / JAAMAS / Blue Sky / Demo / Competitions
[Blocking checks] <OpenReview/page/anonymity/supplement/track/dual-submission>
[Interaction-evidence risk] <one issue about the multiagent claim>
[Desk-reject risk] <one issue>
[Fix order] <ordered fixes before submission>
```
