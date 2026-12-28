# WACV Skills

Twelve agent skills for papers targeting **WACV — the IEEE/CVF Winter Conference on
Applications of Computer Vision**, the applications-first winter member of the Computer
Vision Foundation's four-venue calendar (CVPR in summer, ICCV/ECCV in autumn, WACV in
winter). The pack covers the whole arc of a WACV campaign as it actually runs: choosing the
**Applications, Algorithms, or Evaluations & Datasets track**, deciding **which of two submission rounds** to enter,
building constraint-aware evidence, clearing OpenReview's double-blind checks, executing a
**Revise-and-Resubmit** revision with its **one-page rebuttal**, and landing the paper in CVF open access and IEEE Xplore.

Official basis checked on **2026-12-27**, open items on **2026-12-28**, by direct fetch: the WACV 2027 Call for Papers, Author
Guidelines, author kit, Dates, Reviewer and Area Chair Guidelines, registration, venue and
presentation pages, and the WACV 2026 author guide. The IEEE Computer Society call, CVF
open-access and IEEE Xplore records, dblp, and the `@wacv_official` round statistics were last
checked on 2026-07-09. The full trail — including the items to recheck each cycle —
is in [`resources/official-source-map.md`](resources/official-source-map.md).

**Cycle status (2026-12-28):** WACV 2027 (January 4-8, 2027, Hilton Orlando Lake Buena Vista,
Florida) is the latest published call. Both submission rounds are decided and camera-ready is
closed. No WACV 2028 dates or rules are published yet, so treat everything below as the 2027
rules, not the next ones.

## What makes WACV unlike its CVF siblings

The mechanics that drive every skill in this pack — and that CVPR, ICCV, and ECCV do **not**
share:

- **A two-round, journal-style review.** Round 1 papers get at least three reviews and an
  area-chair recommendation of **Accept**, **Revise and Resubmit**, or **Reject**. Revised
  papers and new submissions are then judged in Round 2, which returns only **Accept** or
  **Reject**. No other CVF venue offers a formal revision path.
- **The revision lap is the main event.** In WACV 2025's Round 1, of 1,381 submissions
  roughly 12% were accepted outright, ~37% rejected, and **~51% invited to revise** — about
  half of that round went on to the Revise-and-Resubmit lap.
- **The rebuttal travels with the revision.** Round 1 reviews and decisions arrive together. A
  paper invited to revise returns with a revised PDF and a **one-page rebuttal**; new Round 2
  papers get **no rebuttal**, and a Round 1 reject cannot re-enter as a new Round 2 paper.
- **Three tracks, three review criteria.** An **Applications track** (judged on systems-level
  innovation, domain novelty, and comparative assessment under real constraints), an
  **Algorithms track** (judged on algorithmic novelty and matched-baseline evaluation), and,
  new in 2027, an **Evaluations & Datasets track** (datasets, benchmarks, evaluation practice).
  Authors pick one primary track, and the choice reshapes the first page.
- **Applications-first identity.** WACV exists to review computer vision that works under
  real-world constraints — low-power inference, data scarcity, in-the-wild robustness — not
  method for its own sake.
- **Familiar CVF plumbing.** Eight pages including figures and tables (references-only
  overflow), double-blind OpenReview submission with a valid-profile-or-desk-reject rule, an
  anonymized supplement, and dual publication in CVF open access (free, watermarked) plus
  IEEE Xplore (version of record). The 2027 kit says "no extra page charges"; chairs rotate each edition,
  so there is no standing editor-in-chief.

## Skills

