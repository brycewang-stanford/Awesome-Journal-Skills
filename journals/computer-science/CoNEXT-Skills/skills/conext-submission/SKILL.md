---
name: conext-submission
description: Use when auditing an ACM CoNEXT submission for HotCRP readiness, covering the choice between the December and June cycles, the mandatory paper-registration step, the ACM acmart page budget (long ≤16 + ≤4 appendix; short ≤10 + ≤2 appendix), double-anonymous review, the mandatory ethics statement, the AI-use description and .bbl upload, the reproducibility badge opt-in due at submission, PACMNET publication, and desk-reject triage before the cutoff.
---

# CoNEXT Submission

Run this audit before uploading to the CoNEXT HotCRP site. CoNEXT research papers are published as
**journal articles in PACMNET** (Proceedings of the ACM on Networking), so the submission is judged
like a journal manuscript that also earns a conference slot. Every number below was read from the
CoNEXT 2027 call and submission instructions, read directly on 2026-12-27 (see
[`../../resources/official-source-map.md`](../../resources/official-source-map.md)); treat them as a
one-cycle snapshot and reopen the live call first.

## Pick the cycle first

CoNEXT runs **two submission cycles a year**, and choosing the wrong one costs months:

- The **December cycle** (for CoNEXT 2027: registration 27 Nov 2026, submission 4 Dec 2026 — now
  closed) gives an earlier notification (31 Mar 2027) and, if you earn a major revision, a revision
  due 28 May 2027.
- The **June cycle** (registration **28 May 2027**, submission **4 June 2027**, 23:59 AoE) is the next
  open deadline and the later entry point into the *same* annual program.
- **A paper rejected at any stage may not return to any CoNEXT deadline within 12 months** of its
  initial submission, so a December reject cannot go to June.

Both feed one conference and one journal (in different PACMNET issues), so the decision is about *readiness and calendar*,
not prestige — submit to the nearer honest deadline your evidence is actually ready for. See
[`conext-workflow`](../conext-workflow/SKILL.md) for the full backward plan from each cutoff.

## The two-step deadline within a cycle

CoNEXT separates **paper registration** from **paper submission**:

- **Registration** locks in title, abstract, authors, and conflicts a week early (June cycle:
  28 May 2027). Miss it and the system will not accept the PDF later.
- **Submission** uploads the anonymized PDF (June cycle: 4 June 2027).

Register with the *real* title and abstract, not a placeholder — it is what the chairs
have for matching papers to reviewers before the PDF arrives, and a registered abstract that
diverges from the final paper can worsen that match (advice; the call does not describe assignment).

## Format and page budget

- **ACM `acmart` template**, single-column 10pt:
  `\documentclass[acmsmall,anonymous,review]{acmart}`, for long and short papers alike. This is the ACM path — do not carry an IEEE two-column
  habit over from a sibling venue's kit.
- **Page budget (CoNEXT 2027; same numbers in the 2026 call):**
  - **Long papers:** ≤ **16 pages** of text and figures, **unlimited references**, up to **4 pages
    of appendices**.
  - **Short papers:** ≤ **10 pages** of text and figures, **unlimited references**, up to **2 pages
    of appendices**.
- Authors may be given up to two extra pages to address review comments; that is not extra space at
  first submission.
- Appendices are for material that supports but does not decide the paper; nothing a reviewer must
  read to accept the paper should live only in an appendix or the artifact (see
  [`conext-supplementary`](../conext-supplementary/SKILL.md)).

## Content the call requires (CoNEXT 2027)

- **Ethics statement — every paper.** A statement or subsection on ethical issues is mandatory; in
  limited cases one sentence disclaiming ethical issues suffices. Papers without one **may be
  rejected**. Mention IRB approval where it applies.
- **AI use — when it applies.** CoNEXT follows the ACM Policy on Authorship (updated May 14, 2026): if
  AI tools were used in conducting the research (code, datasets, charts), describe that use **in the
  body**, not the appendix (for example, in the implementation section). Disclosure of AI
  writing assistance is no longer required.
- **Bibliography source — new in 2027.** Authors are asked to submit the `.bbl` file so references can
  be checked for fabricated entries.
- **Artifact summary — if you plan to release anything.** A summary of the artifacts and how they will
  be made available **must be in the appendix**; accepted papers are checked at camera-ready.

## Double-anonymous sweep

