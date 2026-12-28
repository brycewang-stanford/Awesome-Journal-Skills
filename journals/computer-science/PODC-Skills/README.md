# PODC Skills

Twelve agent skills for papers targeting **PODC — the ACM Symposium on Principles of Distributed
Computing**, the SIGACT-SIGOPS flagship for the *theory* of distributed computing. The pack covers
the full arc of a PODC campaign: deciding whether a result is PODC-shaped or belongs at DISC, SPAA,
STOC/FOCS/SODA, or a systems venue; building the model, the theorem, and the proof to the standard
a distributed-theory committee enforces; packaging the PODC 2027
submission, which is **not anonymous**, is capped at 15 pages excluding references, and is posted
publicly; choosing between a regular
paper and a **Brief Announcement**; and delivering the ACM proceedings camera-ready plus the arXiv
full version that carries the complete proofs.

Official basis checked on **2026-12-27** by reading podc.org directly: the **PODC 2027 call for
papers**, committee pages and workshop call, and the PODC 2026 home page and call, which are kept as
history. The ACM Digital Library refuses automated reads. The full trail, including what PODC 2027
has not announced yet, is in
[`resources/official-source-map.md`](resources/official-source-map.md).

> Name-collision warning: **PODC is not PODS.** `PODS` is the ACM Symposium on Principles of
> Database Systems (the SIGMOD-week database-theory venue); PODC is the distributed-computing-theory
> symposium. One letter, two different communities — no fact in this pack derives from PODS.

## What makes PODC different from its siblings

These venue mechanics, verified for the 2027 cycle, drive most of the advice in the skills — and
most of the mistakes made by authors arriving from a systems conference, from sequential theory, or
from DISC:

- **It is a proofs venue, not an artifacts venue.** PODC judges a **model, a theorem, and a proof**.
  There is no artifact evaluation and no badge track; the analogue of "does it run" is "does the
  proof close and are the model and failure assumptions stated honestly." The call does welcome
  "theory, practice, and experimentation", but a distributed *systems* paper with measurements and no
  lesson about principles is usually a mismatch.
- **Two page budgets.** A PODC 2027 regular *submission* is **at most 15 pages** including title and
  abstract and excluding references; anything more goes in an appendix, which may be the full version
  and is read at the committee's discretion. Accepted regular papers then appear in **at most 10
  pages** in **two-column ACM proceedings format**. (In 2026 the submission had no page limit and 10
  read-guaranteed pages.)
- **Not anonymous, and public.** PODC 2027 submissions must carry all authors' names and
  affiliations, and the organizers post every submission publicly soon after the deadline. PODC 2026
  was lightweight double-blind, so verify the wording each cycle.
- **AI disclosure and a rebuttal.** Substantive AI use must be disclosed at submission and in a
  section at the end of the paper; every reviewed submission may send a rebuttal. Each person may be
  on at most five regular submissions.
- **A Brief Announcements track.** Alongside regular papers, PODC accepts **Brief Announcements**
  (submission at most 5 pages; published at up to 3 pages) for work in progress, results announced
  in full elsewhere, or bite-sized contributions — a real strategic option, not a consolation prize.
- **The arXiv full-version norm.** Posting the full version on arXiv (with all proofs) is standard
  and encouraged; PODC does not treat a preprint as a dual-submission problem, and the community
  reads the arXiv version for the proofs the 10 proceedings pages cannot hold.
- **A shared-award ecosystem with DISC.** The **Dijkstra Prize** (decade-of-impact) and the
  **Principles of Distributed Computing Doctoral Dissertation Award** are held **jointly by PODC and
  DISC**; the field treats the two conferences as one theory community with two annual meetings.
- **The distributed model is the whole game.** Message-passing vs. shared memory, synchronous vs.
  asynchronous vs. partial synchrony, crash vs. Byzantine vs. self-stabilizing faults, LOCAL vs.
  CONGEST, round/message/space complexity — the model and the cost measure decide correctness *and*
  novelty. This is what separates PODC from the sequential theory of STOC/FOCS/SODA.

## Skills

