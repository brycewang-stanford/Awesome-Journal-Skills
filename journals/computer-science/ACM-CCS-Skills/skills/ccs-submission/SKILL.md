---
name: ccs-submission
description: Use when auditing an ACM CCS submission for HotCRP readiness, dual-cycle abstract registration and full-paper deadlines, the 12-page ACM sigconf body, anonymization, the ethics considerations appendix, artifact-availability posture, dual-submission policy, per-cycle submission caps, desk-reject triggers, and final-week sequencing.
---

# CCS Submission

Use this for a CCS paper submission audit. Reopen the current Call for Papers, the cycle's
HotCRP site, the ACM sigconf template, and the ethics policy before giving deadline-ready
advice, because CCS rules and dates are set per cycle.

## Submission audit

- Confirm the target is the main CCS research track, not a workshop, poster, or the SIGSAC
  co-located events.
- Work from the CCS 2027 deadlines (11:59 PM AoE, UTC-12). First cycle: abstract January 11, full
  paper January 15, online artifacts January 18, 2027. Second cycle: abstract April 12, full
  paper April 19, online artifacts April 22, 2027. The site's news log still calls the posted call a
  draft to be finalized (checked 2026-12-27), so reopen
  https://www.sigsac.org/ccs/CCS2027/cfp.html and HotCRP before acting on a date.
- Register the abstract in HotCRP before the abstract deadline; no abstract, no paper. CCS 2027
  freezes the title, abstract, **author list**, affiliations, and track at that point (CCS 2026
  allowed author changes until the full-paper deadline). The author list cannot be changed at
  camera-ready either.
- Every author needs an ORCID iD in their HotCRP profile by the abstract deadline, and conflicts
  of interest must be declared by then.
- Every author must acknowledge the submission terms by the full-paper deadline (CCS 2027); chase
  co-authors early.
- Confirm the paper is not an SoK or survey: CCS 2026 and CCS 2027 do not accept them (route an SoK to
  IEEE S&P, which may reject surveys without new insight).
- Apply the unaltered ACM `sigconf` two-column template. CCS 2027 sets a 12-page main-text
  limit excluding the bibliography, well-marked appendices, and supplementary material.
  Whitespace and margin tampering is forbidden and is a desk-reject trigger.
- Enforce anonymization: cite your own prior work in the third person, blind references only
  where third-person phrasing is infeasible, and strip identity from text, PDF metadata,
  system names, and repository links.
- Add the mandatory "Open Science" appendix (CCS 2027) after the body and bibliography: list
  every artifact needed to evaluate the contributions and how to reach it, justify anything
  withheld, or state that no artifact is needed. The anonymous URL must be in the paper and on
  HotCRP by the full-paper deadline; the content may follow within 3 days and must not change
  afterwards. Files uploaded to HotCRP as supplementary material get no grace period.
- Pass the new R0 triage (CCS 2027): shortly after the deadline, track chairs reject papers that
  are very hard to understand, have unclear contributions, lack an adequate evaluation, or draw
  unsupported conclusions.
- Place the ethics considerations content in a dedicated "Ethical Considerations" appendix
  after the 12-page body and bibliography whenever the work touches human subjects, user
  data, or real-world vulnerabilities.
- Describe any AI use that bears directly on the research conclusions, including AI-produced
  artifacts, in the methods section. CCS 2027 requires no disclosure for AI help with writing; the
  CCS 2026 "Generative AI Usage" section is not in the 2027 call.
- Decide before uploading the full paper: CCS 2027 permits withdrawal after that only in
  exceptional circumstances with Program Chair approval.
- Respect the per-cycle submission cap (2027: at most 7 papers per author per cycle) and the
  one-cycle rule — a first-cycle reject cannot return the same year.
- Confirm the work is not concurrently under review at another archival venue.
- Check the sender of any CCS message before acting on it: the CCS 2026 site warned on August 24,
  2026 of fraudulent messages impersonating ACM CCS and said to trust only official ACM email
  addresses (read 2026-12-28).

## Blocking risks

- Missing abstract registration, a late abstract or paper upload, or a co-author left off at the
  abstract deadline.
- Overlength main text or an altered `sigconf` template.
- Identity leak in the PDF, metadata, artifact link, or a non-blinded system name.
- Missing ethics considerations section for work that plainly needs one.
- Missing Open Science appendix, or an artifact URL that is empty or changed after the artifact
  deadline.
- Fabricated references, data, or results, or prompt-injection text (both may be desk rejected in
  2027).
- Dual submission to another archival security venue.
- A threat model too vague for reviewers to score the attacker.

## Desk-reject and triage table

| Trigger | Severity at CCS | Repair window |
|---|---|---|
| No registered abstract by the deadline | Cannot submit | None |
| Author missing from the registered list | Author list frozen | None after the abstract deadline |
| Overlength 12-page body or template tampering | Desk reject | None after the deadline |
| Identity leak in PDF or artifact link | Desk reject | None |
| Ethics section missing for human-subjects/vuln work | Desk reject or major flag | Only before the deadline |
| No Open Science appendix | Desk reject | None after the full-paper deadline (the PDF is fixed during the artifact grace period) |
| Empty or changed artifact URL | Desk reject | None after the artifact deadline |
| Clearly immature paper (unclear contribution, no adequate evaluation) | R0 rejection | Only before the deadline |
| Vague threat model | Review-stage damage | Fixable in the writing pass |

## Final-week sequence for an attack-plus-defense paper

1. Freeze the threat model and attacker-capability statement; reviewers score against it.
2. Re-run the adaptive-attack evaluation from logged configs so the PDF and artifact agree.
3. Draft the ethics and responsible-disclosure section against what you actually did.
4. Strip PDF metadata, tool authorship strings, and repository owner names from every link.
5. Check that the PDF's title and abstract match the HotCRP registration exactly.

The abstract, author list, and ORCID iDs come before this sequence, not after it: the first CCS 2027
cycle leaves only 4 days between the abstract and full-paper deadlines.

## Format anchors

- CCS uses a dense two-column `sigconf` layout; wide system diagrams, protocol figures, and
  multi-column result tables that fit a one-column draft overflow, so compress early.
- The page and cap numbers above describe CCS 2027 as posted on 2026-12-27; treat every number as provisional
  and recheck the current CFP before relying on it.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue acm-ccs-skills   # from a clone of the AJS repository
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
[CCS readiness] Ready / Needs fixes / Not ready
[Blocking checks] <abstract-reg / page / anonymity / ethics / dual-submission / cap>
[Threat-model risk] <one issue>
[Desk-reject risk] <one issue>
[Fix order] <ordered fixes before submission>
```
