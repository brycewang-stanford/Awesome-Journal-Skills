---
name: kdd-submission
description: Use when auditing a KDD submission for readiness in either cycle, covering Research vs ADS track declaration, OpenReview profile completeness for all authors, the ACM sigconf 8-content-page budget, double-blind checks, in-paper artifact references, resubmission declarations, and desk-reject triggers specific to ACM SIGKDD.
---

# KDD Submission

Run this audit twice: once when the abstract is registered, once before the full-paper
deadline. KDD's abstract and paper deadlines are about a week apart in each cycle
(**KDD 2027 Cycle 2, open now: abstract January 18, 2027, paper January 25, 2027**, end-of-day
AoE, no extensions; Cycle 1 closed in July 2026), and several failure modes below must be
fixed **before the abstract deadline** — the author list, including order, is frozen then, and
a placeholder abstract is a desk reject. The ADS OpenReview form shows a later closing time
(January 19, 19:59 UTC) than its CFP; plan for the CFP's end of January 18 AoE. Older KDD pages say "the February 2027
deadline"; the dated Cycle 2 calls supersede that. Reopen the current track CFP first — every
number here is a KDD 2027 Cycle 2 anchor (re-verified 2026-12-27), not a permanent rule.

## Track and cycle declaration

- One paper, one track: a paper may be submitted to a single KDD track only, and there are no
  transfers between tracks. If the team is still arguing about track choice at
  submission week, run `kdd-topic-selection` before anything else.
- Check the per-author cap for the track (KDD 2027 Cycle 2: Research **5**, down from 7 in
  Cycle 1; ADS 5; AI for Sciences 4; Datasets and Benchmarks 2); papers beyond the cap, by
  submission ID, are desk-rejected. In Research, an author who has never published at
  KDD/WSDM/WWW/ICML/NeurIPS/ICLR or another top-tier conference is limited to **1**.
- Nominate at least one qualified reviewer from the authors of each submission; neglected
  reviewing duty can desk-reject every submission that person co-authors.
- The Research form asks for related papers under review elsewhere that share an author;
  failing to disclose them is ground for desk rejection. In Datasets and Benchmarks, withdrawn
  and desk-rejected papers still count toward the cap of 2.
- Confirm which cycle the deadline belongs to. A team planning around "the KDD
  deadline" without naming the cycle is planning around the wrong date half the time.
- Resubmissions from a prior cycle's Resubmit decision must be flagged in the form,
  must carry the previous OpenReview forum id, and must prepend a one-page summary of
  changes as the first page of the PDF (one page only, not counted in the 8). Omitting the summary page wastes the
  resubmission advantage.
- A paper **rejected** in Cycle 1, or withdrawn after its reviews arrived, may not go to
  Cycle 2, even as a "fresh" submission (Research and ADS calls; the FAQ states a one-year wait).

## OpenReview profile gate

KDD 2027 requires a **complete OpenReview profile for every listed author**, not just
the submitter: institutional affiliations covering at least the past five years,
homepage, DBLP link where prior publications exist, ORCID, advisors, and recent
publications; an incomplete profile is grounds for desk rejection, and a profile
without an institutional email can take up to two weeks to be moderated — for the January 18,
2027 abstract deadline, that means creating it by January 4. Incomplete
co-author profiles are a pre-deadline blocker that no one
person can fix alone — chase them at abstract time, not on deadline night.

## Format audit

The Research Track submission is **up to 8 content pages**, followed by references and an
optional appendix with no page limit, in the double-column ACM format. Only the
Research Track is double-blind in KDD 2027; ADS, Datasets and Benchmarks, and AI for
Sciences are single-blind and list author names and affiliations (drop `anonymous`).
Datasets and Benchmarks submissions must also make code and data available for review at
submission, and AI for Sciences needs a "Limitations and Ethical Considerations" section
inside the 8 pages (Cycle 2 takes no extended abstracts):

```latex
% KDD 2027 Research Track recommended setting (verify against the current CFP)
\documentclass[sigconf,anonymous,review]{acmart}
% - sigconf: ACM conference two-column layout
% - anonymous: strips author block for double-blind review
% - review: adds line numbers reviewers cite in their reports
% Do NOT tweak \baselineskip, margins, or font sizes; ACM/TAPS tooling and
% chairs both detect a modified acmart.
```

- Content beyond page 8 that is not references or appendix is a desk-level risk; move
  it or cut it, never squeeze it.
- Anonymity must survive the appendix and the referenced repository: author names,
  affiliations, acknowledgements, grant numbers, institutional dataset names, and
  git history are all leak surfaces. The Research call does allow naming organizations that
  provided datasets, hosted experiments, or deployed the solution; do not identify one as your
  own affiliation.
- Reference the code/data repository **inside the PDF**: KDD's rebuttal and discussion
  phases forbid hyperlinks, so a repository not cited at submission time is invisible
  to reviewers forever.
