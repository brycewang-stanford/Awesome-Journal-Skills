---
name: pods-submission
description: Use when auditing an ACM PODS research submission for EasyChair readiness, covering the chosen cycle's abstract-then-paper deadlines, the acmsmall[review,anonymous] format and 15-page budget, the at-submission proof appendix, double-blind rules, per-author submission limits, the declared conflicts of interest, PACMMOD-track publication, and desk-risk triage before the AoE cutoff.
---

# PODS Submission

Run this audit before uploading to the PODS EasyChair site. PODS research papers are published in the
**PACMMOD PODS track** and presented at the symposium, and the review is **double-blind**
with a proof appendix that ships with the submission. Every number below was read from the
**PODS 2028** call on 2026-12-27 (see `resources/official-source-map.md`); treat them as a one-edition
snapshot and reopen the live call first.

## Pick the cycle, then the two-step deadline

PODS runs **two cycles per year**; choose the cycle whose paper deadline your proofs will
actually be complete for. Within a cycle there are two steps, both AoE:

- **Abstract submission** comes a week early (PODS 2028 Cycle 1: May 26, 2027; Cycle 2: Dec 1, 2027).
- **Full paper submission** uploads the anonymized PDF (PODS 2028 Cycle 1: **June 2, 2027**; Cycle 2:
  Dec 8, 2027). The author list cannot change after this deadline. Both PODS 2027 cycles are closed.

The combined dates page lists SIGMOD rounds next to PODS cycles; read the PODS rows.

**New per-author limits in 2028:** at most 3 submissions per author per cycle and 5 over both cycles,
counted at the full-paper deadline. Excess papers are rejected without review, last-registered abstracts
first, so co-authors must compare notes before registering.

**No second try in the same edition:** a paper rejected in Cycle 1 may not go to Cycle 2 unless the
notification explicitly invites it.

Register with the *real* title and abstract; the abstract drives reviewer bidding, and a placeholder
that diverges from the paper worsens your PC match.

## Format and page budget

- **`\documentclass[acmsmall,review,anonymous]{acmart}`**, unmodified, single-column review format —
  this is the current PODS format, not the older two-column `sigconf` style and not an IEEE template.
- **Budget (verify per cycle):** up to **15 pages excluding references**, plus **unlimited
  references**, plus a **clearly marked appendix of unlimited length incorporated at submission**. The
  committee reads the appendix at its discretion, so the 15 pages must convince on their own. (The 2026
  call also ruled out online appendices in so many words.)
- Margins, font, and spacing are fixed by `acmart`; recover space by editorial compression and by
  moving long proofs to the appendix, not by tampering with the template.

## Double-blind sweep

PODS review is **double-blind**: omit author names and institutions, phrase self-citations in the
third person, and drop acknowledgements, grant numbers, and links to the submitted paper in public
repositories, from the body *and* the appendix.

```bash
# Mechanical pass on the submission PDF (single file: body + refs + appendix)
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'acknowledg|grant|funded|thanks|university of|@[a-z0-9.]+\.edu' | head
pdftotext paper.pdf - | grep -nEi 'arxiv\.org/abs|github\.com|https?://[a-z0-9.-]*~' | head
```

The theory-specific leaks: an acknowledgement or funding line, a named system or prototype that
identifies the group, a self-citation phrased in the first person ("in our earlier work [12] we..."),
and a link to an author's arXiv preprint or homepage. Posting a draft on arXiv or giving talks is
explicitly allowed; linking to it from the submission is not.

## Conflicts of interest

- Provide the list of potential conflicts of interest at the moment of submission. Include advisors, recent coauthors, and same-institution PC
  members per the call's definition.
- An incomplete COI list is a real integrity problem, not a formality; assemble it a day early.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| A stated theorem with no complete proof (body or appendix) | Reject-grade | Complete the proof or scope the claim before submitting |
| Body over 15 pages (excl. refs) | Format violation | Move long proofs to the appendix; references do not count |
| Template altered, or old `sigconf`/two-column used | Format ground for return | Recompile in `acmsmall[review,anonymous]` |
| Identity leak in body or appendix (acks, grant number, arXiv link) | Anonymity violation | Scrub and re-anonymize; remove the link from the paper |
| An author on more than 3 submissions this cycle (5 across both) | Excess rejected without review | Withdraw before the full-paper deadline |
| Abstract not submitted by the earlier date | Misses the cycle's first deadline | Nothing fixes this post-AoE — calendar it now |
| A proof deferred to an external/online appendix | Appendix must be incorporated at submission | Fold all proofs into the submitted appendix |
| Same result under review elsewhere | Dual-submission exposure | Withdraw one; verify the current concurrent-submission wording |

## Final-week order of operations

1. Freeze the theorem statements and complete every proof; the appendix is not a place to hide a gap.
2. Register abstract, authors, and the COI list well before the abstract cutoff.
3. Assemble the appendix into the single PDF with forward references from the body.
4. Run the mechanical anonymity checks on the *final* PDF (body + appendix), not a draft.
5. Fill every EasyChair field — topics matching your result, coauthors, conflicts — a day early.
6. Re-download the uploaded PDF and read the hardest proof cold to confirm it is the file you meant.

## Reverify each cycle

- Which cycle you are targeting and its exact abstract/paper AoE dates.
- The page budget and the exact `acmart` variant the current call names.
- The resubmission rule, the per-author limits, and the ACM authorship policy's generative-AI rules,
  which the 2028 call makes binding (AI used to conduct the research is described in the methods
  section; help with writing needs no disclosure; text as restated in the SIGMOD 2028 call) — all cycle-volatile; none should be assumed stable.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue pods-skills   # from a clone of the AJS repository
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
[PODS submission status] ready / blocked / needs work
[Cycle] cycle 1 / cycle 2, abstract+COI and paper dates for it
[Proofs] every stated theorem fully proved (body/appendix)? yes/no
[Format] pages used (body/refs/appendix), acmsmall[review,anonymous] compliance
[Anonymity] clean / leaks: <where, incl. appendix and arXiv link>
[COI] declared list complete? yes/no
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
