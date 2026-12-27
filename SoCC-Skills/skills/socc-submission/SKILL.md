---
name: socc-submission
description: Use when auditing an ACM SoCC (Symposium on Cloud Computing) research-paper submission for HotCRP readiness, covering the abstract+paper deadlines per round, the submission categories, the acmart/sigconf 12-page (full, industry) or 6-page (short, vision) budget with unlimited references, dual-anonymous review, AI-use disclosure, the reserve-reviewer rule, the systems-and-data reproducibility posture, and desk-reject triage before the AoE cutoff.
---

# SoCC Submission

Run this audit before uploading to the SoCC HotCRP site (`socc26.hotcrp.com` for the 2026 cycle).
SoCC — the ACM Symposium on Cloud Computing — is the only venue **jointly sponsored by SIGMOD and
SIGOPS**, so your paper is read by both systems and data-management reviewers and must satisfy
both. Every number below was read directly from the SoCC 2026 call on 2026-12-27 (see
`resources/official-source-map.md`). SoCC 2026 is over and no SoCC 2027 call is published, so treat
them as a one-cycle snapshot and reopen the live call first.

## The SoCC 2026 two-round calendar

SoCC 2026 ran **two review rounds**, each with its own abstract, submission, author-response, and
notification dates. This is not a standing rule: SoCC 2024 and 2025 had one July deadline each.
For SoCC 2026:

- **Round 1:** abstract 6 Feb 2026, paper 13 Feb 2026, response 12-14 Apr 2026, notify 29 Apr 2026.
- **Round 2:** abstract 7 Jul 2026, paper 14 Jul 2026 (AoE), response 10-12 Sep 2026, notify 26
  Sep 2026. Camera-ready for the edition: 17 Oct 2026.

Two consequences to internalize:

- **Abstract registration precedes the paper by ~a week within the round.** Register the real
  title and abstract; the abstract drives reviewer bidding.
- **A Round-1 reject cannot be resubmitted to Round 2** of the same year. Choose the round you are
  genuinely ready for — a rushed Round-1 submission does not buy a cheap second attempt months
  later. Verify the exact dates and the no-resubmission rule on the live HotCRP deadlines page.

## Format and page budget

- **ACM Primary Article Template**, `sigconf` proceedings format, submitted anonymized:
  `\documentclass[sigconf, review, anonymous]{acmart}`, **9pt** (the 2025 call used
  `[sigconf, anonymous]`). This is the ACM `acmart` path — not the
  USENIX template that OSDI/NSDI/ATC use. Do not carry a USENIX-format habit across.
- **Page budget (verify per cycle):** **full research papers 12 pages** for all text and figures,
  **plus unlimited references**; **short research papers 6 pages** plus unlimited references;
  **industry papers 12** and **vision papers 6**, each plus unlimited references. State the paper type
  (research full, research short, industry, vision) as the **subtitle**. The
  unlimited-reference allowance is generous — but everything a reviewer must read to judge the
  paper lives in the 12 (or 6) pages, not in an appendix.
- Single PDF, US-Letter, ≤10 MB. Margins, font, and spacing are fixed by `acmart`; recover space
  by editing, not by tampering with the template. Violating length, file type or formatting means
  rejection without review.
- **Industry papers** need at least one author with a non-academic affiliation. **Vision papers** are
  judged on insight and need no full implementation.

## AI-use disclosure and the reserve reviewer (2026 call)

- SoCC applies the ACM authorship policy: AI tools cannot be authors, and using generative AI to
  create content is permitted but **must be fully disclosed in the paper**, for example in the
  Acknowledgements. Word the disclosure so that it does not identify the authors.
- At least one **senior author** (PhD five or more years ago) per paper had to register as a **reserve
  reviewer** on the submission form and on TPMS with the same email. Exempt: papers with no senior
  author, with a senior author on the PC, or whose senior authors are all new to the field, chairing a
  related conference, or excused by the chairs. Non-compliance may lead to desk rejection.

## Dual-anonymous sweep

