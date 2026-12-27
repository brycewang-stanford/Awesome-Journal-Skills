---
name: tacas-submission
description: Use when auditing a TACAS (ETAPS) submission for EasyChair readiness, covering the choice among the four paper categories (research, case-study, regular tool, tool-demonstration), the correct LNCS page limit and llncs.cls format, the per-category blind mode (double-blind research vs single-blind tool/case-study), the mandatory tool-paper artifact deadline, and desk-reject triage before the firm ETAPS deadline.
---

# TACAS Submission

Run this audit before uploading to the TACAS **EasyChair** site. TACAS is a main conference of
**ETAPS**, publishing in **Springer LNCS** (gold open access), and — unlike a single-track venue —
it has **four paper categories** whose rules differ in page limit, anonymity, and artifact
obligation. Every number below was read from the **ETAPS 2027 joint call and the TACAS
2027 pages** on 2026-12-27 (see `resources/official-source-map.md`). That cycle's paper deadline,
October 15, 2026, has passed and no TACAS 2028 call exists yet; treat these as the latest known rules
and reopen the live call first. ETAPS deadlines are advertised as **firm
and not extended**.

## Step 0 — pick the category (it sets every other rule)

| Category | Page limit (llncs.cls) | Blind mode | Artifact |
|---|---|---|---|
| Regular research paper | ≤18 pages | **Double-blind** | Voluntary, post-acceptance |
| Case-study paper | ≤18 pages | Single-blind | Voluntary, post-acceptance |
| Regular tool paper | ≤18 pages | Single-blind | **Mandatory**, submitted after the paper, gates acceptance |
| Tool-demonstration paper | ≤6 pages | Single-blind | **Mandatory**, submitted after the paper, gates acceptance |

Page limits **exclude the bibliography and an optional appendix** (TACAS 2026 allowed 16 pages, not 18).
Each author may be on **at most 5 submissions**. Choosing the wrong category
is a substantive error, not a label: a research paper submitted as a tool paper will be held to a
tool paper's artifact bar, and vice versa. If unsure, run `tacas-topic-selection` first.

## Format and page budget

- **Springer LNCS `llncs.cls`**, unmodified. This is the LNCS path, not ACM `acmart` or IEEE
  `IEEEtran` — do not carry a template habit from a sibling venue.
- **Page limit for your category** (18 or 6), counting all text and figures but **not** references
  or an end appendix. Material that does not fit may go in the appendix; the 2026 TACAS page also
  allowed a supplementary website, with access enabled and license clear, which the 2027 call does not mention.
- **Data availability statement**: mandatory in every ETAPS proceedings paper, just before the references,
  outside the page limit. Write it for the submission; keep it anonymous in a research paper.
- Margins, font, and spacing are fixed by `llncs.cls`; recover space by editing, never by shrinking
  the template.

## The blind sweep — but only where it applies

Anonymity at TACAS is **per category**. A **regular research paper is double-blind**; a case-study,
regular tool, or tool-demonstration paper is **single-blind** and names its authors and tool.

For a **regular research** paper, run the mechanical anonymity pass:

```bash
# Research-paper (double-blind) anonymity check on the final PDF and any review artifact
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|gitlab|zenodo\.org/record|acknowledg|grant|thanks' | head
grep -rniE 'our (tool|group|lab)|university of|@[a-z0-9.]+\.edu' artifact/ --include='*.md' | head
```

Omit author names and institutions, cite your own prior work **in the third person**, drop
identifying acknowledgements, and route any supplementary link through an anonymizing host. Do **not**
rename your tool: the TACAS 2027 artifact page says you need not, in paper or artifact, even at some
loss of anonymity. arXiv posting is allowed, but the TACAS page asks research authors to avoid roughly
the two weeks before and after the deadline. For a
**tool or case-study** paper, do the opposite: name the tool clearly and make authorship and
provenance unambiguous — anonymizing a single-blind tool paper is itself a mistake.

## The mandatory-artifact reality (tool and tool-demo papers)

For a **regular tool** or **tool-demonstration** paper the artifact is **not optional and not
post-acceptance**: it is submitted shortly after the paper (TACAS 2027: paper Oct 15,
mandatory artifact Oct 29, 2026), evaluated **in parallel with the PC**, and its outcome **feeds the
acceptance decision**. It is expected to meet both the **Functional** and the **Available** badge, so it
needs a DOI archive by that date. Submission is on OpenReview, not EasyChair. Plan the packaging before the paper deadline, not after. See
`tacas-artifact-evaluation`.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Wrong category for the contribution | Held to the wrong bar | Re-scope to research / case-study / tool / tool-demo before submitting |
| Over the category page limit | Desk-reject-grade | Cut or move to the appendix; references and appendix do not absorb body text |
| `llncs.cls` altered (margins, font) | Format violation | Recompile clean, recover space editorially |
| Research paper not anonymized | Possible desk rejection | Strip names, third-person self-cites, scrub PDF metadata |
| Conflicts of interest not declared, or falsely declared | Possible desk rejection | Declare them in the submission system against the TACAS page's list |
| An author on more than 5 submissions | Breaks the per-author cap | Withdraw the excess before the deadline |
| Tool/tool-demo paper with no artifact ready | Cannot meet the mandatory deadline | Build and stage the artifact now; it gates acceptance |
| Same work under review / published elsewhere | Dual-submission | Withdraw one venue; confirm the current concurrent-submission wording |

## Final-week order of operations

1. Confirm the **category** and its page limit; freeze the body early.
2. For a research paper, run the anonymity sweep on the **final** PDF and any review artifact; for a
   tool/case-study paper, confirm the tool and authorship are clearly named.
3. For a tool / tool-demo paper, stage the **mandatory artifact** (Docker image, or files for the TACAS
   VM) and its DOI deposit for the post-paper deadline.
4. Fill every EasyChair field — category, topics, co-authors, conflicts — a day early.
5. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- Page limits per category and the current `llncs.cls` revision.
- The per-category blind wording and which categories carry a mandatory artifact.
- Exact ETAPS dates, the abstract/full-paper gap, and dual-submission and AI-disclosure rules — all
  cycle-volatile.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue tacas-skills   # from a clone of the AJS repository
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
[TACAS submission status] ready / blocked / needs work
[Category] research / case-study / regular tool / tool-demonstration
[Format] pages used (limit 18/6), llncs.cls compliance, data availability statement present
[Blind mode] double-blind (research): clean / leaks: <where>  |  single-blind (other): named correctly? yes/no
[Artifact] mandatory (tool/tool-demo) staged? / voluntary (research/case-study) planned?
[Fix queue] <ordered, with owners and dates before the firm ETAPS cutoff>
```
