# ICRA Skills

Twelve agent skills for papers targeting **ICRA — the IEEE International Conference
on Robotics and Automation**, the flagship conference of the IEEE Robotics and
Automation Society (RAS) and the largest annual robotics deadline. The pack covers
the whole arc: deciding whether a project is ICRA-shaped (and whether it should
travel as a direct conference paper or as an **RA-L journal paper with conference
presentation**), building real-robot evidence, producing the video attachment,
surviving a review pipeline with **no rebuttal**, and landing the camera-ready in
IEEE Xplore.

Official basis re-checked on **2026-12-27**: the ICRA 2027 (Seoul) call, registration
and announcement pages, the ICRA 2026 (Vienna) call and final-submission pages, and the
IEEE RAS policy, reviewer and RA-L pages. The `ieee-icra.org` and `ieee-ras.org` sites
sometimes refuse scripted fetches; they were read as Wayback Machine snapshots (dates in
the map) and then checked against the live pages. PaperPlaza was read directly. The full trail — including the items to
recheck each cycle — is in [`resources/official-source-map.md`](resources/official-source-map.md).

## What makes ICRA different from its siblings

These venue mechanics, verified for the 2027 cycle, drive the advice in the skills
— and most of the mistakes made by authors arriving from ML conferences:

- **Two roads to the same podium.** A direct ICRA submission (one September
  deadline) and an RA-L journal paper transferred for conference presentation
  (rolling deadline, revisions possible, journal publication) both end on an ICRA
  stage. Choosing between them is a strategic decision this pack teaches
  explicitly.
- **No rebuttal.** In the classic ICRA pipeline, reviews arrive together with the
  January decision. Objections must be pre-answered in the paper, and the video
  attachment functions as the asynchronous rebuttal.
- **The video is a first-class artifact.** Up to 180 seconds and 20 MB, uploaded
  only in fixed windows (one of which closes *after* the paper deadline); prepare it
  as if a reviewer may open it before reading the paper.
- **Tight page geometry, no appendix.** ICRA 2026 and 2027 allow 8 pages *total
  including references*, at submission and in the final version. There is no
  supplementary PDF; everything load-bearing lives in the body.
- **Double-anonymous since 2026.** ICRA 2025 was single-blind; 2026 and 2027 are
  double-anonymous. Habits like "our previous platform [7]" and lab-branded video
  footage are desk risks.
- **AI use must be disclosed.** AI-generated text, figures, images, or code go in the
  acknowledgments section with the system and the sections named. A disqualified paper
  gets no registration refund.
- **Hardware evidence.** Report trial counts, success criteria, failure
  taxonomies, and sim-to-real deltas; a polished demo without them reads as an
  advertisement.
- **Pacific-time deadline.** 23:59 PT in the 2026 and 2027 cycles, not AoE — a five-hour
  trap for ML-conference-calibrated teams.

## Skills

| Skill | What it does |
| --- | --- |
| [`icra-topic-selection`](skills/icra-topic-selection/SKILL.md) | Run the embodiment test, weigh direct ICRA vs the RA-L pathway, and route against IROS, RSS, CoRL, T-RO, HRI, and CASE. |
| [`icra-workflow`](skills/icra-workflow/SKILL.md) | Plan backward from the September deadline through video windows, winter review silence, January notification, March camera-ready, and the conference. |
| [`icra-submission`](skills/icra-submission/SKILL.md) | Final PaperPlaza audit: 8-page total, template compliance, AI-use disclosure, double-anonymous sweep, video specs and windows, dual-submission traps. |
| [`icra-writing-style`](skills/icra-writing-style/SKILL.md) | Task-first openings, figure-first structure, demo-speak-to-numbers rewrites, cross-stack notation, and the 8-page budget. |
| [`icra-related-work`](skills/icra-related-work/SKILL.md) | Cover five lanes of robotics prior work, handle concurrent arXiv work, and keep self-citations anonymous. |
| [`icra-experiments`](skills/icra-experiments/SKILL.md) | Match claim altitude to the evidence ladder; trials, resets, baseline fairness, sim-to-real deltas, failure taxonomies, small-n statistics. |
| [`icra-reproducibility`](skills/icra-reproducibility/SKILL.md) | Split rerunnable from auditable claims; hardware specification ledgers, rosbag logging discipline, honest availability statements. |
| [`icra-supplementary`](skills/icra-supplementary/SKILL.md) | Treat the 180-second video as evidence: storyboard, uncut takes, labeled speeds, shown failures, 20 MB encoding, footage anonymization. |
| [`icra-artifact-evaluation`](skills/icra-artifact-evaluation/SKILL.md) | Package the six-layer robotics artifact stack for the five-minute skeptic, with review-time and acceptance-time states. |
| [`icra-review-process`](skills/icra-review-process/SKILL.md) | Model the RAS Conference Editorial Board pipeline, the no-rebuttal consequences, and the contrast with RA-L journal review. |
| [`icra-author-response`](skills/icra-author-response/SKILL.md) | Respond in the channels that exist: camera-ready revision, RA-L response letters, reject-to-IROS/RA-L resubmission memos, and the IROS–ICRA transfer response file. |
| [`icra-camera-ready`](skills/icra-camera-ready/SKILL.md) | The 8-page-total final limit, de-anonymization, IEEE copyright (eCF), registration obligations, final video, IEEE Xplore. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Primary sources with URLs, access and snapshot dates, verified ICRA 2027 facts, and the recheck-each-cycle list. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces plus five author-side verification passes (geometry, anonymity, video, evidence, timing). |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Five DOI-verified ICRA papers (2000-2018) across five topic lanes, with self-check questions and a venue-misattribution guard. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional slip-regrasping abstract and introduction rebuilt from demo-speak to the ICRA arc, before → after. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter to the shared ML-conference reproducibility kit plus the five robotics-specific checks it cannot make. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own
marketplace manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/ICRA-Skills
claude plugin install icra-skills
```

Or use the files directly: each `skills/icra-*/SKILL.md` is a standalone
instruction file whose frontmatter `description` tells an agent when to fire.
Typical invocations:

- "Should this go to ICRA in September or to RA-L now?" → `icra-topic-selection`
- "Audit my draft against the ICRA submission rules" → `icra-submission`
- "Storyboard the video attachment" → `icra-supplementary`
- "We got the January reviews — what now?" → `icra-author-response`

## Pack structure

```text
ICRA-Skills/
├── .claude-plugin/           # plugin.json + marketplace.json (12 skills declared)
├── README.md                 # this file
├── README.zh-CN.md           # 中文说明
├── LICENSE                   # MIT
├── assets/cover.svg          # pack cover
├── skills/
│   └── icra-<topic>/SKILL.md # 12 skills, one directory each
└── resources/
    ├── README.md             # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md        # adapter to the shared repro kit
