---
name: interspeech-submission
description: Use when auditing an INTERSPEECH submission before the paper deadline — the strict 4-page-plus-2 format (8 + 2 for Long Papers), the mandatory LaTeX kit, .bib upload and Generative AI Use Disclosure section, double-anonymous rules and preprint policy, the two-first-author-papers cap, the reviewing duty, scientific-area and metadata choices, the post-deadline paper-update window, dual-submission policy, and the desk-reject triggers specific to ISCA's flagship.
---

# INTERSPEECH Submission

Run this audit against the live author pages (Interspeech 2027: interspeech2027.org →
For Authors → Prepare a Submission, Interspeech Policy, Submit a Paper), not against memory.
Interspeech re-issues its paper kit every cycle, and the format police here are unusually strict
because the whole review pipeline assumes a uniform 4-page object.

## New in 2027: check these first

Read on the official author pages and paper kit on 2026-12-27. Each one can sink the paper on its own:

| Rule (Interspeech 2027) | Consequence |
|---|---|
| Use the **2027 LaTeX kit** (`Interspeech27.cls`); the Word template is withdrawn | Automatic desk rejection |
| Include a section titled **"Generative AI Use Disclosure"** before the references, stating use *or non-use* | Automatic desk rejection if missing |
| Upload the **.bib file** with all references alongside the PDF | Required part of the submission |
| At most **two first-author papers** per author, Main and Industry tracks counted together | All of that author's submissions rejected |
| If any co-author meets ISCA's reviewer criteria, at least one must **review** and finish the assigned load | Paper rejected |
| **Author list frozen at the deadline**, including for the camera-ready | No later additions or removals |

## The format contract

The regular Interspeech 2027 paper is **4 pages of content in two columns, plus 2
additional pages restricted to the generative-AI use disclosure, references and
acknowledgments** — 6 pages at most, and acknowledgments only at camera-ready. Those items may
start earlier if space permits, but no other content goes on pages 5–6. Consequences worth
internalizing:

- There is no appendix escape hatch: an appendix is allowed but counts inside the 4 pages (8 for
  Long Papers). Whatever reviewers must see lives there.
- Figures compete directly with argument; every plot must earn its column-inches.
- The Long Paper track (introduced in 2026, continued in 2027: 8 pages + 2, targeted
  acceptance below 30%) has its own rules — and the same work may not be submitted
  as both a long and a regular paper (rejected without review). Special Sessions and Challenges
  take regular papers only.
- The new **Industry Track** (same dates, 4 + 2 pages, deadline 23:59 AoE) needs at least one author
  with an industry affiliation when the work was done; submitting to it and the main track is a desk
  rejection in both.
- **Abstract: at most 1,000 characters**, no citations, identical in the PDF and the form (no LaTeX
  code in the form).
- At most **20 names** in the author list.
- Start from a fresh copy of the 2027 kit (conference site ZIP or Overleaf) and leave fonts,
  margins, and line spacing untouched: A4, 9 pt text, 8 pt references, no page numbers. References
  use `IEEEtran` from one .bib file; a manual `thebibliography` is not allowed. The PDF must be
  searchable, unprotected, and have all fonts embedded.

## Anonymity: what changed

Interspeech runs double-anonymous review. In 2025 the policy included an **anonymity
period** (no non-anonymized posting from one month before the deadline until
decisions); 2026 dropped it, and the **Interspeech 2027 Policy also has no anonymity
period**. Posting a preprint is allowed, with a note that the paper was submitted for
review to Interspeech; blog posts and press releases follow the same rule. The submission
itself must reveal nothing: papers that identify their authors are rejected without
review. Audit for:

- Author names, affiliations, grant numbers, and any acknowledgments (camera-ready only).
- Demo and repository links that resolve to identifiable accounts — speech papers
  leak identity through audio-sample pages more than through text.
- Self-citation phrasing ("our previous system [3]") and dataset names that only one
  lab could hold.
- PDF metadata and embedded fonts carrying usernames.

## The paper-update window (Interspeech's oddest mechanic)

Interspeech allows the PDF to be **revised for a short window after the submission
deadline** — in 2027, submissions close 9 February and paper updates are accepted
until 16 February (2026: 25 February → 4 March). The 2027 author pages give the date but do not state
what may change (read 2026-12-28): in 2026 only the PDF, media files, title and abstract could be updated,
with topics and authors frozen, and in 2027 the author list is frozen at the deadline. Plan for it deliberately:

| Days after deadline | Sanctioned use of the update window |
|---|---|
| 0–2 | Full-team proofread of the actually-submitted PDF |
| 2–5 | Fix typos, broken references, figure glitches, overfull boxes |
| 5–close | One final upload; verify the portal shows the new checksum/version |

