---
name: icdt-submission
description: Use when auditing an ICDT (International Conference on Database Theory) regular-paper submission for Microsoft CMT readiness, covering the two-step abstract-then-paper deadline in the correct submission cycle, the lipics-v2021 15-page limit excluding references, the clearly-marked appendix read at the PC's discretion, anonymous submission since 2024, the conflict-of-interest and AI-use declarations, the complete-proofs / full-version expectation, and which submission problems are unfixable after the AoE cutoff.
---

# ICDT Submission

Run this audit before uploading to **Microsoft CMT** for the International Conference on Database
Theory. ICDT is a **pure database-theory** venue: reviewers read for a precise theorem, a correct
proof, and a genuine advance in the foundations of data management, and they publish the result
**open access in LIPIcs** (Schloss Dagstuhl). Every number below was read on 2026-12-27 from the
ICDT 2027 call at https://edbticdt2027.github.io/?contents=ICDT_CFP.html (see
`resources/official-source-map.md`). Both ICDT 2027 cycles are closed and no ICDT 2028 call was
found at that date, so treat them as a one-cycle snapshot and reopen the live call first.

## Pick the right cycle first

ICDT runs **two submission cycles per year**, and choosing the cycle is the first decision, not a
detail:

- **Cycle 1** closes in March and ends with a single notification; the ICDT 2027 call lists **no
  rebuttal and no revision round** for it.
- **Cycle 2** closes in September; the ICDT 2027 call lists a **rebuttal window** for it (3-7
  November 2026) before the notification.
- A paper **rejected in Cycle 1 may not be submitted to Cycle 2 unless the reviewers explicitly
  request it.** Do not treat the two cycles as a free second attempt.

For ICDT 2027 (Lille), Cycle 1 papers were due **10 March 2026** and Cycle 2 papers **10 September
2026** (AoE); confirm the live dates. If your proof might still move, wait for the later cycle:
no round exists in which referees hand the paper back for a fix.

## The two-step deadline

Each cycle separates an **abstract deadline** from the **paper deadline**, both AoE and about a
week apart (ICDT 2027 Cycle 1: abstracts 3 March 2026, papers 10 March 2026):

- Register the abstract with the real title and abstract — it drives PC bidding and conflict
  handling. A placeholder abstract worsens your reviewer match.
- Miss the abstract deadline and CMT will not accept the PDF later.

## Format and page budget

- **PDF, in English, in the LIPIcs style (`lipics-v2021`), unmodified.** This is the Dagstuhl LaTeX style, not
  `acmart` and not `IEEEtran` — do not carry a PODS/SIGMOD `acmart` habit across.
- **At most 15 pages excluding references.** References do not count against the 15; nothing else
  escapes it except the appendix below.
- **A clearly marked appendix is allowed but read at the PC's discretion.** The main 15 pages must
  contain everything needed to *assess* the contribution; the appendix holds the full proofs a
  referee may check. **Online/external appendices are not allowed** — everything reviewed lives in
  the single submitted PDF.

## Complete proofs and the full version

ICDT expects **complete, checkable proofs**. A theorem stated without a proof a referee can verify
is the classic desk-level weakness at a theory venue:

- Put proof sketches and the main argument in the body; put the full details in the marked
  appendix so the paper is self-contained within one PDF.
- Maintain a **full version** (typically on arXiv) that will carry the complete proofs after
  review; reference it in the camera-ready, not in an anonymized submission if the link deanonymizes
  you.

## Declarations due at submission

- **Conflicts of interest** with PC members are entered on the submission site **by the abstract
  deadline**. The call says papers with undeclared *or spurious* conflicts are **desk-rejected**.
- **AI use:** ICDT adopts the ACM Policy on Authorship. AI used in work directly relevant to the
  conclusions (conjectures, formal proofs, code, datasets, figures) must be **described in detail in
  the submission**. Help with the writing only need not be disclosed. AI cannot be an author.

## Anonymous-submission sweep (since 2024)

ICDT regular papers are **anonymous**: the PDF must not reveal authorship.

```bash
# Mechanical pass on the submission PDF
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'acknowledg|grant|funded by|our (previous|earlier) (work|paper)|\bwe .* in \[[0-9]+\]' | head
```

- Remove author names, affiliations, and **acknowledgments to funding sources and collaborators**.
- Cite your own prior work in the third person ("Building on the construction of [17]…"), not "our
  earlier paper [17]."
  An anonymized citation is allowed only where that is impossible (for example, a system to which
  you have privileged access).
- arXiv posting and talks are allowed, but the posted version must **not** say it is under
  submission or review at ICDT. Do not let an arXiv link or an identifying system name reintroduce
  your identity into the anonymous PDF.
- Note the exception: the **Database Theory in Action** short-paper track is **not** anonymous —
  the anonymity rule is for the regular research track. Its titles must start with "Database
  Theory in Action:" and its papers run 4 pages plus references.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Body over 15 pages (excl. refs) | Format-reject-grade | Move detail to the marked appendix; tighten the body — refs do not absorb it |
| Class altered (margins, font, `\vspace` hacks) | Named format ground | Recompile clean `lipics-v2021`; recover space by editing, not by shrinking |
| A theorem with no verifiable proof anywhere in the PDF | Fatal at a theory venue | Add the full proof to the appendix before upload |
| Author identity leaks (names, acks, "our tool") | Anonymity violation | Re-anonymize; scrub PDF metadata; neutralize self-citations |
| Abstract not registered by the earlier deadline | No paper slot exists | Nothing fixes this post-AoE — calendar it now |
| Conflicts undeclared, or spurious ones declared | Desk rejection (ICDT 2027 call) | Fix the list before the abstract deadline |
| AI used on proofs, conjectures, code or figures, not described | Policy violation (ACM authorship policy) | Describe the use in detail in the paper |
| Resubmitting a Cycle-1 reject into Cycle 2 uninvited | Against the cross-cycle rule | Do not; only resubmit if reviewers invited it |
| Same result published, or under review at PODS/a journal/a workshop | Barred: regular-track results must be unpublished and not submitted elsewhere (ICDT 2027 call) | Withdraw one before the deadline |

## Final-week order of operations

1. Freeze the theorem statements early; the exposition can churn, the results cannot.
2. Register the abstract, and declare every PC conflict, before the earlier deadline of the cycle.
3. Confirm every claimed theorem has a complete proof in the body or the marked appendix.
4. Run the anonymity sweep on the *final* PDF, including self-citation phrasing.
5. Fill every CMT field — subject areas that match your result, track — a day early.
6. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- The cycle dates, which cycle you are targeting, and whether it has a rebuttal window.
- The submission system (Microsoft CMT for ICDT 2027; ICDT 2026 used EasyChair).
- The page limit and the required LIPIcs class revision.
- The anonymous-submission, conflict-of-interest and AI-use wording.
- Whether the Database Theory in Action track runs and its separate rules.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue icdt-skills   # from a clone of the AJS repository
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
[ICDT submission status] ready / blocked / needs work
[Cycle] 1 / 2 (no uninvited carry from 1), abstract+paper registered? yes/no
[Declarations] PC conflicts declared by the abstract deadline? AI use described if due? yes/no
[Format] pages used (body/refs), lipics-v2021 compliance, appendix marked?
[Proofs] every theorem has a checkable proof in-PDF? yes/no
[Anonymity] clean / leaks: <where>
[Fix queue] <ordered, with dates before the AoE cutoff>
```