SoCC review is **dual-anonymous**: reviewers do not see authors and authors do not see reviewers.
Industry papers may name the company and product, but not the authors. Preprints, technical reports,
talks and social media are permitted, but the submission must use a **system/project name different
from any used there**.
Because cloud-systems papers lean on deployments, traces, and named infrastructure, the leak
surface is wide:

```bash
# Mechanical pass on the submission PDF and any released artifact archive
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|zenodo\.org/record|our (cluster|company|team|deployment)|acknowledg|grant' | head
unzip -l artifact.zip | grep -Ei '\.git/|\.DS_Store|/home/|/Users/|internal' | head
```

The SoCC-specific leaks: a cluster or datacenter name, a cloud provider or product hint that only
your team runs, a trace named after your organization, a system named after your lab, and a
data-availability link pointing at a personal or corporate repository. Anonymize traces and
re-host artifacts behind an anonymizing service *before* upload.

## Reproducibility posture at submission time

SoCC is a systems-and-data venue; reviewers expect an inspectable evidence trail:

- Describe the **testbed / cluster**, the **workloads or traces**, and the **measurement scripts**
  that produce the paper's figures — enough that a reviewer believes the numbers are reproducible.
- Provide an **anonymized** artifact link or archived supplement where possible; released code,
  workload generators, and traces strengthen both the systems and the data reading of the paper.
- If a production trace or deployment cannot be shared (confidentiality), say so and why, and give
  what can be shared (a synthetic generator, aggregate statistics).

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Main text over the 12/6-page budget | Desk-reject-grade | Cut or compress; unlimited references do not absorb body text |
| Wrong template (USENIX habit) or altered acmart | Named desk-reject ground | Recompile clean in `acmart` sigconf 9pt |
| Identity leak in PDF, trace name, cluster, or system name | Anonymity violation | Re-anonymize and re-host; scrub PDF metadata |
| Abstract not registered by the round's earlier date | No submission slot exists | Nothing fixes this post-AoE — calendar it now |
| Round-1 reject reused in Round 2 | Policy violation | Not allowed in the 2026 edition; reroute or wait a full cycle |
| Generative-AI use not disclosed in the paper | Policy violation | Add the disclosure before upload |
| No reserve reviewer registered and no exemption | Possible desk reject | Register a senior author on the form and TPMS |
| System name matches the public preprint | Anonymity violation | Rename the system in the submission |
| Same work under review elsewhere | Dual-submission exposure | Withdraw one venue; verify the current concurrent-submission wording |

## Final-week order of operations

1. Freeze the system and the measurements early; text can churn, the numbers cannot.
2. Register title/abstract/authors/conflicts and the reserve reviewer before the round's abstract cutoff.
3. Assemble the anonymized artifact (trace-replay harness, testbed scripts) and place its link in
   the paper.
4. Run the mechanical anonymity checks on the *final* PDF and the *final* archive, not drafts.
5. Fill every HotCRP field — subject tags matching both the systems and data facets, conflicts for
   every coauthor's institution and recent collaborators — a day early.
6. Re-download the uploaded PDF and read it cold to confirm it is the file you meant.

## Reverify each cycle

- The number of rounds, both rounds' dates, AoE cutoffs, and the no-cross-round-resubmission rule.
- The page budget and which acmart revision / font size is required.
- Rebuttal format, artifact-track existence and timing, dual-submission wording, the reserve-reviewer
  policy, and the AI-disclosure rule — all cycle-volatile; none should be assumed stable.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue socc-skills   # from a clone of the AJS repository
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
[SoCC submission status] ready / blocked / needs work
[Round] round 1 / round 2; abstract + paper registered by the round's cutoffs? yes/no
[Format] category + subtitle, pages used (body only), acmart sigconf 9pt compliance
[Anonymity] clean / leaks: <where: trace/cluster/system/link>
[Declarations] AI use disclosed in the paper? reserve reviewer registered or exempt?
[Reproducibility] testbed + workloads described? artifact link present?
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