| Skill | What it does |
| --- | --- |
| [`podc-topic-selection`](skills/podc-topic-selection/SKILL.md) | Route between PODC and its neighbors (DISC, SPAA, OPODIS/SIROCCO/SSS, STOC/FOCS/SODA, ICDCS/DSN/OSDI, AFT/FC, and the PODS naming trap) by model, cost measure, and calendar. |
| [`podc-workflow`](skills/podc-workflow/SKILL.md) | Run the single-cycle year backward from the February deadline through the review, rebuttal, notification, camera-ready, and the arXiv full version. |
| [`podc-writing-style`](skills/podc-writing-style/SKILL.md) | Build the distributed-theory skeleton: model box, result statement up front, proof architecture, and the 15-page discipline. |
| [`podc-related-work`](skills/podc-related-work/SKILL.md) | Position against the distributed-computing literature (PODC/DISC/SPAA/journals), write model-and-bound-precise deltas, and handle self-citation openly. |
| [`podc-experiments`](skills/podc-experiments/SKILL.md) | The theory analogue of experiments: tight bounds, matching lower bounds, model/assumption stress-tests, and honest optional simulations. |
| [`podc-reproducibility`](skills/podc-reproducibility/SKILL.md) | Reproducibility for a proofs venue: a self-contained proof appendix, checkable model assumptions, and any optional-simulation transparency. |
| [`podc-supplementary`](skills/podc-supplementary/SKILL.md) | Split content between the 15-page body and the appendix/full version so nothing that decides acceptance lives only in the appendix. |
| [`podc-submission`](skills/podc-submission/SKILL.md) | Final audit: abstract registration, template and 15-page limit, author block, AI disclosure, public posting, regular-vs-Brief-Announcement choice, and desk-risk triage. |
| [`podc-review-process`](skills/podc-review-process/SKILL.md) | Model the pipeline — non-anonymous submissions, a PC that reads proofs, a rebuttal, accept/reject with no revision round — and where author leverage exists. |
| [`podc-author-response`](skills/podc-author-response/SKILL.md) | Write the PODC 2027 rebuttal: correct proof misreadings and supply a missing lemma or bound. |
| [`podc-artifact-evaluation`](skills/podc-artifact-evaluation/SKILL.md) | PODC has **no artifact track** — this skill redirects that energy into proof-appendix completeness and model/assumption rigor, the real "evaluation" of a theory paper. |
| [`podc-camera-ready`](skills/podc-camera-ready/SKILL.md) | Compress to the 10-page ACM proceedings format without losing the proof map, complete ACM rights metadata, and post the full version to arXiv. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Sources with URLs and access dates; verified 2027 facts and 2026 history; the access-method note; the list of what is not announced; and the PODC-vs-PODS and PODC-vs-DISC guards. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces plus cross-check sources for when the gateway blocks a direct fetch, and author-side verification passes. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Web-verified PODC papers across contribution shapes (population protocols, wait-free hierarchy, failure detectors, impossibility, distributed graph lower bounds) with self-check questions. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional consensus result's abstract and introduction rebuilt to the PODC arc, before → after. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter for the optional-simulation / proof-checking scripts a theory paper may ship, and the PODC-specific checks the generic kit cannot make. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own marketplace
manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/PODC-Skills
claude plugin install podc-skills
```

Or use the files directly: each `skills/podc-*/SKILL.md` is a standalone instruction file whose
frontmatter `description` tells an agent when to trigger it. Typical invocations:

- "Is this a PODC paper or should it go to DISC/SPAA/PODS?" → `podc-topic-selection`
- "Audit my draft against the PODC 2027 call" → `podc-submission`
- "Should this be a regular paper or a Brief Announcement?" → `podc-submission` / `podc-supplementary`
- "Get my full version and proofs ready for arXiv and the 10-page camera-ready" → `podc-camera-ready`

## Pack structure

```text
PODC-Skills/
├── .claude-plugin/           # plugin.json + marketplace.json (12 skills declared)
├── README.md                 # this file
├── README.zh-CN.md           # 中文说明
├── LICENSE                   # MIT
├── assets/cover.svg          # pack cover
├── skills/
│   └── podc-<topic>/SKILL.md # 12 skills, one directory each
└── resources/
    ├── README.md             # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md        # adapter to optional-simulation / proof tooling
