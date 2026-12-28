# FOCS Skills

Twelve agent skills for papers targeting **FOCS — the IEEE Symposium on
Foundations of Computer Science**, the autumn flagship of theoretical computer
science, sponsored by the IEEE Computer Society's Technical Committee on
Mathematical Foundations of Computing (TCMF). The pack follows a theory paper
through the whole April-anchored cycle: testing foundations-level
significance, writing a full-version submission whose first ten pages carry
the case, clearing the HotCRP audit, waiting out a no-rebuttal summer review,
and converting acceptance into an IEEE Xplore proceedings entry plus the
public arXiv/ECCC full version that the community treats as the real record.

Official basis first checked on 2026-07-08 and re-read by direct fetch on
**2026-11-24 and 2026-12-27**: the FOCS 2026 conference site and
Call for Papers at `focs.computer.org/2026/`, the FOCS 2026 HotCRP portal,
the call for workshops, IEEE TCMF award pages, IEEE Xplore / IEEE CS Digital
Library proceedings records, dblp entries, and university announcements of
recent Machtey Awards. The July pass read the official pages only through
search-engine renderings; the full trail, with the date and method per source — including what the official
pages leave unstated — is in [`resources/official-source-map.md`](resources/official-source-map.md).

## Where the 2026 cycle stands (as of the check date)

FOCS 2026 (67th edition, New York, November 8–11, 2026) closed submissions on
**April 1, 2026, 5 PM EDT** and has met, so this pack uses that cycle as a
worked record (summer review wait, July 31 workshop-proposal deadline,
October 1 camera-ready) alongside backward planning for a FOCS 2027 attempt.
Re-checked 2026-12-27: FOCS 2027 is announced for San Diego, November 8–11, 2027 (PC chair Yuval
Rabani), but its CFP is not yet published. Every 2026 fact is labeled a cycle snapshot, not a permanent rule.

## The venue mechanics that drive this pack

- **Ten pages, plus your bibliography.** No length cap, but the committee
  guarantees attention only to the abstract, the **references**, and the
  first ten pages. FOCS names the reference list as always-read material —
  your bibliography is a reviewed object.
- **You submit the paper, not a teaser.** The CFP encourages the full
  version, complete proofs included, as the submission itself; there is no
  separate supplement channel at all.
- **Double-blind veteran.** FOCS has required anonymized submissions since the
  2022 cycle — ahead of its ACM sibling, whose 2024–2026 CFPs required it and
  whose STOC 2027 dropped it — with purpose
  language aimed at unbiased first judgment, not undiscoverable authorship.
- **An IEEE venue running SIGACT rules.** Sponsorship is IEEE TCMF, but the
  prior/simultaneous-publication policy is SIGACT's, and proceedings land in
  IEEE Xplore — a seam that trips authors who read only one society's rules.
- **No rebuttal** (since FOCS 2022, which had one). Nothing between the April upload and the decision; your
  submission is your entire side of the conversation.
- **The spring beat of a two-flagship year.** FOCS takes April submissions
  for a fall conference; STOC takes November submissions for a June one. The
  pair forms theory's natural resubmission loop, and this pack plans from
  the FOCS seat.
- **Award lineage as a quality compass.** The Machtey Award (best student
  paper) and the TCMF-administered Test of Time Award (10/20/30-year
  lookback) define, in the venue's own voice, what durable FOCS work looks
  like — the exemplars library is built from them.

## Skills

