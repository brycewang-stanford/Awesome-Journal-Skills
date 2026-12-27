---
name: ylj-submission
description: Use when running the final pre-submission preflight for The Yale Law Journal (YLJ) via its own online author portal — track selection, anonymization, word/length caps, Bluebook readiness, and required materials. Final checks; it does not draft content.
---

# Submission Preflight (ylj-submission)

The last check before uploading to **YLJ's own online submission system** (not Scholastica/ExpressO).
YLJ review is **anonymized**, so the most common avoidable failure is leaving identity cues in the
manuscript. The rules below are the **Volume 136** rules, read 2026-12-27. **Volume 136 is
closed; Volume 137 opens in early 2027** and may change them, so re-check the submissions page first.

## When to trigger

- "Submitting this week" — last pass before upload
- Unsure what the YLJ portal expects vs. the rest of your Scholastica slate
- Confirming the track's encouraged caps are met and the piece is anonymized

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** The Yale Law Journal Company, Inc., affiliated with Yale Law School;
  **student-edited**, **not peer-reviewed**.
- **Portal:** YLJ's **own online author submission system** — YLJ does **not** accept pieces through
  Scholastica/ExpressO (检索于 2026-12-27；以官网为准).
- **Review model:** **anonymized** — the Articles & Essays Committee reads without author name,
  affiliation, or prior publications.
- **Tracks & encouraged length (incl. footnotes):** **Article < 25,000 words** (~50 Journal pages);
  **Essay < 15,000 words** (~30 pages); **Book Review < 10,000 words**; **Forum 6,000–10,000
  words**. Over-length weighs significantly against acceptance. Student limits are hard: first-time
  **Note** ≤ 20,000 words, first-time **Comment** 4,000–8,000 words (检索于 2026-12-27；以官网为准).
- **Features are solicitation-only** — YLJ no longer accepts Features submissions.
- **Abstract:** a short abstract is required for general submissions (no word limit stated); ≤ 100 words for
  student Notes.
- **Disclosure file (required):** one supplementary document titled **"[SUBMISSION
  TITLE]_DISCLOSURES"** covering conflicts of interest (including funders and related litigation), underlying
  data, IRB approval, and a brief **AI-usage** statement (research, drafting/editing, which tools). Student
  Notes and Comments differ: one supplementary PDF with the Statement of Originality, any earlier Feedback
  Letters and resubmission memoranda, and conflict/data/IRB disclosures where applicable.
- **Empirical pieces:** data, replication code and README uploaded to YLJ's **Dataverse within 48 hours** of
  submission, or a waiver explaining why not; non-reproducible results can be refused.
- **AI policy:** AI use is not a per se negative, but unverified citations and unattributed AI text are
  forbidden; for accepted Volume 136 pieces, violations can cost the publication offer.
- **Eligibility:** no Articles or Essays by anyone who was a Yale Law J.D. or M.S.L. student at any time during
  the volume's submission window.
- **Style:** **Bluebook** (The Bluebook: A Uniform System of Citation, 22d ed. 2025) plus the Journal's own citation
  requirements; quotations need quotation marks + pinpoint cites.
- **Fee:** YLJ's submissions page and guidelines **mention no submission fee or APC**, but do not expressly
  say there is none; no Scholastica/ExpressO fee attaches to its own intake (read 2026-12-27; 以官网为准).
- **Leadership:** led by an **annually-elected student Editor-in-Chief**; the masthead **rotates each
  volume** (current: Volume 136, 2026–2027, EiC **Shyam Madhani**, who signs YLJ's October 2026 AI-policy
  announcement with that title) — **re-check the live masthead** before relying
  on any EiC name.

## Preflight checklist

### Track & length
- [ ] Track chosen; submit as Essay *or* Article to help the Committee assess it
- [ ] Encouraged word cap met (Article < 25k / Essay < 15k / Book Review < 10k / Forum 6k–10k, incl. footnotes)
- [ ] (Students) First-time limits met (Note ≤ 20k / Comment 4k–8k) — out-of-range pieces are not reviewed

### Anonymization
- [ ] No author name, affiliation, or acknowledgments in the manuscript
- [ ] No self-identifying references ("as I argued in…") that reveal authorship
- [ ] Prior-publication / prestige cues removed (review is name-blind)
- [ ] File metadata (document properties, comments) **and file name** stripped of identity — if your name
      appears anywhere in the file, YLJ will not consider it

### Apparatus & format
- [ ] Footnotes complete; Bluebook form correct; pinpoints present (see `ylj-sources-and-bluebook`)
- [ ] Quotations marked + pinpointed; paraphrase cited; alterations flagged
- [ ] Manuscript is near-final and source-pull-ready (see `ylj-student-editor-review`)

### Portal & materials
- [ ] Submitting through the **YLJ author portal**, not Scholastica
- [ ] Short abstract prepared
- [ ] **[TITLE]_DISCLOSURES** file ready: conflicts, data, IRB, AI use (upload as a supplementary file)
- [ ] (Students, instead of the line above) Single supplementary PDF: Statement of Originality + disclosures
- [ ] Empirical piece: Dataverse upload ready (within 48 hours), or waiver written
- [ ] Exclusive-submission option considered (≥ 10 days)
- [ ] Current-volume guidelines PDF or live submissions page checked; date and file/page noted
- [ ] Expedite (if any) filed in the YLJ portal — no queue priority expected (see `ylj-placement-strategy`)

## Gate decision

Classify the submission before upload:

- **STOP** if identity cues remain, file metadata is dirty, the manuscript is materially over the
  encouraged cap without a deliberate reason, or any load-bearing citation fails existence/support.
- **HOLD** if the current-volume guidelines PDF, portal fields, or fee/window status have not been
  checked on the live YLJ page this cycle.
- **GO** only when track, length, anonymization, footnote apparatus, portal path, and expedite handling
  are all confirmed.

Record the evidence packet in a short note: track, word count including footnotes, live guideline page
or PDF checked, anonymization sweep result, cite-check status, and any expedite deadline.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue yale-law-journal-skills   # from a clone of the AJS repository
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

## Anti-patterns

- Sending YLJ through Scholastica/ExpressO and assuming it was received
- Leaving author name/affiliation/acknowledgments or file-metadata identity cues (breaks anonymization)
- Submitting an over-length piece (length weighs against acceptance)
- Uploading with an incomplete footnote apparatus, planning to finish cites later
- Uploading without the single disclosures file (conflicts / data / IRB / AI)

## Output format

```
【Track】Article / Essay / Book Review / Note / Comment / Forum (cap met? Y/N)
【Disclosures】conflicts + data + IRB + AI in one file? [Y/N]
【Anonymized】text + self-refs + metadata clean? [Y/N]
【Apparatus】Bluebook + pinpoints + quotations marked? [Y/N]
【Portal】submitting via YLJ's own system (not Scholastica)? [Y/N]
【Expedite】filed in YLJ portal (no priority)? [Y/N or N/A]
【Gate】GO / HOLD / STOP — blocker if any
【Evidence】guidelines page/PDF checked + word count incl. footnotes + cite-check status
【Next】await decision → ylj-revision-and-editing on acceptance
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — the printable preflight checklist
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official YLJ portal/length/style facts