| Skill | What it does |
| --- | --- |
| [`wacv-topic-selection`](skills/wacv-topic-selection/SKILL.md) | Test whether a project is an applications-under-constraint contribution, route between WACV and CVPR/ICCV/ECCV/3DV/journals, and choose among the three tracks. |
| [`wacv-workflow`](skills/wacv-workflow/SKILL.md) | Run the branching two-round calendar: round/track choice, Round 1 submission, the Accept/Revise-and-Resubmit/Reject fork, the revision with its one-page rebuttal, camera-ready, and the winter conference. |
| [`wacv-writing-style`](skills/wacv-writing-style/SKILL.md) | Write the first page for your track and for the two-round reviewer, so the obvious revision question is answered before it is asked. |
| [`wacv-related-work`](skills/wacv-related-work/SKILL.md) | Cover the vision, sibling-venue, concurrent, and application-domain shelves; keep self-citations double-blind; verify cited "WACV papers" are WACV papers. |
| [`wacv-experiments`](skills/wacv-experiments/SKILL.md) | Build track-appropriate evidence — constraint-aware systems results or matched-baseline novelty — with comparative assessment and honest uncertainty. |
| [`wacv-reproducibility`](skills/wacv-reproducibility/SKILL.md) | Maintain the recipe ledger, reproduce the deployed constraint not just accuracy, and keep paper and artifact in sync across the revision lap. |
| [`wacv-supplementary`](skills/wacv-supplementary/SKILL.md) | Split content between the 8-page body and the anonymized supplement; package videos as evidence without breaking double-blind. |
| [`wacv-artifact-evaluation`](skills/wacv-artifact-evaluation/SKILL.md) | Build the sealed anonymous review artifact and the public release, including constraint reproduction and dataset licensing. |
| [`wacv-submission`](skills/wacv-submission/SKILL.md) | Final OpenReview audit: round and track fields, profiles, page cap, anonymity sweep, dual submission, desk-reject triage. |
| [`wacv-review-process`](skills/wacv-review-process/SKILL.md) | Model the two-round pipeline, the three Round 1 recommendations, the revision-only rebuttal, and where author leverage actually exists. |
| [`wacv-author-response`](skills/wacv-author-response/SKILL.md) | Build the Revise-and-Resubmit package: the revised paper plus the one-page rebuttal that shows the area chair what changed. |
| [`wacv-camera-ready`](skills/wacv-camera-ready/SKILL.md) | Deliver the version of record: de-anonymization, real links, dataset release, CVF/IEEE dual publication, and the winter presentation. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Seventeen official sources with access dates, the verified two-round and formatting facts, the access-method disclosure, and the items to recheck each cycle. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces (both OpenReview round groups) plus five author-side verification passes. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Metadata-verified WACV papers across the Applications and Algorithms tracks (GeoDiffuser, Re-Evaluating LiDAR Scene Flow), plus a sibling-venue misattribution guard. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional applications-track first page rebuilt for the two-round reviewer, before → after. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter to the shared ML-conference reproducibility kit, with WACV-only notes on round-syncing and constraint reproduction. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own marketplace
manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/WACV-Skills
claude plugin install wacv-skills
```

Or use the files directly: each `skills/wacv-*/SKILL.md` is a standalone instruction file
whose frontmatter `description` tells an agent when to fire. Typical invocations:

- "Is this a WACV paper, and which track?" → `wacv-topic-selection`
- "Should I submit in Round 1 or Round 2?" → `wacv-workflow` / `wacv-submission`
- "I got Revise and Resubmit — what now?" → `wacv-author-response` / `wacv-review-process`
- "Audit my draft against WACV's page and anonymity rules" → `wacv-submission`

## Pack structure

```text
WACV-Skills/
├── .claude-plugin/           # plugin.json + marketplace.json (12 skills declared)
├── README.md                 # this file
├── README.zh-CN.md           # 中文说明
├── LICENSE                   # MIT
├── assets/cover.svg          # pack cover
├── skills/
│   └── wacv-<topic>/SKILL.md # 12 skills, one directory each
└── resources/
    ├── README.md             # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md        # adapter to the shared repro kit
```

## Fact discipline

Three classes of statement are kept distinguishable throughout the pack:

1. **Verified facts** — trace to a numbered source in the source map (the two-round model
   and its three Round 1 outcomes, the 2027 dates and tracks, the 8-page-including-figures cap, the double-blind
   OpenReview rule, the WACV 2025 Round 1 statistics, the CVF/IEEE dual publication).
2. **Reported facts** — consistent secondary or single-first-party sources, labeled as such
   (blended acceptance-rate
   bands, best-paper designations, including GeoDiffuser's Best Student Paper).
3. **Items the official pages do not state or have not published** — listed as such in the source
   map (no extra camera-ready page is stated, no detailed camera-ready steps, nothing about WACV 2028).

If a skill states class-2/3 material as class 1, treat it as a bug and fix it against the
live official pages.

## Maintenance notes

- Every date and rule here is a **cycle snapshot**. WACV policies are re-set annually by
  rotating chairs — reopen `wacv.thecvf.com` for the current cycle, and remember it runs
  **two OpenReview groups**, before deadline-sensitive advice.
- WACV 2027's own pages disagree on a few decision dates (October 9 vs October 14, 2026); the
  source map records both.
- The two-round model, the three Round 1 outcomes, and the track structure are
  the load-bearing distinctives — if a future cycle changes them, most of this pack must be
  re-reasoned, not just re-dated.
- When adding exemplars, follow the verification recipe at the bottom of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — a `thecvf.com` URL is
  only a WACV citation if its path reads `WACV20XX`.

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
