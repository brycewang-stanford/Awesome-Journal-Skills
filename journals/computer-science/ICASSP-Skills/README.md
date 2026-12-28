# ICASSP Skills

Twelve agent skills for papers targeting **ICASSP — the IEEE International Conference on
Acoustics, Speech and Signal Processing**, the flagship conference of the **IEEE Signal
Processing Society (SPS)**. ICASSP is deliberately broad: speech and audio are only one part of a
program that also covers image and video, communications and radar, sensor arrays, estimation and
detection theory, and machine learning for signals. The pack walks the full annual arc — venue
routing, the IEEE 4+1 format, single-blind submission on the CMS portal, the optional
rebuttal, IEEE Xplore camera-ready, task-matched evaluation, and the conference itself.

Official basis checked on **2026-12-27** by direct fetch: the ICASSP 2027 (Toronto) call, paper kit,
portal, author guidelines, conference and editorial policies, dates and registration pages, the
OJSP-ICASSP 2027 page, and the ICASSP 2026 (Barcelona) kit for comparison. Exemplars were verified
on dblp / IEEE Xplore on 2026-07-09. The complete trail, including what the official pages do not state, is in
[`resources/official-source-map.md`](resources/official-source-map.md).

## What makes ICASSP unlike its neighbors

These mechanics drive the advice in the skills — and the mistakes made by authors arriving from
double-blind ML venues or from the speech community's own Interspeech:

- **Single-blind, not anonymous.** The submitted PDF **must** carry the author list. The failure
  mode is a *missing* author block, not an identity leak — the opposite of OpenReview and ISCA
  venues.
- **Four pages plus a reference page.** A regular paper is 4 content pages (text, figures, and
  references) with an optional 5th page for references, funding acknowledgements, and the
  Compliance-with-Ethical-Standards statement *only*. That statement and a conflict-of-interest
  statement are both **required** in the paper, even when there is nothing to declare. There is **no reviewed appendix**; whatever
  decides acceptance lives on the four pages.
- **Submission is on CMS, not CMT.** ICASSP uses Conference Management Services
  (`cmsworkshops.com`) and routes papers by **EDICS** subject category — a genuine SPS fingerprint,
  distinct from the Microsoft CMT that Interspeech uses.
- **An optional rebuttal, read by the chairs.** The 2026 and 2027 kits both describe a week-long
  window before decisions. It goes to the committee and area chairs, not back to the reviewers.
- **ORCID iDs for every author** (new in 2027). A missing iD, or an author list that differs between
  the PDF and the form, means automatic withdrawal.
- **A September clock.** The paper deadline falls in autumn (ICASSP 2027: 23 Sep 2026), months
  offset from Interspeech's February deadline — often the deciding factor for a speech paper.
- **Alternative publication paths.** The **OJSP-ICASSP** track (8+1 pages, open-access publication
  in the IEEE Open Journal of Signal Processing, presented but not in the proceedings) and the
  **journal presentation** option (present a recent SPS, APSIPA or EURASIP journal paper, not
  re-reviewed) sit alongside the standard track. Signal Processing **Grand Challenges** run too.
- **Proceedings in IEEE Xplore.** Camera-ready means a PDF with embedded fonts and the IEEE
  electronic copyright form; presentation is in person, oral or poster, and an unpresented paper is
  not published.

## The ICASSP-vs-Interspeech routing decision

Because speech is only one ICASSP track, the pack teaches this choice explicitly (see
[`skills/icassp-topic-selection`](skills/icassp-topic-selection/SKILL.md)):

| Dimension | ICASSP (IEEE SPS) | Interspeech (ISCA) |
| --- | --- | --- |
| Scope | All signal processing; speech is one track | Speech and spoken language only |
| Anonymity | Single-blind (author list included) | Double-blind; no anonymity period (2027) |
| Deadline | September | February (2027: 9 Feb) |
| Portal | CMS (`cmsworkshops.com`) | Microsoft CMT |
| Proceedings | IEEE Xplore | ISCA Archive (open access) |

Route a **signal-processing method** whose speech use is one instance to ICASSP; route a
**spoken-language-centric** contribution to Interspeech.

## Skills

