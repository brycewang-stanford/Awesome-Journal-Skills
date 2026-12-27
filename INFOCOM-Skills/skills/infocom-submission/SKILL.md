---
name: infocom-submission
description: Use when auditing an IEEE INFOCOM main-conference submission for EDAS readiness, covering the two-step abstract-then-paper registration, the IEEEtran two-column 10-page/9-page-of-text budget, double-blind anonymization of the PDF and metadata, the "Use of AI Disclosure" section, the ban on extended-report references, the five-papers-per-author cap, and desk-reject triage before the AoE cutoff.
---

# INFOCOM Submission

Run this audit before the EDAS deadline. INFOCOM is a **large IEEE ComSoc flagship** — on the
order of ~1,400-1,500 submissions per year — so mechanical non-compliance is caught at scale and
papers over the length limit are simply **not reviewed**. Every number below was read from the
INFOCOM 2027 (and, where labelled, 2026) Call for Papers and Submission Guidelines, re-read directly
on 2026-12-27 (see `resources/official-source-map.md`); treat them as a one-cycle snapshot and
reopen the live call first.

**Cycle status, 2026-12-27:** INFOCOM 2027 submissions closed on 31 July 2026 and decisions were due
8 December 2026. **No INFOCOM 2028 call is published**, so there is no open deadline to target; do
not project the 2027 dates forward. Use the 2027 rules below for drafting and recheck every one when
the next call appears.

## The two-step deadline (abstract, then paper)

INFOCOM separates the **abstract/metadata registration** from the **full-paper upload**, both on
EDAS and both AoE:

- **Abstract/metadata** (INFOCOM 2026: 24 July 2025; INFOCOM 2027: 24 July 2026) enters title, all co-authors, and a **≤200-word
  abstract** into EDAS. It must reflect the real paper, but it is not frozen yet: the 2027 guidelines
  permit metadata changes, including the author list, **until the full-paper deadline** and prohibit
  author changes after it.
- **Full paper** (INFOCOM 2026: 31 July 2025; INFOCOM 2027: 31 July 2026) uploads the anonymized
  PDF. Miss the abstract step and EDAS will not accept the PDF later.

Register with the *real* title and abstract, not a placeholder — the assignment system analyzes
the submitted manuscript against TPC members' publications, so vague framing worsens your reviewer fit
before a human ever reads the paper.

## Format and page budget (hard)

- **IEEEtran.cls version 1.8, unmodified**, two-column: `\documentclass[10pt, conference,
  letterpaper]{IEEEtran}`, 10-point Times, default margins and line spacing. This is the IEEE path,
  not ACM/USENIX — do not carry an `acmart` single-column habit over from a sibling venue.
- **Page budget:** **10 pages maximum**. The **main text — including figures, tables, appendices,
  and everything other than references — must be no more than 9 pages**; only references may use the
  10th page. There is **no separate supplementary or appendix channel** at review time.
- **No extended report.** The paper **must not refer to an extended/technical report, even an
  anonymous one**, and extra material such as detailed proofs behind an anonymous link is not allowed.
  Anonymous **code/data** repositories are the exception and are encouraged.
- The PDF must be **text-searchable** and legible when printed in black and white.
- Papers that violate the length limit **are not reviewed** — this is a mechanical, non-negotiable
  screen, not a soft preference. Recover space by editing, never by shrinking the font or margins.

## Double-blind sweep

INFOCOM runs **double-blind** review: author identities are removed from the PDF **title page,
body, and PDF metadata**. Because networking papers lean on testbeds, traces, and released tools,
the leak surface is wide:

```bash
# Mechanical pass on the submission PDF before EDAS upload
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'   # scrub metadata identity
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|our (prior|previous) (work|system)|acknowledg|this work was supported' | head
grep -nEi '\\thanks|\\author\{[^}]*[A-Za-z]' paper.tex | head   # stray author/thanks blocks
```

