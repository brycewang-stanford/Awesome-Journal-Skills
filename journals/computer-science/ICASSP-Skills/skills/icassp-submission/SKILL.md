---
name: icassp-submission
description: Use when auditing an ICASSP submission before the CMS portal deadline — the IEEE 4+1 page format, the single-blind rule that the author list must appear, EDICS subject selection, the required conflict-of-interest and Compliance-with-Ethical-Standards statements, ORCID iDs, the AI-use rules, the 9-papers-per-author cap, dual-submission policy, and desk-reject triggers.
---

# ICASSP Submission

Run this audit against the live ICASSP paper kit on the current-year CMS portal
(`cmsworkshops.com/ICASSP<year>/papers.php`), not against memory. ICASSP reissues its kit each
cycle, and because the whole review pipeline assumes a uniform IEEE two-column object, the
format is inspected before review. The **ICASSP 2027 full-paper deadline was 23 September 2026**
and has passed; as of 2026-12-27 no ICASSP 2028 deadline is published (Tokyo, 28 May - 2 June 2028).

## The format contract: 4 + 1

An ICASSP regular paper is **4 pages** of technical content — text, figures, and references all
count — with an **optional 5th page** that may hold **only** references, funding acknowledgements,
and the Compliance-with-Ethical-Standards statement. Consequences to internalize:

- There is **no reviewed appendix or supplement** that decides acceptance. Whatever a reviewer
  must see to accept the paper lives on the four content pages.
- References compete with content on pages 1-4 unless they spill to page 5; plan the reference
  budget early.
- Use the current year's two-column template from the paper kit with fonts, margins, and column
  measure untouched: 9-point type or larger, no page numbers, all fonts embedded, 5 MB at most
  (2027). The kit asks for an abstract of about 100 to 150 words and up to 5 index terms.
- The paper must discuss how its contributions relate to prior work.

## Single-blind: the inverted anonymity rule

ICASSP review is **single-blind**. Unlike OpenReview or ISCA venues, you **must include the
author list and affiliations** in the submitted PDF; reviewers see who you are, you do not see
them. The failure mode here is the opposite of an identity leak:

- A **missing or wrong author block** is the defect to catch, not a self-citation.
- Write self-citations in normal first person ("in our earlier work [4]"); no anonymization
  gymnastics are needed.
- Acknowledgements and funding are allowed and may go on page 5.

## Statements the paper must contain (2027 policies page)

- **Conflict of interest**, even when there is none, with any financial support; it goes in the
  acknowledgments section, which may sit on the references page.
- **Compliance with Ethical Standards**, as its own section, even when no approval was needed. The
  official sample for simulation work is "This is a numerical simulation study for which no ethical
  approval was required."
- **AI-generated content**, when used: disclosed in the acknowledgments with the system, the
  sections and the level of use. No section may be entirely LLM-produced.

## Portal and metadata (CMS, not CMT)

- Submission is through **Conference Management Services (CMS)** at `cmsworkshops.com`, not
  Microsoft CMT and not OpenReview — a genuine ICASSP fingerprint.
- Choose the **EDICS** subject category that routes the paper to the correct technical committee;
  the routing decision comes from `icassp-topic-selection`, not from whoever uploads.
- The CMS abstract must match the PDF abstract; it is what area organizers read.
- **Every author needs a valid ORCID iD** (new in 2027). A paper with a missing iD, or whose PDF
  lists a different set of authors than the form, is automatically withdrawn. The order must match too.
- **No single author may appear on more than 9 papers** in a cycle, counting OJSP-ICASSP
  submissions and co-located workshops, challenges and demos — check co-author load early.
- Answer the dual-submission attestation honestly: the same work may not be under review at
  another conference or journal simultaneously.

## Desk-reject and triage table

| Trigger | Severity at ICASSP | Repair window |
|---|---|---|
| More than 5 pages, or a fifth page carrying content beyond references/funding/ethics | Rejected, per the kit | None after deadline |
| Margins, fonts or page numbers off the kit | Fails inspection | The kit says 3-4 days are typically allowed |
| Blank author list on the PDF (single-blind requires it) | Fails inspection | Same short correction window |
| Missing ORCID iD, or PDF and form list different authors | Automatic withdrawal | Only before deadline |
| Missing conflict-of-interest or ethical-standards statement | Breaks a stated requirement; no penalty is published | Only before deadline |
| Author on more than 9 papers | Contacted and asked to reduce to 9 | Withdraw one before deadline |
| Dual submission to another venue | Integrity violation | None |

## Final 72 hours, in order

1. Rebuild the PDF from a clean clone; confirm the paper-kit template version is current and
   all fonts are embedded.
2. Confirm the author block, affiliations, conflict-of-interest and ethics statements are
   present and correct — the single-blind checklist.
3. Verify every figure is legible at print resolution and no float pushes past four pages.
4. Set EDICS and the CMS abstract to match the PDF; declare all co-authors and their conflicts.
5. Upload, download what CMS stored, and read *that* file end to end.

## Track choice before you submit

- **Standard track** — 4+1 pages, TPC review, proceedings in IEEE Xplore.
- **OJSP-ICASSP** — 8+1 pages, reviewed by the Open Journal of Signal Processing board, open-access
  publication, presented but not in the proceedings (pre-registration one week before the manuscript;
  APC $1,500 after the 2027 conference promotion code).
- **Journal presentation** — present a paper from an SPS, APSIPA or EURASIP journal accepted in the
  12 months before notification, not re-reviewed,
  not in proceedings.

Confirm each track's separate deadline in the current call; see `icassp-workflow`.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue icassp-skills   # from a clone of the AJS repository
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

Check two kinds of finding by eye before acting on them. Preflight looks for statement headings it
knows, so a paper that follows the official wording (conflict of interest inside the acknowledgments,
a section titled "Compliance with Ethical Standards" on page 5) can still be reported as
`STMT-MISSING`, or as `LEN-PAGES` because that section is counted as main text. If the statements are
there and technical content ends by page 4, keep the official wording; do not rename or cut them.

## Output format

```text
[Submission verdict] ready / fixable / not ready
[Format] 4+1 compliance, template integrity, fonts embedded
[Single-blind] author list present, affiliations
[Statements] conflict of interest, ethical standards, AI use if any
[Metadata] EDICS, ORCID iDs, abstract match, author list, dual-submission answer, 9-paper cap
[Track] standard / OJSP-ICASSP / journal-presentation / grand-challenge
[Blockers] <ordered list>
```

## Currency note

The rules above were read on 2026-12-27 from the ICASSP 2027 (Toronto) paper kit, portal and
policies pages (see `../../resources/official-source-map.md`). Every value is cycle-specific; no
ICASSP 2028 kit exists yet — open it when it appears.
