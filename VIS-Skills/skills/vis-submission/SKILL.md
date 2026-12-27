---
name: vis-submission
description: Use when auditing an IEEE VIS full-paper submission for PCS readiness, covering the abstract-then-paper two-deadline structure under the VGTC society, the IEEE VGTC/TVCG 9+2 page budget, author-optional double-blind anonymization, the supplemental-material one-week window, and desk-reject triage before the AoE cutoff for a paper that will publish in IEEE TVCG.
---

# VIS Submission

Run this audit before uploading to the **Precision Conference System (PCS)**. IEEE VIS full papers
are published as **journal articles in IEEE TVCG**, so the submission is judged at a journal bar
even though it also earns a conference slot. Every number below was read from the **IEEE VIS 2027**
(Chicago, 7-12 November 2027) Call for Papers and Paper Submission Guidelines on `ieeevis.org` on
2026-12-27 (see `resources/official-source-map.md`). Reopen the live call before you act on a date.

## The two-deadline structure (abstract, then paper)

VIS separates the **abstract** deadline from the **full-paper** deadline, and all cutoffs are 23:59 AoE:

- **Abstract (VIS 2027: 21 March 2027, mandatory)** registers title, abstract, the complete author
  list, area, and reviewer expertise descriptors. The **author list must be complete at this point**,
  even for an anonymized paper — you cannot add authors after it, nor after acceptance. A paper with
  no registered abstract is not considered. The abstract also drives area routing and bidding.
- **Full paper (VIS 2027: 31 March 2027)** uploads the PDF, including any appendix you want in the
  same file. The 2027 guidelines still allow minor edits to title, abstract, and **author order**
  during reviewing, especially when reviewers ask; do not read that as time to rewrite the paper.
- **Supplemental material (VIS 2027: 7 April 2027)** has its own later window — one extra week to
  finish and properly anonymize videos, data, and code. After it, do not alter the material, even
  where it is hosted externally. Do not treat it as extra time for the paper itself.

Register the abstract with the *real* title and area, not a placeholder — misrouting to the wrong
of the six areas puts your paper in front of the wrong Area Paper Chair and reviewer pool.

## PCS mechanics

In PCS, at the top of the Submissions tab select society **VGTC**, conference **VIS 2027**, track
**VIS 2027 Full Papers**. Getting the society/track wrong files your paper against a sibling VGTC
venue (VR, ISMAR) or the wrong track. Fill conflicts, the primary area, and the reviewer
expertise descriptors carefully — they determine your reviewers. Three form items to settle early:

- **Reviewer expertise descriptors** (called "keywords" until 2026): tick what a *reviewer* of the
  paper needs to know, not every topic the paper touches.
- **Volunteer-reviewer slot (new in 2027):** each paper is encouraged to nominate one of its authors
  as an external reviewer — someone who has authored VIS papers and is neither on the PC nor a junior
  reviewer. The guidelines state no penalty for leaving it empty.
- **Suggested external reviewers (optional):** 1-3 unconflicted people, each with e-mail, website, and
  a reason. Never contact them about the submission; PC, APC, and OPC members are not eligible.

## Format and page budget

- **TVCG Journal Track template (IEEE VGTC)**, unmodified and in its current release, linked from
  `tc.computer.org/vgtc/publications/journal/` (LaTeX at `github.com/ieeevgtc/tvcg-journal-latex`,
  plus Word and Typst versions). The VGTC *conference* template is for short papers only. Not
  `acmart`, and not a generic two-column IEEEtran habit carried from another IEEE venue.
- **Page budget (VIS 2027):** **up to 9 pages of content** plus **up to 2 further pages** for
  references, the Supplemental Materials Index, and figure credits — the "9+2" budget, 11 pages in
  all. Figures, tables, and text all count toward the 9; nothing decision-critical can hide on the
  last two pages. References may exceed 2 pages if the paper stays within 11; beyond 11 needs a
  justification and TVCG approval, so write to the OPCs first.
- **Acknowledgements and the optional author contribution statement** also live on those two pages but
  stay **hidden during review**; reserve the space for them now. The contribution statement is a 2027
  pilot, covers human authors only, and is not where AI use is disclosed.
- **DOIs (required in 2027):** every reference that has a DOI must show it, hyperlinked (short DOIs are
  fine). Papers missing a substantial number of DOIs may be desk rejected. In LaTeX use one of the
  template's `hyperref` BibTeX styles.
- **Supplemental Materials Index (new in 2027):** a short section on the two extra pages with links
  and a one-line description of each item — never the material itself. Anonymize the links if you
  submit double-blind.
- **Appendices:** may be appended to the main PDF *after* page 11 (not counted, due with the paper on
  31 March), or uploaded separately by 7 April; each submitted file is capped at **300 MB**.
- Margins, font, and columns are fixed by the template; recover space by editorial compression, not
  by shrinking the template.