```

## Suggested use

1. **Before committing a cycle** — run `icra-topic-selection`; if the embodiment
   test fails or the clock favors RA-L, the pack just changed your plan for the
   better. Skim the exemplars library for your topic lane.
2. **During the experimental campaign** — keep `icra-experiments` and
   `icra-reproducibility` beside the robot; bank video footage from every session
   per `icra-supplementary`, because deadline-week filming produces worse evidence
   and worse anonymity.
3. **While writing** — `icra-writing-style` for the body, `icra-related-work` for
   positioning, the worked example as the before/after reference.
4. **Deadline fortnight** — `icra-workflow` for sequencing, then the full
   `icra-submission` audit including the video-window dates and the Pacific-time
   conversion.
5. **After the decision** — `icra-review-process` to read the packet,
   `icra-author-response` for the channel that applies, then `icra-camera-ready`
   or the resubmission lattice toward IROS/RA-L.

## ICRA 2027 anchor facts (dated snapshot, not permanent rules)

- **ICRA 2027: May 24-28, 2027, COEX, Seoul, Republic of Korea**, on-site only.
  **Submission is closed**: the deadline was September 16, 2026, 23:59 PST.
- PaperPlaza; 8 pages total including references; double-anonymous; at least three
  RAS keywords.
- Video attachment: ≤ 180 s, ≤ 20 MB, mpeg/mp4/mpg, windows Aug 5-Sep 9 and
  Sep 18-22, 2026.
- Decisions January 31, 2027; author registration by March 5; final paper March 6, 2027
  (RAS reviewer page). IEEE Xplore publication after eCF copyright transfer.
- ICRA 2026 (June 1-5, 2026, Vienna) is over. Its final papers were due March 31, 2026,
  an extended deadline.
- ICRA 2028: Rio de Janeiro, Brazil, May 15-19, 2028
  ([RAS venue list](https://www.ieee-ras.org/conferences-workshops/fully-sponsored/icra/icra-venues-and-archive/),
  read 2026-12-28). No ICRA 2028 site or call is published yet.
- RA-L pathway: rolling submission, 6 pages including references (+2 at USD
  175/page), ~3-month first decision, conference presentation via transfer within
  270 days of acceptance (ICRA 2027 window: March 1 - December 31, 2026).

## Fact discipline

The pack keeps three classes of statement distinguishable:

1. **Verified ICRA 2027 facts** — carry dates/caps and trace to a numbered row in
   the source map (e.g., the 8-page total, the video specs).
2. **Reported facts** — found only in secondary renderings or aggregators and
   labeled as such (the pack currently quotes no acceptance rate).
3. **Not-yet-published items** — listed in the source map to recheck each cycle
   (e.g., the ICRA 2028 deadline and rules, any extension of the ICRA 2027 final-paper
   date). An item no official source could confirm is marked 待核实.

If a skill ever presents class 2 or 3 material as class 1, treat it as a bug and
fix it against the live official pages.

## Maintenance notes

- Every number above is an **ICRA 2027 snapshot**. The 2025→2026 single-blind →
  double-anonymous flip is proof that ICRA rules genuinely change between cycles;
  reopen `<year>.ieee-icra.org` before deadline-sensitive advice.
- ICRA has no standing editor-in-chief; organizing committees and the RAS
  Conference Editorial Board assignments rotate per edition. Do not carry
  editor-continuity assumptions over from journal packs.
- Do not conflate conference rules with RA-L rules; they share PaperPlaza, not
  policy.
- When adding exemplars, follow the verification recipe at the end of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — DOIs must
  resolve to ICRA proceedings entries; community folklore about where a classic
  paper appeared is not verification.

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