The networking-specific leaks: a self-citation phrased as "our previous system," a testbed or
university cluster name, a released-tool GitHub URL, a funding/acknowledgement line left in, and
identifying dataset names. Cite your own prior work in the **third person** and defer
acknowledgements and grant numbers to the camera-ready.

Papers that do not conform to the double-blind rules are **rejected without review**. Do not blank
out a self-citation ("Reference deleted for double-blind review" is explicitly not acceptable).
Posting a **preprint** (e.g. arXiv) during review is allowed; refrain from widely advertising it.

## Statements the paper itself must carry (INFOCOM 2027)

- **"Use of AI Disclosure" section** — required when AI tools were used in any aspect of the research
  that directly affects the scientific conclusions. Identify the system, its purpose, the extent of
  use, and how the output was validated. The section **counts as main text** (inside the nine pages).
  Routine language editing is exempt; AI cannot be an author; fabricated references are prohibited
  and can lead to rejection or retraction.
- **Institutional approval statement** — required, suitably anonymized, when the paper presents
  experiments on humans or animals, or personally identifiable information (aggregated data
  included).

## The five-paper cap

An individual may be listed as author or co-author on **at most five** papers submitted to a given
INFOCOM; if exceeded, only the first five received before the deadline are reviewed. On a large
group's submission sprint, confirm nobody crosses the cap **before** the abstract deadline — EDAS
enforces it on receipt order, and a sixth paper is rejected without review.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Text (incl. appendices) over 9 pages, or total over 10 | Not-reviewed-grade | Cut or compress into the budget; references do not absorb body text |
| Template altered (margins, shrunk font, wrong `IEEEtran` options) | Named non-compliance | Recompile clean with the required preamble; recover space editorially |
| Author identity in PDF, metadata, or a "our system" self-citation | Double-blind violation | Re-anonymize; scrub PDF metadata; third-person self-citations |
| Abstract/metadata not registered by the earlier date | No submission slot exists | Nothing fixes this post-AoE — calendar it now |
| A coauthor already on five submissions | Sixth paper rejected without review | Rebalance authorship before the abstract deadline |
| Pointer to a technical/extended report, even anonymous | Named policy violation | Delete it; keep the essential proof steps within the nine pages |
| AI affected the conclusions but no "Use of AI Disclosure" section | Policy violation; rejection risk | Add the section inside the nine pages |
| Human/animal/PII data without an approval statement | Required statement missing | Add the anonymized approval statement |
| Same work under review elsewhere | Dual-submission exposure | Withdraw one venue; verify the current concurrent-submission wording |

## Final-week order of operations

1. Freeze the body early; the system model and results cannot churn in the last days.
2. Enter title/abstract/co-authors into EDAS before the abstract cutoff; confirm the ≤200-word
   abstract matches the paper.
3. Compile with the exact IEEEtran preamble; measure the 9-page text boundary with references
   excluded, not the 10-page total.
4. Run the mechanical double-blind checks on the *final* PDF, including `pdfinfo` metadata.
5. Fill every EDAS field — accurate topics, every coauthor's affiliation, and **conflicts of interest**
   (the 2027 guidelines ask authors to update them before submission) — a day early.
6. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- The exact abstract and full-paper dates and their AoE/ET cutoffs.
- The page-budget wording (the 9-of-10 text/references split) and which IEEEtran revision is
  required.
- The per-author paper cap (5 for 2026 and 2027), dual-submission wording, the AI-disclosure rule
  (introduced in the 2027 guidelines), and the extended-report ban — all cycle-volatile.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue infocom-skills   # from a clone of the AJS repository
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
[INFOCOM submission status] ready / blocked / needs work
[Registration] title/abstract/co-authors in EDAS by the abstract deadline? yes/no
[Format] IEEEtran preamble correct? text pages (excl. refs) / total pages
[Anonymity] clean / leaks: <where, incl. PDF metadata and self-citations>
[Statements] AI disclosure / institutional approval present where required? yes/no/na
[Extended report] no reference to one, even anonymous? yes/no
[Author cap] any coauthor at 5 submissions already? yes/no
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