Do not treat the window as a deadline extension for experiments — reviewers may be
bidding on the metadata you froze, and wholesale content swaps invite chair scrutiny.

## Metadata and area selection

- The scientific area you pick routes the paper to its reviewer pool; choose for the
  claim, not the method (see `interspeech-topic-selection`).
- Abstract in CMT must match the PDF abstract; it is what reviewers bid on.
- Declare all authors at submission — in 2027 the list cannot change after the deadline, not even
  at camera-ready.
- Answer dual-submission questions honestly: the same work may not sit under review
  at another conference or journal simultaneously.

## Desk-reject triggers observed at this venue

- Any template other than the 2027 LaTeX kit, including Word.
- No "Generative AI Use Disclosure" section, even if no generative AI was used.
- More than two first-author papers from one author across Main and Industry tracks.
- Pages 5–6 containing anything beyond the AI-use disclosure, references and acknowledgments.
- A paper "entirely developed or written by AI" or citing a non-existing reference —
  explicit 2027 desk-reject triggers; resolve every reference against a real record.
- The same work submitted as both a long and a regular paper.
- Template tampering (margin, font, or line-spacing tricks).
- Identity leakage anywhere in the PDF or linked material.
- Posting a de-anonymized preprint where the cycle forbids it (2025 did; 2026 and 2027 do not).
- Missing mandatory metadata fields or an invalid PDF at the CMT cutoff.

## Final 72 hours, in order

1. Rebuild the PDF from a clean clone of the 2027 kit in review mode (`\documentclass{Interspeech27}`);
   check page count, embedded fonts, and that the .bib resolves.
2. Anonymity sweep: text, links, metadata, audio-demo pages, repo history.
3. Freeze metadata early on CMT — the portal slows near the cutoff.
4. Upload, download what CMT stored, and read *that* file end to end.
5. Diary the paper-update close date for the sanctioned typo pass.

## Portal field audit (CMT in 2027; link and form fields not yet published), one by one

Portal fields outlive the PDF — the Archive entry, review assignment, and
program are generated from them:

- **Title**: identical to the PDF, punctuation included; treat it as final at the
  deadline (2026 still allowed title and abstract edits in the update window; the 2027
  pages do not say).
- **Abstract**: paste from the PDF source, not from an old draft; reviewers bid
  on this text.
- **Authors + order**: complete and final; the list is frozen at the deadline and the PDF must
  match it. Verify each co-author's CMT account email — collisions create
  duplicate identities that break conflict detection.
- **Scientific area (+ any secondary)**: the routing decision from
  `interspeech-topic-selection`; do not delegate it to whoever uploads.
- **Files**: anonymous PDF, .bib file, and (optional) one anonymized supplementary ZIP of at most
  100 MB.
- **Conflicts/domains**: enter them in **two places** — each CMT account, and for each paper the
  current domains of all authors; missed
  conflicts surface as review-integrity problems months later.
- **Policy checkboxes** (dual submission, ethics, anonymity attestations): read
  the year's wording — the sentences change, and a false attestation is a
  desk-reject with memory.

## If something goes wrong at the wire

- Portal outage or personal emergency at the cutoff: email the Technical Program
  Chairs immediately with evidence; discretion exists but shrinks by the hour.
- Wrong file uploaded and the deadline passed: the paper-update window is your
  sanctioned repair channel for the PDF — but the 2027 pages do not say whether metadata
  can change then, so email the chairs about metadata errors.
- Discovered identity leak after the deadline: update the PDF within the window
  and document the fix; do not silently hope.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue interspeech-skills   # from a clone of the AJS repository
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
it lists as *not checked* still needs the manual items below. For an English abstract, count the
characters yourself: preflight applies the 1,000-character cap only to Chinese text.

## Output format

```text
[Submission verdict] ready / fixable / not ready
[Format] 4 + 2 (or 8 + 2 long) compliance, 2027 LaTeX kit, .bib file, abstract ≤ 1,000 characters
[Required section] "Generative AI Use Disclosure" present before the references: yes / no
[Caps and duties] first-author cap, 20-author list, reviewing co-author named
[Anonymity] text / links / metadata / demo-page findings
[Metadata] area, abstract match, author list, dual-submission answers
[Update-window plan] <what will be checked before the update close>
[Blockers] <ordered list>
```

## Currency note

The Interspeech 2027 anchor dates — portal opens 19 January, deadline 9 February,
update close 16 February 2027, all for the São Paulo edition — and the format, AI,
preprint and authorship rules above were read directly on the official author pages and
paper kit on 2026-12-27 (see `resources/official-source-map.md`). The main call states no
time zone (the Industry Track says AoE), so do not plan to the last hour. The CMT link was
still "coming soon". The 2026 Sydney dates were 17 January / 25 February / 4 March.
