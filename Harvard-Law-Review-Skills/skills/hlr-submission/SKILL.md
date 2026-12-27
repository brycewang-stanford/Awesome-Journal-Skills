---
name: hlr-submission
description: Use when running the final pre-submission preflight for the Harvard Law Review (HLR) via HLR's own electronic submission system — manuscript readiness, anonymization, length limits, Bluebook 22nd-edition footnotes, expedite setup, and season timing. Final upload checks; it does not plan the placement strategy (hlr-placement-strategy) or draft content.
---

# Submission Preflight (hlr-submission)

The last check before uploading through **HLR's own electronic submission system**
(harvardlawreview.org). HLR's submissions page does **not** name Scholastica as a channel — Scholastica/ExpressO are the
*general-market* platforms you use to multi-submit and expedite at **peer** journals
(see `hlr-placement-strategy`); HLR itself takes the manuscript on its own portal. Unlike a
peer-reviewed science journal, a law review by convention receives a **near-final, fully footnoted** article — there is no
"revise the methods later." The most common avoidable failures are an over-length manuscript, an
incomplete footnote apparatus, skipped anonymization, and mistimed submission.

## When to trigger

- "Submitting this week" — last pass before upload
- Unsure what HLR's submission system expects in the package
- Confirming the manuscript is genuinely near-final, anonymized, and pull-ready

## Process facts (re-check volatile items on the live page)

- **Owner / publisher:** the **Harvard Law Review Association** — an independent, student-run
  organization (editorially independent of Harvard Law School).
- **Portal:** HLR's **own electronic submission system** (Microsoft **Word** documents encouraged;
  mailing the Articles Office is the stated alternative). Not Scholastica. (检索于 2026-12-27；以官网为准)
- **Review model:** **student-edited**, reviewed **anonymously**; each piece is read by **≥ 3
  editors** and many proceed through an Articles Committee vote, a **preemption check**, a
  **faculty peer-review** stage, and a full-body vote. ("Student-edited" — but a faculty peer-review
  stage does exist; do not tell authors there is zero peer review.)
- **Length** (count **includes text, footnotes, and appendices**): Articles preferred **≤ 25,000
  words**; over **30,000** weighs against selection; unconditional acceptance over **37,500** is
  rare. Essays (Print/Forum) **12,000–17,500**; Forum Responses **8,000**; Commentaries **6,000**
  (both typically solicited, proposals welcome); Book Review proposals a few pages.
- **Anonymization (requested to support anonymous review):** keep name, affiliation, bio, and acknowledgments on a **separate
  cover page**; put the **title on the first text page**; **anonymize self-citations**.
- **Citations:** **The Bluebook, 22nd edition** (HLR co-compiles it) — footnoted, pincited,
  signal-correct.
- **AI disclosure:** AI may be used **without** disclosure for background research (as a search engine,
  facts independently verified) and for copy-editing text the author wrote. **Any AI-drafted text in the
  submission must be disclosed at submission in a separate document** naming the tool and how it was used.
  Authors alone answer for accuracy, whatever tools they used.
- **Empirical pieces (Data Disclosure Policy):** for original empirical analyses or calculations, a
  replication package (all data, code, calculations, read-me) must be available **on request** — not
  uploaded at submission, but have it ready; editors verify it after acceptance and HLR publishes it. If
  data are proprietary or confidential, file the **HLR Data Submission and Publication Waiver with the
  initial submission**.
- **Expedite:** request via the unique link in your confirmation email; HLR honors requests where
  it can but **does not omit review stages**; a **≥ 7-day** offer-decision window is committed.
- **What HLR publishes:** **Articles, Essays, Book Reviews** by outside authors; **Notes** and case/
  legislation comments by **student editors** (student writing is unsigned); the annual **Supreme
  Court issue** (November) with the **Foreword**, and a **Developments in the Law** issue (April).
