---
name: stoc-workflow
description: Use when planning a STOC (ACM Symposium on Theory of Computing) project calendar — backward planning to the early-November deadline, the STOC/FOCS alternating two-deadline year that theory groups schedule around, the author video, full-version and camera-ready milestones, and the June conference endpoint.
---

# STOC Workflow

STOC is a conference with per-edition leadership, not a journal: SIGACT appoints
a fresh program committee and chair every year (STOC 2027: PC chair Shachar
Lovett; verified 2026-12-27 via the CFP), and there is no standing editor.
Publication is open access and **may carry an article processing charge**: papers
not covered by an ACM Open institution can owe an APC unless ACM grants a waiver.
Anchor timeline, 2027 cycle: papers November 2, 2026 (11:59pm AoE); author video two
weeks later; notification by February 1, 2027; camera-ready April 1, 2027; conference
June 6–10, 2027, Atlanta, as part of FCRC, with an AI day on June 11. Every date below
is that cycle's snapshot — reopen `acm-stoc.org` for the live year before acting on
any of them.

## The two-beat theory year

The field's real planning unit is not one deadline but the STOC/FOCS pair:
STOC submissions close in early November for a June conference; FOCS closes in
early April for a fall conference (FOCS 2026: deadline April 1, 2026, 21:00
UTC; conference November 8–11, 2026, New York — verified 2026-07-08; no FOCS 2027
call was online on 2026-12-27). The same
community, largely overlapping reviewer pools, near-identical scope. Strategic
consequences:

| Situation in late October | Sound play |
|---|---|
| Result complete, writing strong | Submit to STOC |
| Proof complete, writing weak | Submit only if the overview can be made honest in time; a rushed overview at a no-rebuttal venue is unrecoverable |
| One lemma still open | Hold for FOCS in April; five months closes lemmas |
| STOC rejection arrives Feb 1 | Two months to repair for FOCS — enough for presentation surgery, rarely enough for new mathematics |
| Result claimed by concurrent preprint | Post to arXiv immediately for priority, then decide venue calmly |

A result that misses both beats simply waits; nothing in theory culture
penalizes a strong paper for arriving one cycle later, but plenty penalizes a
broken proof for arriving on time.

## Backward plan to a November deadline

- **T−16 weeks:** the mathematical result exists in believed-complete form.
  Everything after this is verification and writing; theorem-proving scheduled
  inside the writing window is the classic failure.
- **T−12 weeks:** full proofs written out (full-version draft), not just notes.
  Writing proofs *is* verification at this venue; gaps surface only under the
  discipline of complete prose.
- **T−8 weeks:** internal verification pass — each theorem checked by a
  coauthor who did not draft its proof (`stoc-reproducibility`'s workflow).
- **T−6 weeks:** extract the extended abstract from the full version: choose
  the twelve-page story, write the technical overview (`stoc-writing-style`).
- **T−3 weeks:** hostile-read by a colleague outside the sub-area; their
  confusion map drives the final overview rewrite.
- **T−1 week:** literature re-sweep (arXiv/ECCC), objection-ledger check
  (`stoc-author-response`), author-block and HotCRP dry run
  (`stoc-submission`). If opting into pre-submission AI feedback, the paper must
  be done here.
- **T:** upload with hours to spare; the clock changes by cycle (4:59pm US-Eastern
  for 2026, 11:59pm AoE for 2027).
- **T+2 weeks (STOC 2027):** the required 20–30 minute author video is due; a paper
  without one is considered withdrawn.

## Between submission and decision (Nov–Feb)

- Post or refresh the arXiv/ECCC version. STOC 2027 recommends it (the organizers
  make every submission public anyway); STOC 2026 also allowed preprints.
- Keep a corrections file: any bug or improvement found post-submission goes in
  it, dated. If a chair-mediated query arrives, answers come from this file; if
  acceptance arrives, it becomes the camera-ready worklist.
- Do not silently rewrite the posted preprint mid-review in ways that diverge
  from the submitted PDF; reviewers may be reading both.

## From acceptance to the conference (Feb–Jun)

1. Triage the corrections file into camera-ready fixes vs. full-version-only
   improvements (`stoc-camera-ready`).
2. Hit the camera-ready deadline (April 1, 2027) with the 12-page `acmart` sigconf
   version, and keep a public full version with complete proofs. STOC 2026 expected that
   full version by camera-ready; STOC 2027 instead posts the submissions themselves.
3. Prepare the TheoryFest talk: one theorem, one technique, one open problem;
   rehearse to the announced slot length. Poster/workshop add-ons follow the
   program announcement (待核实 per cycle).
4. Register: one author of each accepted paper is expected to register and present.
   If travel restrictions may leave no author able to attend, contact the program chair
   3–4 weeks before the conference (STOC 2027 CFP).

## The cycle at a glance (STOC 2027 snapshot)

```text
2026-11-02  STOC paper deadline, 11:59pm AoE (HotCRP)
2026-11-16  author video deadline, AoE (header and conference page say 11-17)
2027-02-01  decisions out (at the latest)
2027-02..03 accepted: corrections triage, ACM reformat, talk draft
            rejected: repair memo -> FOCS decision point
2027-04-01  camera-ready; also workshop-proposal deadline
2027-06-06  STOC opens, Atlanta (FCRC); AI day on 2027-06-11
FOCS 2027   deadline not published as of 2026-12-27 (FOCS 2026 was April 1)
```

Print the equivalent table for the live year from the current CFPs before
using it; both venues move their dates by days-to-weeks between cycles.

## Ownership map for multi-author teams

Name one owner each for: proof verification, the twelve-page story, the
literature sweep, format and disclosure compliance, the author video, and the
full-version release.
The two that slip when shared are verification ("I thought you checked Lemma
5") and the full version ("the arXiv update can wait") — both are
reputation-priced at this venue.

## Cycle-volatility warnings

- Deadlines, the guaranteed-read window, the anonymity rule (double-blind in 2026,
  named in 2027), the video and submission-cap experiments, and AI feedback are
  re-set annually in the CFP; the conference week changes shape too (a standalone
  TheoryFest in 2026, part of FCRC in 2027).
- FOCS mechanics are set independently by the IEEE TCMF side; never infer one
  venue's rules from the other's.

## Output format

```text
[Current stage] proving / verifying / writing / submitted / decided / camera-ready
[Beat decision] STOC <year> / FOCS <year> / hold one cycle
[Backward plan] <next two milestones with dates>
[Corrections file] empty / <n> entries pending
[Owner map] <verification, story, literature, compliance, full version>
```
