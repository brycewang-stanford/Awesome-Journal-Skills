---
name: fast-submission
description: Use when auditing a USENIX FAST submission for HotCRP readiness, covering the choice between the Spring and Fall deadlines, the USENIX two-column template and 12-page (long) / 6-page (short) limit excluding references, double-blind anonymization, the author cap and generative-AI rule, the artifact-availability story, and desk-reject triage before the AoE cutoff.
---

# FAST Submission

Run this audit before uploading to the FAST HotCRP site. FAST — the USENIX Conference on File and
Storage Technologies — publishes **open access via USENIX**, reviews **double-blind**, and runs
**two deadlines a year**. The first decision you make is not about the PDF but about *which
deadline* you are aiming at. Every number below was read from the FAST '27 call and the FAST '28
*preliminary* call on 2026-12-27 (see `resources/official-source-map.md`); treat them
as a one-cycle snapshot and reopen the live call first.

## Pick the deadline first

FAST '28 runs a **Spring** deadline (16 Mar 2027) and a **Fall** deadline (7 Sep 2027), each with
its own HotCRP instance, author-response window, and notification date. Consequences:

- Choose by readiness, not habit: a study that will be steady-state-solid in August targets **Fall**;
  do not rush it into a Spring slot it will fail.
- Register at the **right** HotCRP site — the Spring and Fall instances are different URLs; an
  abstract registered on the wrong one does not carry over.
- **A Spring reject cannot come back in the Fall of the same edition**; it waits for the next
  edition's deadlines. Only a one-shot revision carries over.
- As of 2026-12-27 both FAST '27 rounds are decided; the live target is the **FAST '28 Spring
  deadline, 16 Mar 2027 (23:59 AoE)**. The submission form was not yet open on that date.

## No separate abstract deadline, but the author list locks

The FAST '27 and '28 calls state there is **no separate deadline for abstract submissions**. Create
the HotCRP entry early anyway, with the *real* title and abstract. FAST '28 adds rules that bite at
upload:

- **Author list is final at submission**: no adding, removing, or changing authors afterwards for
  that cycle.
- **Author cap**: one person may be an author on at most **4** FAST '28 submissions.
- **Generative AI**: papers produced entirely or substantively by generative AI are not allowed, and
  using AI to write an entire section (related work and conclusion included) is a violation. Using AI
  tools to improve the grammar and clarity of human-written text is encouraged.
- **Title prefixes**: a short paper's title starts with "Short Paper: " and a deployed-systems
  paper's with "Deployed System: ", and the matching checkbox is ticked.
- **Prior versions**: arXiv, technical reports, and talks are permitted but must be disclosed to the
  chairs in the form. If the paper was submitted to any venue in the last 6 months, add an anonymized
  change summary (about 500 words).

## Format and page limit

- **USENIX two-column template** (LaTeX or Word), unmodified: 10-point on 12-point leading, a 7" x
  9" text block, 0.33" inter-column gap, US-letter. This is the USENIX path — not ACM `acmart`, not
  IEEE 10+2. Do not carry a two-column ACM/IEEE habit over.
- **Page limit (verify per cycle):** FAST '27 and '28 post **≤12 pages for a long paper** and **≤6 pages
  for a short paper**, **excluding references** — the bibliography is uncapped and does not count.
  An in-paper appendix has no exemption. Do not count on extra camera-ready space: FAST '26 allowed
  13 / 7 final pages, but FAST '27 final papers are held to the same 12 / 6.
- **Supplemental material** is optional, a single separate PDF without a page limit, anonymized;
  reviewers are not required to read it.
- Everything a reviewer must read to judge the paper lives in those pages; the artifact supports,
  it does not hold the argument.

## Double-blind sweep

FAST review is **double-blind** (in a deployed-systems paper the product or company may be named,
the authors may not): anonymize the PDF and references and refer to your own prior work
in the **third person**. Storage papers leak identity through devices, tools, and traces, so the
surface is wide:

```bash
# Mechanical pass on the submission PDF and any anonymized artifact archive
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|zenodo\.org/record|our (system|lab|group)|acknowledg|grant' | head
unzip -l artifact.zip | grep -Ei '\.git/|\.DS_Store|/home/|/Users/|hostname' | head
grep -rni 'university\|@[a-z0-9.]*\.edu\|internal cluster\|<companyname>' artifact/ --include='*.md' | head
```

The storage-specific leaks: a system named after your lab or product, a cluster/hostname in a
config or SMART dump, a trace hosted on a personal or institutional URL, a datacenter name in a
field study, and commit metadata inside a zipped repository. Re-host artifacts and traces behind an
anonymizing location *before* upload.

## Availability story at submission time

USENIX values sharing. Concretely for the submission:

- State where the code, traces, and scripts will live and, where possible, provide an **anonymized**
  artifact or trace-replay bundle at review time.
- If something cannot be shared (proprietary drives under NDA, production traces with privacy
  limits), say so and why — a silent gap reads worse than a stated, justified exception.
- Pin device models, firmware, and trace identifiers now; they cannot be reconstructed later.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Body over the 12/6-page limit | Desk-reject-grade | Cut or move to the artifact; references don't absorb body text |
| Wrong template (ACM/IEEE, altered margins/font) | Named format-reject ground | Recompile in the USENIX template; recover space editorially |
| Identity leak in PDF, artifact, tool, or trace URL | Anonymity violation | Re-anonymize and re-host; scrub PDF and SMART/config metadata |
| Section written by generative AI, or an author on more than 4 submissions (FAST '28) | Policy violation | Rewrite in the authors' own words; withdraw the excess paper before the cutoff |
| Registered on the wrong deadline's HotCRP | No valid submission there | Re-register on the correct Spring/Fall instance before its cutoff |
| No device/firmware detail in the evaluation | Storage-soundness weakness | Add the testbed table before submission, not in rebuttal |
| Same work under review elsewhere | Concurrent-submission violation | Withdraw one venue; a one-shot revision also blocks parallel submission |

## Final-week order of operations

1. Confirm the target deadline (Spring/Fall) and its HotCRP URL and cutoff.
2. Freeze the body early; references can churn, the storage argument cannot.
3. Finalize the testbed table (devices, firmware, kernel, workloads/traces, device state).
4. Build the anonymized artifact/trace bundle and place its availability statement in the paper.
5. Run the mechanical double-blind checks on the *final* PDF and archive, not drafts.
6. Fill every HotCRP field — topics matching your evidence, conflicts for every coauthor's
   institution and recent collaborators — a day early.
7. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- Both deadline dates and which HotCRP instance is live now.
- The page limit and which USENIX template revision is required.
- Artifact timing, one-shot-revision and shepherding wording, concurrent-submission rules, the author
  cap, and the generative-AI rule (new for FAST '28; its call is still marked preliminary).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue fast-skills   # from a clone of the AJS repository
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
[FAST submission status] ready / blocked / needs work
[Target deadline] Spring / Fall <date + correct HotCRP URL>
[Registration] title/abstract/authors/topics/conflicts locked? yes/no
[Format] pages used (body/refs), USENIX template compliance
[Anonymity] clean / leaks: <where>
[Availability] artifact/trace bundle present? device+firmware provenance stated?
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