CoNEXT runs **double-anonymous** review: authors and reviewers are mutually hidden. Because
networking papers lean on testbeds, deployments, traces, and operator relationships, the leak
surface is wide:

```bash
# Mechanical pass on the submission PDF and any anonymized artifact archive
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|gitlab|zenodo\.org/record|acknowledg|grant|our (testbed|deployment|university)' | head
unzip -l artifact.zip | grep -Ei '\.git/|\.DS_Store|/home/|/Users/' | head
grep -rniE 'university|@[a-z0-9.]+\.edu|internal hostname|AS[0-9]+ .*our' artifact/ --include='*.md' | head
```

The networking-specific leaks: a testbed or deployment named after your lab, a topology figure
showing internal hostnames or an AS you operate, a trace whose capture point identifies your
institution, a data-availability link pointing at a personal GitHub, and commit metadata inside a
zipped repository. The call says **not to reference external repositories or technical reports that can
identify** the authors or institutions; you may state that code will be released. Uploading a preprint
is acceptable, but do not advertise it on popular mailing lists or social media.

## Reproducibility opt-in at submission time

The optional ACM reproducibility badges are administered by CoNEXT's **reproducibility committee**,
and the critical timing trap is here:

- You must **opt in for ACM badging before the paper submission deadline** — it cannot be added
  later.
- After acceptance you **submit to the artifact evaluation committee by its own deadline** (CoNEXT
  2027 dates were "Coming soon" on 2026-12-27). The older "one page within a week" step was a CoNEXT
  2025 rule and is not in the 2026 or 2027 calls.
- Even if you skip badging, include a data-availability posture: pinned traces/configs and a
  runnable artifact strengthen the review (see [`conext-reproducibility`](../conext-reproducibility/SKILL.md)).

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Main text over the page budget | Breaks a stated limit (the call names no penalty; assume fatal) | Cut or move to the appendix; references are unlimited but do not absorb body text |
| Template altered (margins, shrunk font, wrong `acmart` option) | Breaks the stated format rule (the call names no penalty; assume fatal) | Recompile clean, recover space editorially |
| Identity leak in PDF, artifact, topology figure, or testbed name | Anonymity violation | Re-anonymize and re-host; scrub PDF metadata |
| Abstract/paper not registered by the earlier date | No submission slot exists | Nothing fixes this post-deadline — calendar it now |
| No ethics statement | Named rejection ground | Add the statement or a one-sentence disclaimer |
| AI-built code/data/figures not described in the body | Named rejection ground | Describe the use in the body, not the appendix |
| Paper rejected by CoNEXT less than 12 months ago | Ineligible | Submit elsewhere |
| Wanted a badge but did not opt in before submission | Ineligible for badging | Opt in *now*, before the cutoff |
| Same study under review at SIGCOMM/NSDI/IMC | Dual-submission exposure | Withdraw one venue; verify the current concurrent-submission wording |

## Final-week order of operations

1. Confirm which cycle (December/June) you are targeting and its exact cutoff and time zone.
2. Freeze the body early; references can churn, the argument cannot.
3. Register title/abstract/authors/conflicts well before the registration cutoff.
4. Decide badging and **opt in before submission** if you want it.
5. Put the artifact summary in the appendix if you plan a release; check that nothing you link can
   identify you.
6. Run the mechanical anonymity checks on the *final* PDF and the *final* archive, not drafts.
7. Fill every HotCRP field — topics that match your evidence, conflicts for every coauthor's
   institution and recent collaborators — a day early; late conflicts are the classic midnight
   failure.
8. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- Both cycles' exact dates and time zones, and which cycle you are entering.
- The page budget and which `acmart` variant is required.
- Appendix handling, the reproducibility badge set and opt-in deadline, dual-submission wording, and
  the AI-disclosure and `.bbl` rules (both changed for 2027) — all cycle-volatile; none should be assumed stable.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue conext-skills   # from a clone of the AJS repository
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
[CoNEXT submission status] ready / blocked / needs work
[Cycle] December / June, cutoff date + time zone
[Registration] title/abstract/authors/conflicts locked by the earlier deadline? yes/no
[Format] pages used (body/appendix/refs), acmart compliance
[Anonymity] clean / leaks: <where>
[Required content] ethics statement / AI use in body / .bbl file / artifact summary in appendix?
[12-month bar] not a CoNEXT reject from the last 12 months? yes/no
[Reproducibility] badge opt-in done before submission?
[Fix queue] <ordered, with owners and dates before the cutoff>
```