```

## Suggested use

1. **Before writing** — run `podc-topic-selection`; PODC, DISC, and SPAA overlap, and the PODS
   naming trap is real, so choosing by model, cost measure, and calendar matters. Skim the exemplars
   library to see what decade-influential PODC contributions look like.
2. **While proving** — keep `podc-experiments` (the theory analogue: tight/matching bounds) and
   `podc-writing-style` beside the result; a model stated loosely and a proof gap found late cannot
   be retrofitted in the rebuttal.
3. **While writing** — `podc-writing-style` for the body against the worked example,
   `podc-supplementary` for the 15-page/appendix split, `podc-related-work` for
   model-and-bound-precise positioning.
4. **Deadline weeks** — register the abstract before the earlier cutoff, then `podc-submission` end
   to end on the final PDF and the regular-vs-Brief-Announcement choice.
5. **After submission** — `podc-review-process` to calibrate, `podc-author-response` for the
   rebuttal, then `podc-camera-ready` and the arXiv full version — or the routing table in
   `podc-topic-selection` if the decision goes the other way.

## PODC 2027 anchor facts (current cycle, read 2026-12-27)

- PODC 2027 is the **46th** symposium: **Reykjavik University, Iceland**, **June 21-25, 2027**.
  General Chair Michal Dory, Program Chair Seth Gilbert.
- **Calendar (23:59 AoE):** abstract **February 2, 2027**, full paper **February 8, 2027**; rebuttal
  dates, notification, and submission site not yet announced.
- **Format:** regular papers **≤15 pages** including title and abstract, excluding references, plus an
  optional appendix; **Brief Announcements ≤5 pages** including references. 11-point single-column, or
  `\documentclass[acmsmall,nonacm]{acmart}`. Published at ≤10 and ≤3 two-column pages.
- **Review:** submissions **not anonymous** and posted publicly; **rebuttal** for every reviewed
  submission; no journal-style revision round.
- **AI:** substantive use disclosed at submission and in a closing section (policy subject to ACM
  approval).
- **Awards:** best paper and best student paper; selected papers invited to **Distributed Computing**
  and up to two to **JACM**. The **Dijkstra Prize** and the **Doctoral Dissertation Award** are held
  jointly with DISC.

## PODC 2026 history (superseded where it differs)

- PODC 2026 is the **45th** symposium: **Royal Holloway, University of London, Egham, England**,
  **July 6-10, 2026**, co-located with SPAA 2026. Sponsored jointly by **ACM SIGACT and SIGOPS**.
  Program Chair: **Eric Ruppert** (organizing/program page).
- **Calendar:** abstract registration **11 February 2026**, full-paper submission **16 February
  2026** (both 23:59 AoE), notification **29 April 2026**, camera-ready **20 May 2026**, via
  `podc26.hotcrp.com`.
- **Format:** ACM Master template (`acmart`), two-column proceedings. Regular submissions have **no
  page limit** but only the abstract and **first 10 pages after the title page** are guaranteed to
  be read; accepted regular papers appear in **≤10 proceedings pages**. **Brief Announcements**:
  submission **≤5 pages**, published **≤3 pages**.
- **Review:** **lightweight double-blind**, with no rebuttal described in the call.
- **Open access:** APC $250 (ACM/SIG members) or $350 (non-members) outside ACM Open.

## Fact discipline

This pack separates three classes of statement, and the skills are written to keep them
distinguishable:

1. **Verified 2027 facts** — carry dates/budgets and trace to a numbered source in the source map
   (e.g., the Feb 2/8 deadlines, the 15-page limit, the non-anonymous rule, the ≤5/≤3-page Brief
   Announcement).
2. **2026 history** — labeled as such and never applied to PODC 2027.
3. **Not-yet-announced items** — stated as such (the PODC 2027 rebuttal and notification dates, the
   submission site, how submissions are posted, the APC figure, and ACM's approval of the AI rules).

If any statement presents class 2 or 3 material in class 1 voice, treat it as a bug and fix it
against the live official pages.

## Maintenance notes

- Every date and budget above is a **cycle snapshot**. PODC re-decides details per edition —
  including anonymity, page limits, and whether a rebuttal runs — so verify
  the current call before anything else each year.
- PODC has no standing editor-in-chief; the rotating analogue is the per-edition Program Chair and
  committee, appointed under ACM SIGACT/SIGOPS. Since January 1, 2026 ACM proceedings are fully Open
  Access: no APC if the corresponding author's institution is in ACM Open, otherwise an APC at a rate
  set by ACM unless waived ($250 / $350 in the PODC 2026 call; the 2027 call prints no figure). A paid registration is required and
  at least one author presents each accepted paper in person.
- When adding exemplar papers, follow the verification recipe at the end of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — a famous distributed-computing
  result may have appeared at DISC, STOC, FOCS, or in a journal (JACM, *Distributed Computing*)
  rather than at PODC.

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
