---
name: uai-workflow
description: Use when planning a UAI cycle end to end, from venue-fit confirmation through the winter submission deadline, the spring review and author-response phases, the June decision, the July PMLR camera-ready, and the August conference, as one backward-planned calendar with named owners for anonymity, evidence, and packaging tasks.
---

# UAI Workflow

Use this as the project-management layer over the other UAI skills. UAI is a conference
run by the AUAI: there is no editor-in-chief and no rolling submission — one deadline
per year, per-edition chairs, and open-access PMLR publication with no stated author
fee. The UAI 2027 calendar below was read from the official pages on
2026-12-27; recheck the important-dates page before planning anything.

## The UAI 2027 calendar

| Phase | 2027 date | Owner-side work |
|---|---|---|
| Fit decision | months before | Confirm uncertainty is the contribution (uai-topic-selection) |
| Submission opens | Jan 25 | OpenReview accounts (suggested by this date), conflicts, subject areas, reciprocal reviewer chosen |
| Paper deadline | Feb 26, 23:59 AoE | Single PDF (8pp main + AI-use statement + references + appendix), ≤20 MB, ZIP ≤50 MB |
| Bidding and review writing | not posted (2026: Mar 2–9, then Mar 21 – Apr 11) | Nominated authors review; draft anticipated objections |
| Reviews released; discussion with authors | Apr 23–30 | Evidence-anchored replies (uai-author-response) |
| Reviewer–AC/SAC discussion | May 1–7 | Assume silence; the response argues for you |
| Notification | Jun 1 | Triage outcome; celebrate or re-route |
| Camera-ready | Jul 8 | PMLR files, public artifacts (uai-camera-ready) |
| Conference | Aug 16–20, The Carlu, Toronto | Tutorials Mon, main Tue–Thu, workshops Fri |

## Backward plan from the paper deadline

Offsets assume a probabilistic-methods paper with theory and experiments; shift for
your mix, and re-anchor to current official dates:

- **T−10 weeks**: contribution sentence frozen; identifiability/guarantee target named;
  ladder of experiments designed (exact-truth, stress, real).
- **T−8**: core theorem believed and sketched; assumption set labeled A1…An and no
  longer moving.
- **T−6**: exact-truth experiments done; the theorem's prediction visibly matches or
  the paper's story changes now, not at T−1.
- **T−4**: full draft in the UAI template; appendix skeleton mirrors main-text
  numbering; baselines tuned and logged.
- **T−3**: internal mock review against the four criteria (correctness, novelty,
  backing, clarity) by someone outside the project.
- **T−2**: stress and real-data experiments locked; determinism ledger and manifests in
  the artifact; supplementary ZIP assembled from a clean export.
- **T−1**: anonymity sweep of PDF and ZIP; page/size caps verified mechanically;
  OpenReview form fields drafted.
- **T−0**: upload early in the day AoE-wise; re-download and cold-read.

## Role assignments that prevent the classic failures

```yaml
# uai-cycle-owners.yaml — one name per row, no shared ownership
anonymity_sweep:      # PDF + ZIP + metadata; leaks are unfixable after the deadline
evidence_map:         # every claim -> exhibit; updated when any result changes
appendix_integrity:   # body statements == appendix statements after every edit
artifact_build:       # clean-export ZIP, manifest files, size cap
openreview_form:      # profiles, conflicts, subject areas, abstract == PDF abstract
reciprocal_reviewer:  # nominee qualified, available in spring, on at most five submissions
ai_use_statement:     # collects AI-tool use from every coauthor; mandatory in the PDF
response_marshal:     # archives submitted PDF; drafts objection bank before reviews
camera_ready:         # PMLR forms, de-anonymization, public repo tag
presentation:         # poster, spotlight, registration, travel/visa timeline
```

The two most damaging single points of failure at UAI specifically: an unowned
anonymity sweep (appendices inside the reviewed PDF widen the leak surface), and an
unowned appendix-integrity check (deadline-week edits to body theorems silently orphan
their proofs).

## Between decision and conference

- Accepted: the June-to-July window carries camera-ready, artifact publication, and
  registration simultaneously — assign them to different people on day one.
- Rejected: run the axis triage from `uai-review-process` within a week while context
  is fresh; the natural re-route targets (AISTATS, NeurIPS/ICML, CLeaR, or a journal)
  have their own calendars, and reviews in hand are an asset that depreciates.
- Either way: under the 2027 rules each submission's nominated author serves as reviewer or
  area chair, and anyone on three or more submissions must serve. Failing that duty risks
  desk rejection of every paper the reviewer co-authors, so protect reviewing bandwidth
  in spring.

## The cycle archive

One deadline per year means institutional memory is the compounding asset. At each
transition, file into a shared, dated directory:

- The exact uploaded PDF and ZIP (deadline day) — responses must quote these.
- The OpenReview form contents as submitted (screenshot or export).
- All reviews, your responses, and the meta-review (decision day).
- The camera-ready as published, plus the PMLR entry once the volume is live.
- A one-page retrospective: which criterion drew fire, which anticipated objection
  materialized, what the next cycle should do differently.

Groups that skip the retrospective re-learn the same reviewer objection annually.

## Contingency table

| If this happens | Then | Because |
|---|---|---|
| Theorem breaks at T−3 | Demote it to a conjecture + empirical study, or pull the paper | A wrong proof fails correctness; a scoped claim can still pass backing |
| Key experiment unfinished at T−1 | Cut the claim, not the caveats | Claims without exhibits fail the backing criterion |
| Coauthor conflict list incomplete at deadline | Fix profiles before the form, even if tight | Conflict errors poison assignment invisibly |
| Reviews arrive harsher than expected | Run axis triage before drafting anything | Emotion-first responses waste the short window |
| Accepted but presenter cannot travel | Check the current registration page immediately | The 2027 call says "physically or remotely"; 2026 accepted online-only registration, 2027 terms are not posted |
| Rejected with fixable-axis reviews | Target the next honest-fit deadline within the month | Review memory and momentum decay fast |

## First-cycle notes

For a group's first UAI attempt: budget one extra week for OpenReview profile setup
and conflict entry across all authors; expect the two-column template to shrink an
apparently-fitting draft by half a page; and have the mock reviewer score the four
posted criteria explicitly — first-time submissions most often lose on backing, not
on correctness.

## Standing warnings

- Never inherit dates from this file or from memory; the official important-dates page
  is the only calendar.
- Registration fees and online-only terms are not posted for 2027 (checked 2026-12-28; recheck). In 2026 one
  registered author per paper was enough, online-only included, at EUR 200–650 — confirm the
  2027 page before booking travel or promising remote attendance.
- One-deadline venues punish schedule slips brutally: a week late here is a year late.

## Output format

```text
[Cycle position] fit / build / submitted / response / decided / camera-ready / conference
[Next hard date] <official date + source URL>
[Critical path] <three tasks gating the next transition>
[Owner gaps] <rows in the owner map without a name>
[Re-route plan] <standing answer to "if rejected, then where">
```
