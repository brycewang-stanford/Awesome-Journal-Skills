---
name: hri-submission
description: Use when auditing an ACM/IEEE HRI full-paper submission for PCS readiness — the mandatory abstract-then-paper two-step deadline, choosing the correct one of the five tracks, the 8-page acmart sigconf format, the double-blind sweep across PDF and video, the human-participants ethics acknowledgment, and desk-reject triage before the AoE cutoff.
---

# HRI Submission

Run this audit before uploading to **PCS** (Precision Conference Solutions), HRI's submission
portal. HRI full papers are highly selective, double-blind, and reviewed by a track-specific
subcommittee, so the submission mechanics — track choice, the two-step deadline, anonymization
across the PDF *and the video* — decide whether the paper is even reviewed. Every number below was
read from the HRI 2027 full-papers call on 2026-12-27 (see `resources/official-source-map.md`). That
call has closed, and no HRI 2028 call is published yet, so reopen the live call first.

## The two-step deadline

HRI separates **abstract registration** from **paper submission**, and both are AoE:

- **Abstract deadline (HRI 2027: September 11, 2026)** — required for *every* full paper, a week
  early. Title, abstract, and author list must be complete: obvious placeholders are deleted. You also
  name a **track** and an optional second choice. Miss it and the PDF is not accepted later.
- **Paper deadline (HRI 2027: September 18, 2026)** — confirm the track and upload the anonymized PDF, supplement, and video.

Register the *real* title and abstract and the *right* track — the abstract and track drive who
reviews you, and a mismatch weakens your subcommittee fit before anyone reads the paper.

## Choose the correct track

Full papers enter **exactly one** of five tracks, each a distinct contribution type reviewed by its
own subcommittee: **User Studies · Technical · Design · Theory and Methods · Systems** (User Studies
is typically largest and may be split). Pick by your **primary contribution**, not your topic;
reproducibility studies go to **User Studies**. A design paper judged as a user study (or vice
versa) is marked down for a study it never claimed. See `hri-topic-selection` for the routing.

## Format and page budget

- **ACM `acmart` with the `sigconf` class option**, double column, US letter, PDF. The call warns
  against the SIGCHI format and against `manuscript,screen,review`, which the ACM Overleaf project sets
  by default. Remove the author block for review.
- **Page budget: up to 8 pages**, including figures, **excluding references**. Over-length
  (excluding references) is a stated desk-reject ground.
- **Accessibility:** the call asks for a text description of every figure, real tables and equations
  (not images), and distinctions that do not depend on colour alone.
- Margins, fonts, and spacing are fixed by the template; recover space by **editorial compression**,
  not template tampering (a formatting alteration is itself a desk-reject risk).

## Double-blind sweep (PDF *and* video)

HRI review is **double-blind**, and every aspect of the submission must be anonymized —
**including the video and data**, the leak surface authors most often forget:

```bash
# PDF metadata and identity leaks
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'our (lab|group|university)|@[a-z0-9.]*\.edu|acknowledg|grant #' | head
# Supplement / artifact archive
unzip -l supplement.zip | grep -Ei '/home/|/Users/|\.git/|\.DS_Store' | head
# Video: check container metadata for author/tool/location tags
ffprobe -hide_banner video.mp4 2>&1 | grep -Ei 'title|author|comment|location' | head
```

HRI-specific leaks to hunt manually: **lab logos and institutional attire** in images or video, an
**institution name** in the text or an IRB statement (write "a university campus"), a
first-person self-citation, a personal-domain data link, and named acknowledgments/grants. Blur or
mute team members in the video and use an anonymizing archive view *before* upload (see
`hri-supplementary`, `hri-reproducibility`). Pictures of the **robot and the study setup generally do
not need anonymizing, even if the robot identifies your group**. Keep citations to your own work, in
the third person. HRI also asks authors **not to post the paper online (own site, arXiv) until the
final notification date**.

## Human-participants acknowledgment

By submitting you accept ACM's **Policy on Research Involving Human Participants and Subjects**:

- Include an **ethical approval statement** (anonymized), or explain why there was no review. HRI 2027
  requires it in the paper. Report **informed consent**, and assent for children; justify and debrief any **deception** (common with Wizard-of-Oz or staged failures).
- Report demographics and sampling, data collection and analysis, the environment, any Wizard-of-Oz
  setup, and the robot's platform and autonomy (see `hri-experiments`).
- **AI use:** writing help needs no disclosure; AI used in the research goes in the methods section. A
  paper that is primarily AI-generated can be desk-rejected.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Body over 8 pages (excl. refs) | Desk-reject-grade | Cut; an appendix may not be used to get around the limit |
| Appendix inside the main PDF, or extra analyses/results in a supplement | Desk-reject-grade | Move instruments and apparatus to a separate file; put results in the 8 pages or drop them |
| Template altered (margins/font) | Desk-reject risk | Recompile clean `acmart`, recover space editorially |
| Identity leak in PDF, video, data, or archive | Anonymity violation | Re-anonymize and re-host; blur/mute the video |
| Abstract/track not registered by the earlier date | No submission slot exists | Nothing fixes this post-AoE — calendar it now |
| Wrong track for the contribution | Weak subcommittee fit | Re-declare track at abstract time; write to the contribution type |
| Participants but no IRB/consent statement | Ethics exposure + scored down | Add the (anonymized) ethics + consent statement |
| No video for an embodied-interaction study | Allowed (videos are "not mandatory"), but the interaction may stay unclear | Add an anonymized video of at most 3 minutes if it helps |
| Paper posted on arXiv or a lab page before notification | Against the HRI request | Hold the posting until the final notification |

## Final-week order of operations

1. Freeze the study and results early; only the writing should churn near the deadline.
2. Register the abstract, authors, and **track** well before the abstract cutoff.
3. Produce and **anonymize the video** and supplement; host any archive behind an anonymizing view.
4. Run the mechanical anonymity checks on the **final** PDF, video, data, and archive — not drafts.
5. Fill every PCS field (track, subject areas, conflicts for every coauthor's institution and recent
   collaborators) a day early; late conflicts are the classic midnight failure.
6. Re-download the uploaded PDF and re-open the uploaded video cold to confirm they are the files you
   meant and that the video plays.

## Reverify each cycle

- The abstract/paper two-step and its dates; the template class option.
- The track list and how User Studies is split; the page budget.
- Video limits (HRI 2027: 3 minutes, 300 MB, MPG/MPEG/MP4; HRI 2026 allowed 1 minute and 100 MB) and
  the AI policy.
- Authors are expected to review 3-4 papers per submission; plan who does it.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue hri-skills   # from a clone of the AJS repository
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
[HRI submission status] ready / blocked / needs work
[Abstract+track] title/authors/track locked by the earlier deadline? yes/no · track: <one of five>
[Format] pages (body incl. figures / refs) · acmart sigconf compliance
[Anonymity] PDF/video/data/archive clean / leaks: <where>
[Ethics] IRB/consent statement present (anonymized)?
[Video] optional; if used, anonymized, playable, ≤ 3 min, ≤ 300 MB?
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