- Generative AI: the KDD 2027 Cycle 2 calls defer to ACM's authorship policy and
  generative-AI FAQ and state no separate author disclosure step in any track. In Cycle 1, AI
  for Sciences required a "Generative AI Usage" section and Datasets and Benchmarks required
  disclosure in the submission form; Cycle 2 repeats neither. The Research form (read
  2026-12-27) makes you acknowledge ACM's AI policy, so make any disclosure that policy requires
  in the paper. The AI for Sciences form was not posted yet; check it when it opens.

## Desk-reject and severity table

| Trigger | Track affected | Severity | Fixable after deadline? |
|---|---|---|---|
| Missing post-launch performance quantification | ADS | Desk reject per the KDD 2027 CFP | No |
| More papers than the per-author cap | All | Desk reject of the excess papers | No |
| Content pages over the budget | All | Desk reject per the CFPs | No |
| Identity leak in PDF, appendix, or repo | Research (double-blind) | Desk-level or chair flag | No |
| Author names or affiliations missing from the PDF | ADS, AI for Sciences | Desk reject per the CFPs | No |
| Incomplete co-author OpenReview profile | All | "Sufficient ground for desk rejection" | Only before deadline |
| Undeclared resubmission of a Resubmit paper | Research, ADS | Loses resubmission standing | No |
| Same paper in two KDD tracks | All | Not allowed: single-track rule | No |
| Paper rejected in Cycle 1 sent to Cycle 2 | Research, ADS, D&B; AI4Sciences for its own rejects | Barred by the CFP | No |
| Placeholder abstract | All | Desk reject | No |
| Repository link absent from PDF | All | Datasets & Benchmarks: breaks the code-and-data-at-submission rule; elsewhere not fatal, but unrepairable in rebuttal | No |

## Final-week sequence

1. Freeze the track and cycle declaration; verify the OpenReview group id matches
   (Cycle 2: `KDD.org/2027/Research_Track_Cycle_2`, `Applied_Data_Science_Track_Cycle_2`,
   `Datasets_and_Benchmarks_Track_Cycle_2`, `AI4Sciences_Track_Cycle_2`).
2. Sweep all co-author profiles against the completeness list above.
3. Rebuild the PDF from a clean acmart checkout; confirm 8 content pages and that the
   appendix starts after the references.
4. Anonymize the artifact: fresh repo without history, no institutional paths, README
   free of names; cite it in the paper body.
5. For ADS: point at the exact section and table quantifying post-launch performance —
   if a reviewer cannot find it in 30 seconds, neither will the desk check.
6. Register the abstract early in the week; upload the paper with hours, not minutes,
   of margin against AoE.

## Vignette: an ADS submission that nearly desk-rejected itself

A payments team submits their deployed risk model to the ADS track. The draft's
evaluation section leads with offline AUC across four benchmark datasets — strong
work, but the post-launch numbers sit in a single sentence inside the conclusion
("since launch, chargebacks decreased"). Under the KDD 2027 ADS rule this reads as
unquantified deployment evidence: no metric definition, no window, no baseline
period. The audit fix costs one evening, not one experiment:

- Promote the production measurement to its own section with a table: metric
  definition, measurement window, traffic share, before/after or A/B values.
- Demote two of the four offline benchmarks to the appendix; ADS reviewers weight
  the online table far above the third and fourth offline dataset.
- Add one paragraph on what the offline metrics failed to predict about online
  behavior — the lessons-learned register the track exists for.

The general lesson: at submission time, audit *findability* of the track's gate
evidence, not just its existence.

## Cross-cycle edge cases

- A paper **rejected** (not Resubmitted) in KDD 2027 Cycle 1 may **not** return in Cycle 2, even
  substantially rewritten: the CFPs say it "should not be re-submitted as a fresh submission",
  and the FAQ gives a one-year wait (KDD 2028's first deadline). The FAQ's one exception is a
  different track when the rejection was for misfit with the original track, at that track's
  discretion. The same wait applies to papers withdrawn after reviews were released.
- Withdrawal closes at the end of the rebuttal period (April 4, 2027 for Cycle 2).
- A Resubmit paper whose authors switch tracks (Research → ADS) loses its Resubmit standing:
  the FAQ treats it as a regular submission, processed without the previous reviews. Standing
  also expires if the paper skips the immediately following cycle.
- No author can be added, removed or reordered after the abstract deadline (only spelling and
  new-affiliation fixes). A Resubmit paper may change its authors, but only before that
  deadline, and every new name needs a complete OpenReview profile.
- The abstract registered at the abstract deadline should match the final framing;
  bait-and-switch abstracts (registered as graph mining, submitted as LLM prompting)
  risk desk rejection as well as mis-bidding.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue kdd-skills   # from a clone of the AJS repository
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
[KDD readiness] Ready / Needs fixes / Not ready
[Track x cycle] Research|ADS|D&B|AI4Sciences x Cycle 1|Cycle 2 (source: current CFP)
[Blocking checks] <profiles/pages/anonymity/track duplication/resubmission flag>
[ADS deployment gate] quantified post-launch evidence: present / absent / N-A (Research)
[Artifact visibility] repo cited in PDF: yes / no
[Fix order] <ordered fixes before the AoE deadline>
```
