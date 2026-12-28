---
name: conext-workflow
description: Use when planning an ACM CoNEXT campaign backward from a deadline, covering the choice between the December and June submission cycles, the mandatory registration step, the one-shot major-revision window, the reproducibility badge opt-in due at submission, PACMNET camera-ready, and presentation — all on CoNEXT's distinctive two-cycles-per-year calendar.
---

# CoNEXT Workflow

Plan the whole campaign backward from the cutoff. CoNEXT's defining feature is **two submission
cycles a year** — a **December** deadline and a **June** deadline — both feeding one annual program
and the PACMNET journal. The first decision is therefore not "when do I write?" but "which
cycle am I targeting, and is my evidence ready for it?" Every date below is from the CoNEXT 2027 call
(Rio de Janeiro; conference dates 6-9 December 2027 still marked "to be confirmed"), read on
2026-12-27 (see [`../../resources/official-source-map.md`](../../resources/official-source-map.md));
reopen the live Important Dates section before committing.

## Choose the cycle

```text
[December cycle]  CLOSED: register 27 Nov 2026 -> submit 4 Dec 2026 -> early-reject Feb 2027
                  -> notify 31 Mar 2027 -> camera-ready 30 Apr 2027 -> June 2027 PACMNET issue
   (major revision path) revision due 28 May 2027 -> final decision 21 Jun 2027
                  -> camera-ready 30 Jul 2027 -> September 2027 issue
[June cycle]      NEXT OPEN: register 28 May 2027 -> submit 4 Jun 2027 -> early-reject late Jul-early Aug
                  -> notify 10 Sep 2027 -> camera-ready 11 Oct 2027 -> December 2027 issue
   (major revision path) revision due 12 Nov 2027 -> final decision 14 Dec 2027
                  -> camera-ready 21 Jan 2028 -> March 2028 issue
```
All cutoffs are 23:59 AoE.

- Target the **nearer honest deadline** your evidence is actually ready for. A half-finished testbed
  campaign rushed into December scores worse than a complete one in June.
- If you earn a one-shot major revision in the December cycle, the **revision is due in late May** and
  gets its own final decision in June; it is not a new submission to the June cycle.
- **A rejection closes both doors for a year.** Papers rejected at any stage may not be resubmitted to
  *any* CoNEXT deadline within **12 months** of the initial submission, so do not spend the December
  slot on a draft you plan to "fix for June".
- Both cycles publish in **PACMNET**; the issue you land in depends on your cycle and revision path.
  A June-cycle major revision is decided on 14 Dec 2027, after the conference (6-9 Dec 2027); the call
  does not say at which edition it is presented, so ask the chairs before booking travel.

## Backward plan from a chosen cutoff (T = submission day)

```text
T minus 12-16 weeks  Lock the contribution and the evaluation platform (testbed/deployment/trace).
                     Run conext-topic-selection: CoNEXT vs SIGCOMM/NSDI/IMC, and December vs June.
T minus 8-12 weeks   Build evidence with conext-experiments + conext-reproducibility. Pin traces,
                     configs, firmware/OS versions NOW — they cannot be reconstructed later.
T minus 4-8 weeks    Draft against conext-writing-style and the worked example. Positioning with
                     conext-related-work. Decide the body/appendix/artifact split (conext-supplementary).
T minus 2 weeks      Freeze the body. Build the anonymized artifact. Decide badging.
T minus 1 week       REGISTER (title/abstract/authors/conflicts). OPT IN for the reproducibility
                     badge before the submission deadline if you want it.
T minus 1-2 days     conext-submission end to end: acmart budget, ethics statement, AI-use
                     description, .bbl file, double-anonymous sweep, HotCRP fields, conflicts.
T                    Submit; re-download and read the uploaded PDF cold.
```

## After submission

```text
[Early-reject window]   Some cycles notify clearly-below-bar papers partway through. No action but
                        to plan a sibling venue if it comes (the 12-month bar applies).
[Reviews / discussion]  "Multiple rounds of scrutiny" per the call. The 2025-2027 calls mention no
                        rebuttal; plan for none unless the PC writes to you.
[Decision]              Accept / Reject / one-shot major revision.
[One-shot revision]     ~2 months to address the minimum-necessary changes; re-read once, "to the
                        extent possible" by the same reviewers. Submit the revised paper, a cover
                        letter, and a change-marked version (conext-author-response).
[Accept]                Camera-ready to acmart + PACMNET metadata (conext-camera-ready). If you opted
                        in for badges, submit to the artifact evaluation committee by its deadline
                        (conext-artifact-evaluation).
[Reject]                Reroute via conext-topic-selection to a sibling venue. No CoNEXT deadline is
                        open to the paper for 12 months from its initial submission.
```

## Roles and hand-offs

- **Registration owner** — one author confirms title/abstract/authors/conflicts before the earlier
  registration cutoff; a missed registration means no submission slot.
- **Artifact owner** — pins traces/configs and stages the anonymized artifact; owns the badge opt-in
  before submission and the artifact-committee submission after acceptance.
- **Anonymity owner** — runs the double-anonymous sweep on the final PDF, figures (topologies!), and
  archive, and on the major-revision response letter.
- **Revision owner** — after a one-shot revision decision, the corresponding author maps each required
  change to a marked edit and assembles the cover letter and change-marked version.

## Calendar hygiene

- Confirm **both** cycles' exact dates and time zones each year; CoNEXT re-posts them per edition.
- Do not assume the December and June cycles share every rule (page budget, revision window); verify
  the one you are in.
- Watch the co-located **Student Workshop** and any workshops if a shorter or student-facing venue
  fits ongoing work better (see [`conext-topic-selection`](../conext-topic-selection/SKILL.md)).

## Output format

```text
[Target] CoNEXT <year>, <December | June> cycle, submission <date + time zone>
[Backward plan] <milestones with dates: platform freeze, evidence, draft, register, opt-in, submit>
[Risk] <the milestone most likely to slip, and the fallback cycle (if never submitted) or venue>
[Post-submission] <decision-contingent branches: revision window, camera-ready, badge>
```
