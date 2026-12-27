---
name: podc-submission
description: Use when auditing an ACM PODC submission before upload, covering the abstract-then-full-paper deadlines, the 15-page limit excluding references with an optional appendix, the PODC 2027 rule that submissions are not anonymous and are posted publicly, the AI-use disclosure section, the five-submission limit, the regular-paper-vs-Brief-Announcement choice, and desk-risk triage before the AoE cutoff.
---

# PODC Submission

Run this audit before uploading to the PODC submission site (not yet announced for PODC 2027; PODC
2026 used HotCRP). PODC — the ACM Symposium on Principles of Distributed Computing — judges a **model, a theorem, and a
proof**, so the submission is read as a mathematical argument, not as a system or a study. Every
number below was read from the
[PODC 2027 call for papers](https://www.podc.org/podc2027/call-for-papers/) on 2026-12-27 (see
`resources/official-source-map.md`); treat them as a one-cycle snapshot and reopen the live call
first.

## The two-step deadline

PODC 2027 separates the **abstract** from the **full paper**, and both are 23:59 AoE:

- **Abstract submission:** **2 February 2027**. Treat it as a hard prerequisite for the paper.
- **Full-paper submission:** **8 February 2027**.

Register with the *real* title and abstract, not a placeholder — the abstract drives reviewer
bidding among a specialized PC, and a registered abstract that diverges from the final paper quietly
worsens your match.

## Regular paper or Brief Announcement — decide before formatting

PODC has two tracks, and choosing wrong wastes the slot:

| Situation | Track | Limit |
|---|---|---|
| Complete result with full proofs, ready for archival publication | **Regular paper** | Submission **≤15 pages** incl. title/abstract, excluding references, plus an optional appendix; published ≤10 pages |
| Work in progress, a result whose full version is (or will be) published elsewhere, or a small self-contained contribution | **Brief Announcement** | Submission **≤5 pages** incl. title/abstract/references; title begins "Brief Announcement: "; published ≤3 pages |

A Brief Announcement is a real strategic option — it timestamps a result and reaches the community —
not a demotion. The call allows work presented elsewhere but states no rule on a later full paper, so
check the prior-publication rule of the venue you plan for it. But a regular result padded into a
BA, or an incomplete result stretched into a regular paper, both read as misjudged. See
`podc-supplementary` for the content split.

## Format and page budget

- **Two typesetting routes:** 11-point or larger, single-column, single-spaced, 1-inch margins; or
  `acmart` 1.80+ with `\documentclass[acmsmall,nonacm]{acmart}`. Two-column ACM format is only for the
  accepted version. Do not carry an LNCS/LIPIcs habit over from a DISC or OPODIS submission.
- **The 15-page limit:** a regular paper is **at most 15 pages including title and abstract, excluding
  references**. Additional material, including a full version, may go in an appendix, which is read at
  the committee's discretion. (PODC 2026 had no limit and 10 read-guaranteed pages.)
- **The first couple of pages** must make the importance clear in the context of prior work; the call
  says papers may be rejected if reviewers cannot establish it from the beginning of the paper.
- **Full proofs are required**, and experimental results where applicable: include every detail an
  expert needs, in the body or the appendix.
- **Published length:** accepted regular papers appear in **≤10 pages** two-column; Brief
  Announcements in **≤3 pages**. Plan the compression early.

## Names, limits, and public posting

PODC 2027 submissions are **not anonymous**. This reverses PODC 2026's lightweight double-blind rule.

- Put the names and affiliations of **all authors** on the paper. All authors must be human.
- Each person may be an author on **at most five regular submissions**.
- The organizers will make **all submissions publicly available** soon after the submission date.
  Get every coauthor's and employer's agreement before the deadline. The call encourages posting on
  arXiv too, as a dated version to cite for priority.
- Reopen the call if you reuse this checklist for a later edition: anonymity changed in both 2026 and
  2027.

## AI-use disclosure

Substantive AI use must be disclosed **at submission and in a section at the end of the paper**: the
tools, the parts affected, and how they were used. AI used in the research itself is described as part
of the methodology. Minor copy-editing needs no disclosure. AI tools cannot be authors, and prompt
injection is grounds for rejection. The call says these rules are subject to ACM approval, so recheck
them before the deadline.

## The proof is the deliverable

Because PODC has **no artifact track**, the reviewers' object of scrutiny is the **proof**. Before
upload, confirm:

- Every theorem invoked in the 15-page body has its proof present in the body or the appendix.
- The **model box** (network, timing, fault model, adversary, cost measure) is fixed *before* the
  first theorem and no proof silently changes it.
- Lemmas are stated where used and proved, not gestured at; a "proof sketch" in the body has its full
  version in the appendix.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Importance not clear in the first couple of pages | Named rejection reason | Restructure so problem, result, and delta come first |
| Body over 15 pages excluding references | May be rejected without consideration | Move verification detail to the appendix |
| Format matches neither typesetting route | May be rejected without consideration | Recompile at 11-point single-column or in `acmsmall,nonacm` |
| Author names or affiliations missing | Violates the PODC 2027 call | Add the full author block |
| Substantive AI use not disclosed | Policy violation | Add the closing disclosure section and the submission-time statement |
| An author on more than five regular submissions | Over the limit | Withdraw before the deadline |
| Abstract not registered by the earlier date | No submission slot exists | Nothing fixes this post-AoE — calendar it now |
| Proof gap or missing lemma in a main theorem | Soundness risk | Close the proof or weaken the claim before submitting |
| Regular result forced into a ≤5-page Brief Announcement (or vice versa) | Misrouted | Re-choose the track before formatting |
| Same result under review at DISC/SPAA/a journal | Dual-submission exposure | Withdraw one venue; a *preprint* on arXiv is allowed, a concurrent *submission* is not |

## Final-week order of operations

1. Freeze the model box and theorem statements early; the proof text can be polished, the claims
   cannot churn.
2. Submit title/abstract/authors/conflicts before the 2 February cutoff.
3. Decide regular vs. Brief Announcement and format to the right budget.
4. Check the author block, the AI disclosure, and coauthor consent to public posting.
5. Confirm the first couple of pages establish importance, the body is within 15 pages, and all invoked
   proofs are in the body or appendix.
6. Fill every submission field — topics that match your model/subarea, conflicts for every coauthor's
   institution and recent collaborators — a day early.
7. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- The exact dates and whether abstract registration precedes the full-paper deadline.
- Anonymity: lightweight double-blind in 2026, not anonymous in 2027.
- The rebuttal dates (TBD in the 2027 call) and the submission site (to be announced).
- The Brief Announcement limits and the 15-page limit.
- The AI-use disclosure rules, which await ACM approval.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue podc-skills   # from a clone of the AJS repository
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
[PODC submission status] ready / blocked / needs work
[Track] regular paper / brief announcement
[Registration] title/abstract/authors/conflicts in by the earlier deadline? yes/no
[Format] <=15 pages excluding references? importance clear in the first couple of pages? published-length plan?
[Authors] all names and affiliations present? five-submission limit? consent to public posting?
[AI disclosure] none needed / closing section plus submission statement present?
[Proofs] every main theorem has a present proof? model box fixed? yes/no
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