| Skill | What it does |
| --- | --- |
| [`icassp-topic-selection`](skills/icassp-topic-selection/SKILL.md) | Find the signal-processing primitive and run the ICASSP-vs-Interspeech (and ICIP/EUSIPCO/WASPAA/SPS-journal/ML) routing decision. |
| [`icassp-workflow`](skills/icassp-workflow/SKILL.md) | Run the annual clock — September deadline, winter rebuttal, January notification, Xplore camera-ready, May conference — with owners and track choice. |
| [`icassp-writing-style`](skills/icassp-writing-style/SKILL.md) | Lead with the mechanism and a task-matched metric, and compress into the IEEE 4+1 two-column shape with no reviewed appendix. |
| [`icassp-related-work`](skills/icassp-related-work/SKILL.md) | Position across SPS journals, IEEE conferences, siblings, and ML venues, cite normally under single-blind, and dodge venue misattribution. |
| [`icassp-experiments`](skills/icassp-experiments/SKILL.md) | Match the metric to the task law (WER, SI-SDR, EER/minDCF, PSNR/SSIM, BER, RMSE), anchor a strong baseline, and sweep the operating condition. |
| [`icassp-reproducibility`](skills/icassp-reproducibility/SKILL.md) | Ship the scoring ruler, pin dataset versions and front-end settings, and control randomness so the headline number is reconstructable. |
| [`icassp-supplementary`](skills/icassp-supplementary/SKILL.md) | Manage the three shelves — 4 content pages, reference page, optional public release/media — and keep the paper self-contained. |
| [`icassp-artifact-evaluation`](skills/icassp-artifact-evaluation/SKILL.md) | Package code, splits, scorers, checkpoints, and demo media (public from the start under single-blind), even with no artifact badge. |
| [`icassp-submission`](skills/icassp-submission/SKILL.md) | Final CMS audit: the 4+1 format, the single-blind author-block check, EDICS, ORCID iDs, conflict-of-interest and ethics statements, 9-paper cap, and desk-reject triggers. |
| [`icassp-review-process`](skills/icassp-review-process/SKILL.md) | Model the SPS technical-committee pipeline, EDICS routing, the short rebuttal, oral/poster allocation, and how to decode a decision. |
| [`icassp-author-response`](skills/icassp-author-response/SKILL.md) | Answer subfield-expert reviewers from the four-page record in a short rebuttal window, for the committee decision. |
| [`icassp-camera-ready`](skills/icassp-camera-ready/SKILL.md) | Convert acceptance into a correct IEEE Xplore entry: embedded fonts, IEEE copyright form, reviewer fixes within the accepted claim, registration. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Twenty-five sources with URLs and access dates; the ICASSP 2027 rules and dates; a 2026 comparison; the list of items the official pages do not state; machine-readable submission rules. |
| [`resources/external_tools.md`](resources/external_tools.md) | The CMS portal, IEEE Xplore, the SPS site, and five author-side verification passes with a conflict rule. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Six dblp/IEEE-Xplore-verified ICASSP exemplars (Deep-RNN ASR, LAS, LibriSpeech, Deep Clustering, CNN audio, x-vectors) with self-checks and a misattribution guard. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional array-processing (DOA) first page rewritten from generic-ML draft into the ICASSP mechanism-and-metric shape. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter to the shared ML-conference reproducibility kit plus five signal-processing-specific measurement checks. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own marketplace
manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/ICASSP-Skills
claude plugin install icassp-skills
```

Or use the files directly — each `skills/icassp-*/SKILL.md` is a standalone instruction file whose
frontmatter `description` tells an agent when to fire. Typical invocations:

- "Is this speech paper ICASSP or Interspeech?" → `icassp-topic-selection`
- "Get my array-processing draft into four IEEE pages" → `icassp-writing-style`
- "Am I reporting the right metric for separation?" → `icassp-experiments`
- "We got accepted — what does IEEE Xplore camera-ready need?" → `icassp-camera-ready`

## Pack structure

```text
ICASSP-Skills/
├── .claude-plugin/                 # plugin.json + marketplace.json (12 skills)
├── README.md                       # this file
├── README.zh-CN.md                 # 中文说明
├── LICENSE                         # MIT
├── assets/cover.svg                # pack cover (waveform + spectrum)
├── skills/
│   └── icassp-<topic>/SKILL.md     # 12 skills, one directory each
└── resources/
    ├── README.md                   # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md              # shared repro-kit adapter
```

## 2026/2027 anchor facts (snapshot, not permanent rules)

- **ICASSP 2026: Barcelona, Spain, 4-8 May 2026** (51st ICASSP), theme "Where Signals Meet
  Intelligence"; paper deadline 17 Sep 2025. Completed.
- **ICASSP 2027: Toronto, Canada, 16-21 May 2027** (52nd); paper deadline 23 September 2026 (passed);
  notification 13 January 2027; final paper 27 January; author registration 10 February.
- **ICASSP 2028: Tokyo, Japan, 28 May - 2 June 2028**; no call, kit or deadline as of 2026-12-27.
- Format: 4 content pages + 1 optional reference/acknowledgements/ethics page.
- Review: single-blind on the CMS portal; EDICS routing; no reviewed appendix.
- Publication: IEEE Xplore proceedings; OJSP-ICASSP and journal-presentation alternatives.

## Fact discipline

Three statement classes are kept distinguishable throughout the pack:

1. **Verified 2027-cycle facts** — traceable to a numbered source in the source map (the 4+1
   format, single-blind policy, required statements, CMS portal, 9-paper cap, dates, AI rules).
2. **Reported facts** — found only in secondary renderings and labeled as such.
3. **Items the official pages do not state** — said so with the date read, never filled in (2027 rebuttal
   dates and length, everything about the 2028 call as of 2026-12-27).

If a skill states class-2/3 material as class 1, treat it as a bug and repair it against the live
official pages.

## Maintenance notes

- Every date above is a **snapshot**. ICASSP is rebuilt by a new local committee each year; nothing
  carries from Toronto 2027 to Tokyo 2028 automatically — not the dates, not the rebuttal, not
  the portal details.
- The official pages opened directly on 2026-12-27; the first
  maintenance task each cycle is to re-open the primary URLs and refresh
  [`resources/official-source-map.md`](resources/official-source-map.md).
- New exemplars must be verified against dblp `conf/icassp/` per the recipe at the end of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — signal-processing landmarks
  are scattered across ICASSP, Interspeech, ICIP, EUSIPCO, and SPS journals, and venue
  misattribution is the characteristic error to guard against.

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