| Skill | What it does |
| --- | --- |
| [`focs-topic-selection`](skills/focs-topic-selection/SKILL.md) | Run the consequence/obstacle/durability significance test, use the broaden-the-reach lane safely, and route among FOCS, STOC, SODA, CCC, ITCS, CRYPTO, QIP, COLT, and journals. |
| [`focs-workflow`](skills/focs-workflow/SKILL.md) | Use the completed 2026 cycle as a worked record and backward-plan a 2027 attempt against the April rhythm, with owner assignments and the STOC beat integrated. |
| [`focs-writing-style`](skills/focs-writing-style/SKILL.md) | Budget the guaranteed pages, pair informal and formal statements via `thm-restate`, write the obstacle paragraph, and keep prose double-blind-safe. |
| [`focs-related-work`](skills/focs-related-work/SKILL.md) | Build lineage tables, pin arXiv/ECCC versions, verify `conf/focs/` vs `conf/stoc/` attributions, and handle concurrent preprints generously. |
| [`focs-experiments`](skills/focs-experiments/SKILL.md) | Scope computation by the referee question it triggers — proof-bearing case checks, discovered objects, honest illustrations — and re-route benchmark evidence. |
| [`focs-reproducibility`](skills/focs-reproducibility/SKILL.md) | Engineer checkability: hypothesis ledgers, hash-enforced statement freezes across versions, imported-theorem audits, certificates for computed steps. |
| [`focs-supplementary`](skills/focs-supplementary/SKILL.md) | Architect pages eleven onward at a venue with no supplement channel — the two-reader contract, body organization, pointer discipline, length judgment. |
| [`focs-artifact-evaluation`](skills/focs-artifact-evaluation/SKILL.md) | Manage the evidence inventory without an artifact track: the public full version as object of record, certificate packaging, version ledgers, calibrated formalization claims. |
| [`focs-submission`](skills/focs-submission/SKILL.md) | Final HotCRP audit: the EDT deadline clock, the ten-page window, the format floor, the PDF-encryption ban, the blind sweep, and the IEEE/SIGACT policy seam. |
| [`focs-review-process`](skills/focs-review-process/SKILL.md) | Model the TCMF-sponsored PC, subreferee delegation, the three committee questions, FOCS's double-blind history, and what each outcome actually means. |
| [`focs-author-response`](skills/focs-author-response/SKILL.md) | Operate a no-rebuttal venue: pre-emptive objection discharge, the narrow legitimate uses of chair contact, and the disciplined autumn resubmission memo. |
| [`focs-camera-ready`](skills/focs-camera-ready/SKILL.md) | Deliver the IEEE proceedings version and the public full version in sync, reverse the anonymization completely, and prepare the conference talk and award-eligibility file. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Numbered sources with URLs and access dates, the verified 2026-cycle fact list, the access-method note, and the list of unstated items. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces plus six author-side checks keyed to the skills. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Award-anchored exemplars (Test of Time + Machtey lineages) with self-checks and a FOCS/STOC misattribution guard. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional expander-decomposition opening resequenced from journal pacing to the ten-page window. |
| [`resources/code/README.md`](resources/code/README.md) | The narrow slice of shared tooling that applies here, plus FOCS-native PDF, statement-freeze, and certificate checks. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its
own marketplace manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/FOCS-Skills
claude plugin install focs-skills
```

Or use the files directly: each `skills/focs-*/SKILL.md` is a standalone
instruction file whose frontmatter `description` tells an agent when to
trigger it. Typical invocations:

- "Is this hardness result FOCS-worthy or a CCC paper?" → `focs-topic-selection`
- "We submitted April 1 — what should we be doing right now?" → `focs-workflow`
- "Audit my PDF before the HotCRP upload" → `focs-submission`
- "A lemma depends on an exhaustive search — how do I make it citable?" → `focs-experiments`
- "We got in; how do the IEEE version and the arXiv version stay in sync?" → `focs-camera-ready`

## Pack structure

```text
FOCS-Skills/
├── .claude-plugin/           # plugin.json + marketplace.json (12 skills declared)
├── README.md                 # this file
├── README.zh-CN.md           # 中文说明
├── LICENSE                   # MIT
├── assets/cover.svg          # pack cover
├── skills/
│   └── focs-<topic>/SKILL.md # 12 skills, one directory each
└── resources/
    ├── README.md             # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md        # checkability tooling notes
```

## 2026 anchor facts (cycle snapshot, not permanent rules)

- FOCS 2026 is the **67th** edition: New York, NY, USA, **November 8–11,
  2026**, sponsored by the IEEE Computer Society TCMF.
- Submissions were due **April 1, 2026, 5:00 PM EDT (21:00 UTC)** on HotCRP
  (`focs26.hotcrp.com`); notification July 3, 2026; camera-ready October 1,
  2026. 174 of 673 submissions (after 13 withdrawals) were accepted, 25.85%.
- Format: no length bound; full version encouraged; abstract + references +
  first **ten pages** guaranteed reading; 11-point-plus single-column,
  1-inch margins, letter paper; PDF free of copy/print security restrictions.
- **Double-blind** reviewing (FOCS practice since 2022); SIGACT
  prior/simultaneous-publication policy; full papers with proofs expected
  public (arXiv/ECCC) by camera-ready.
- **AI policy:** substantive LLM/generative-AI use must be disclosed in an "AI
  Disclosure" statement at the end of the paper; minor copy-editing exempt;
  only humans may be authors.
- PC chair: Sanjeev Khanna (New York University), co-chair Sepehr Assadi
  (one-cycle facts). Workshops Sunday November 8;
  proposals due July 31, 2026 AoE to workshop chairs Dakshita Khurana and
  Sam Hopkins; decisions August 14, 2026.
- Sibling beat: STOC 2026 was due November 4, 2025 and met June 22–26, 2026.
  STOC 2027 was due November 2, 2026 and meets June 6–10, 2027.

## Fact discipline

The pack keeps three kinds of statement separable:

1. **Verified cycle facts** — dated, and traceable to a numbered row in the
   source map (the April 1 deadline, the ten-page window).
2. **Community customs** — how the venue is observed to behave (subreferee
   delegation, arXiv-first posting norms), labeled as customs.
3. **Unstated or unpublished items** — explicitly listed in the source map and phrased as
   questions in the skills (camera-ready format, attendance duties, the
   FOCS 2027 CFP).

A statement presenting class 2 or 3 as class 1 is a bug; fix it against the
live pages.

## Maintenance notes

- Every number above is a **2026-cycle snapshot**. Deadlines, the window
  size, anonymity wording, and award mechanics can all move; reopen
  `focs.computer.org/<year>/` before advising on a live deadline.
- **FOCS 2027 (checked 2026-12-27):** San Diego, November 8–11, 2027;
  General Chairs Russell Impagliazzo and Shachar Lovett; PC chair Yuval
  Rabani (FOCS 2026 business meeting). No CFP, deadline or format yet
  (`focs.computer.org/2027/` returns 404). The April-deadline rhythm is a
  pattern, not a promise.
- PC chairs and committees are per-edition appointments; every personal name
  in this pack expires with its cycle.
- When adding exemplars, use the award-anchored recipe at the end of
  [`resources/exemplars/library.md`](resources/exemplars/library.md), and
  never attribute a paper between FOCS and STOC from memory.

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