## Author-optional double-blind sweep

VIS runs **author-optional double-blind** review: anonymizing is not strictly required, but for
most paper types it is good scientific practice and **strongly recommended** — and once you opt in,
the anonymization must be clean. Because visualization papers lean on systems, demos, videos, and
open-source releases, the leak surface is wide:

```bash
# Mechanical pass on the submission PDF and any supplemental archive
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|osf\.io|youtu|acknowledg|grant|our (tool|system|lab)' | head
grep -rniE 'university|@[a-z0-9.]+\.edu|lab name|project url' supplemental/ | head
```

The VIS-specific leaks: a system named after your lab, a demo screenshot showing a username or an
institutional URL, a supplemental video with a spoken affiliation or a visible desktop, a live
GitHub/OSF link that discloses authorship, and a teaser figure watermarked with a project site.
Re-host code, data, and video behind an anonymizing location before upload if you are submitting
double-blind.

## Open practices at submission time

- If your contribution is a technique, system, study, or dataset, prepare the **open materials**
  now (anonymized for review): code, data, stimuli, analysis scripts, and a supplemental video.
- Preregistration, if your study used it, should be cited (anonymously) — it strengthens an
  empirical claim. The VIS 2027 Open Practices page does not list it, so the paper must carry it.
- Cache anything you cannot regenerate (model outputs, crowd-study responses) before the deadline.

## Generative-AI disclosure (rewritten for 2027)

AI tools may be used if disclosed; editing and grammar use is exempt. The disclosure has two moments:

```text
[At review]      put the detail in the SUPPLEMENTAL materials:
                 - AI that produced major research contributions (the software presented, the
                   analysis pipeline, conclusions drawn from data)
                 - EVERY figure, image, or video generated or edited with AI
                 - ideally prompts, agent/skill files, chat histories (anonymized), or a line
                   saying why they cannot be shared
                 and say so in the PAPER too when AI is integral to the method or contribution
[At publication] a statement in the acknowledgements; VIS suggests: "AI was used in the creation of
                 this paper, see the Supplemental materials for more information."
```

The authors answer for the accuracy of AI-assisted citations, methods, and text. The 2026 wording
(name the system and the sections in the paper) no longer describes where VIS wants the detail.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Content over 9 pages | Desk-reject-grade | Cut or move to supplemental; the 2 extra pages do not absorb body text |
| Many references without DOIs | Named desk-reject ground (2027) | Add hyperlinked DOIs to every entry that has one |
| AI-made figure or AI-built analysis not disclosed | Policy breach | Add the disclosure to the supplement, and to the paper if integral |
| Template altered (margins, shrunk font, wrong class) | Named desk-reject ground | Recompile with the clean VGTC template; recover space editorially |
| Author added after the abstract deadline | Not permitted | Nothing fixes this post-abstract; finalize authorship before 21 March 2027 |
| Identity leak in a double-blind PDF, video, or repo link | Anonymity violation | Re-anonymize and re-host; scrub PDF and video metadata |
| Supplemental video unplayable / wrong codec | Reviewers cannot assess it | Re-encode to a widely playable format before the supplemental deadline |
| Same or similar work under review at another venue | Strictly forbidden; rejected early in review | Withdraw one before submitting |

## Final-week order of operations

1. Freeze the paper's argument early; the abstract you register must match the final paper.
2. Submit the abstract with final authors, primary area, and expertise descriptors before the abstract cutoff.
3. Build and anonymize the supplemental package (video, code, data) for its own later deadline.
4. Run the mechanical anonymity checks on the *final* PDF and *final* supplemental archive.
5. Confirm PCS society/conference/track selection and every conflict a day early.
6. Re-download the uploaded PDF and view it cold to confirm it is the file you meant.

## Reverify each cycle

- The abstract/paper/supplemental dates and the second-round timeline.
- The page budget and which VGTC/TVCG template revision is required.
- Whether double-blind is optional or mandatory this year, and the anonymization guidance.
- Dual-submission wording, the generative-AI disclosure rules, and whether author contribution
  statements become mandatory after the 2027 pilot.
- Human-participant studies: state IRB/ethics approval (or exemption) and informed consent; at
  submission the statement may be anonymized. Not a desk-reject ground in 2027, but checked at
  acceptance.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue vis-skills   # from a clone of the AJS repository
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
[VIS submission status] ready / blocked / needs work
[Abstract] title/authors/area/descriptors registered by the abstract deadline? yes/no
[PCS] society VGTC / VIS 2027 / Full Papers track selected? conflicts complete?
[Format] pages used (content/extra), TVCG template compliance, DOIs complete, Supplemental Materials Index
[AI use] disclosed in the supplement (and in the paper if integral)? yes/no/none used
[Anonymity] double-blind? clean / leaks: <where, incl. video/repo>
[Open materials] code/data/video prepared and anonymized? yes/no
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