- **Leadership / fee (re-verified 2026-12-27):** HLR is led by an **annually-elected student President**
  (the law-review analogue of an editor-in-chief) — **Volume 140 (2026–2027)** is led by **Alex Zhao ('27)**,
  elected February 2026, succeeding G. Terrell Seabrooks ('26) who led Volume 139 (2025–2026);
  the masthead **rotates ANNUALLY each volume**, so **re-check the current masthead** before naming anyone.
  Article selection is by **student editors**. HLR's submissions page **mentions no submission fee or APC** (it does
  not expressly say there is none); Scholastica/ExpressO fees belong to the *peer-journal* market.
- **Season:** HLR says there is **"no best time"** to submit and that it never rejects for lack of space
  (it holds pieces over to the next volume); the **Feb-Mar** / **Aug** windows matter for your *peer-journal*
  wave. Intake status: accepting for **Volume 140** as of the 2026-11-26 archived page — re-check live.

## Preflight checklist

### Manuscript readiness
- [ ] Genuinely near-final — argument complete, not a draft to finish in editing
- [ ] **Length within limits**: Article ≤ 25k (over 30k weighs against; over 37.5k rarely accepted),
      counting footnotes and appendices — cut before submitting if over
- [ ] Introduction front-loads the claim and contribution (see `hlr-writing-style`)
- [ ] Doctrine → theory → prescription arc intact (see `hlr-argument-structure`)

### Anonymization & footnotes (the make-or-break)
- [ ] **Anonymized**: separate cover page; title on first text page; self-citations neutralized
- [ ] Every proposition pincited to the strongest authority (see `hlr-sources-and-bluebook`)
- [ ] **Bluebook 22nd-edition** formatting, signals, and short forms consistent
- [ ] Every source kept and **pull-ready** for the source-pull (see `hlr-footnotes-and-cite-check`)
- [ ] Originality confirmed and re-checked near submission (see `hlr-preemption-check`)

### Package & metadata (HLR submission system)
- [ ] Word manuscript (with footnotes) prepared; abstract written if the form asks for one (the submissions page states no abstract rule)
- [ ] **Anonymized cover page** separate from the manuscript body
- [ ] CV / author info ready as the portal requires
- [ ] AI-drafted text disclosed in a **separate document** (tool + how used), or none used
- [ ] Empirical piece: replication package ready to send on request, or HLR's waiver attached
- [ ] Submission set tiered and timed (see `hlr-placement-strategy`)
- [ ] Expedite mechanics understood (only with an offer in hand)

### Timing & compliance
- [ ] Peer-journal wave timed early in a season (HLR itself states no best time)
- [ ] If you prefer HLR, submit it **≥ 2 weeks before** sending to other journals
- [ ] Original, unpublished work; no overlapping commitment
- [ ] Current intake volume status confirmed on the live page; no fee is mentioned there (confirm in the
      portal); re-check the current masthead (student President rotates annually)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue harvard-law-review-skills   # from a clone of the AJS repository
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

- Submitting "through Scholastica" — that is the peer-journal market platform; **HLR uses its own
  system**
- An over-length manuscript (over 30k weighs against; over 37.5k rarely accepted) — and forgetting
  footnotes count toward the limit
- Skipping anonymization (cover page / self-citations) on an anonymously-reviewed submission
- Uploading a draft you "plan to finish in editing" — by law-review convention the submission is near-final
- An incomplete or inconsistent footnote apparatus (it will not survive the source-pull)
- Submitting AI-drafted text without the separate disclosure document
- Single-submitting and forgoing expedite leverage (see `hlr-placement-strategy`)

## Output format

```
【Portal】HLR's own electronic submission system (NOT Scholastica)
【Length】word count incl. footnotes vs ≤25k / 30k / 37.5k thresholds — within? [Y/N]
【Anonymized】cover page + self-citations neutralized? [Y/N]
【Footnotes】pincited, Bluebook 22nd, pull-ready? [Y/N]
【Originality】preemption re-checked near submission? [Y/N]
【Disclosures】AI-drafting document / data waiver, if applicable? [Y/N or N/A]
【Timing】≥2 wks before other journals if HLR-first; peer wave timed to Feb-Mar / Aug? [Y/N]
【Next】await offers → hlr-placement-strategy (expedite) → hlr-student-editor-review (on acceptance)
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — printable pre-submission checklist
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official HLR submissions facts with read dates
