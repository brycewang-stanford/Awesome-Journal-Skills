# STOC Skills

Twelve agent skills for papers targeting **STOC — the ACM Symposium on Theory of
Computing**, SIGACT's flagship venue for algorithms, computational complexity,
cryptography, quantum computing, learning theory, and the rest of the theory of
computation. The pack covers the whole arc of a STOC cycle: deciding whether a
result is flagship-general or belongs at a specialized theory venue, writing an
extended abstract that survives the guaranteed-read window, clearing the HotCRP
submission audit, modeling a no-rebuttal review process, and converting an
acceptance into both an ACM proceedings entry and the public arXiv/ECCC full
version the community actually reads.

Official basis re-checked on **2026-12-27** by reading the pages directly: the
STOC 2027 Call for Papers, policy rationale, video instructions and HotCRP portal,
the STOC 2026 call, and the SIGACT prize pages. (The first check, on 2026-07-08,
used search renderings; ACM Digital Library and dblp entries date from then.) The
full trail, including everything still marked 待核实, is in
[`resources/official-source-map.md`](resources/official-source-map.md).

## What makes STOC unlike its neighbors

These venue mechanics, verified for the 2027 cycle, drive the advice in the
skills — and the mistakes of authors arriving from ML conferences or journals:

- **A reading contract instead of a page limit.** Submissions have no length
  bound, but only the abstract, the **table of contents**, and the first twelve
  pages are guaranteed committee attention; the rest is discretionary. The ToC
  is a reviewed object, and every theorem must be stated inside the window.
- **The full version is the artifact.** The ACM proceedings entry is a 12-page
  extended abstract — the advertisement, not the record — so keeping it consistent
  with the public full version is a first-class task. (STOC 2026 expected the full
  version online by camera-ready; STOC 2027 posts every submission publicly.)
- **Named authors again.** STOC 2026 was double-blind; STOC 2027 "will not use
  anonymous submissions." Names and affiliations are required, and an author may be
  on at most five submissions.
- **A required author video.** STOC 2027 wants a 20–30 minute recording two weeks after
  the paper deadline; without it the paper is considered withdrawn.
- **An AI methodology statement.** Substantive generative-AI use is disclosed at the end
  of the paper; reviewers may use LLMs too.
- **No rebuttal.** The arc runs from the November deadline straight to a
  February decision. Every anticipated objection must be answered inside the
  submission, because there is no second conversation.
- **A two-beat year with FOCS.** STOC (November deadline, June conference) and
  FOCS (April deadline, fall conference) share a community and scope; theory
  groups plan around the pair, and rejected papers reappear at the other beat.
- **Theorems only.** No experiments axis, no artifact track, no checklist.
  Computation appears legitimately as a certified proof step, a discovery
  instrument, or a labeled illustration — never as benchmarking.
- **Conference week.** STOC 2027 is part of FCRC in Atlanta (June 6–10, 2027, AI day
  June 11), with talks for all accepted papers and up to three PC-designated Best
  Papers. Proceedings are open access and may carry an ACM article charge.

## Skills

| Skill | What it does |
| --- | --- |
| [`stoc-topic-selection`](skills/stoc-topic-selection/SKILL.md) | Run the breadth tests (corridor, lineage, technique) and route between STOC/FOCS, SODA, CCC, ITCS, COLT, CRYPTO, PODC, SoCG, EC, QIP, or a direct journal submission. |
| [`stoc-workflow`](skills/stoc-workflow/SKILL.md) | Plan the two-beat theory year: backward planning to the November deadline, the FOCS fallback, the corrections file, the author video, and the camera-ready double deliverable. |
| [`stoc-writing-style`](skills/stoc-writing-style/SKILL.md) | Build the theorem-forward first page, informal/formal statement pairs, the technical-overview section, and notation economy for a cross-area committee. |
| [`stoc-related-work`](skills/stoc-related-work/SKILL.md) | Cover the five lanes theory reviewers check — lineage, barriers, neighboring models, technique ancestry, concurrent preprints — with version-aware citation and self-citation under the cycle's anonymity rule. |
| [`stoc-supplementary`](skills/stoc-supplementary/SKILL.md) | Architect everything past page twelve: the reviewed ToC, placement decisions, pointer discipline, and the appendix/full-version division of labor. |
| [`stoc-reproducibility`](skills/stoc-reproducibility/SKILL.md) | Make theorems independently checkable: single-source statements against drift, hypothesis visibility, external-result audits, deterministic proof computation. |
| [`stoc-experiments`](skills/stoc-experiments/SKILL.md) | Classify any computation as certified proof step, discovery instrument, or illustration — and re-route benchmark-shaped evidence to the venues that reward it. |
| [`stoc-artifact-evaluation`](skills/stoc-artifact-evaluation/SKILL.md) | Manage the evidence stack at a no-artifact-track venue: the full version as object of record, certificates with independent checkers, honest mechanization claims. |
| [`stoc-submission`](skills/stoc-submission/SKILL.md) | Final HotCRP audit: the guaranteed-read rule, format floor, named authorship, public posting, video and AI statement, SIGACT prior/simultaneous-publication policy, deadline-week sequence. |
| [`stoc-review-process`](skills/stoc-review-process/SKILL.md) | Model the SIGACT PC with external subreviewers, the committee's evaluation axes, the November-to-February arc, and what each outcome means. |
| [`stoc-author-response`](skills/stoc-author-response/SKILL.md) | Work the three real channels at a no-rebuttal venue: pre-emptive objection discharge, chair-mediated clarifications, and the FOCS resubmission memo. |
| [`stoc-camera-ready`](skills/stoc-camera-ready/SKILL.md) | Deliver the 12-page ACM proceedings version (April 1, 2027) and the public full version, keep them coherent, settle open-access charges, and prepare the talk. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Official sources with URLs and access dates, the verified 2027- and 2026-cycle fact lists, machine-readable submission rules, the access-method note, and the explicit 待核实 list. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces plus six author-side verification passes keyed to the skills. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Five dblp/ACM-verified STOC papers across five decades and contribution types, with a STOC-vs-FOCS misattribution guard. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional dynamic-connectivity opening rebuilt from journal style into the STOC arc: result, lineage, barrier, technique, consequences. |
| [`resources/code/README.md`](resources/code/README.md) | The few shared-kit tools that apply at a proofs-first venue, plus STOC-native anonymity, drift, and packaging checks. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own
marketplace manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./STOC-Skills
claude plugin install stoc-skills
```

Or use the files directly: each `skills/stoc-*/SKILL.md` is a standalone
instruction file whose frontmatter `description` tells an agent when to trigger
it. Typical invocations:

- "Is this result STOC material or should it go to SODA?" → `stoc-topic-selection`
- "Audit my draft against the STOC reading rule before I upload" → `stoc-submission`
- "The proofs live at page 30 — how do I structure the appendix?" → `stoc-supplementary`
- "We got in; what does the camera-ready deadline require?" → `stoc-camera-ready`

## Pack structure

```text
STOC-Skills/
├── .claude-plugin/           # plugin.json + marketplace.json (12 skills declared)
├── README.md                 # this file
├── README.zh-CN.md           # 中文说明
├── LICENSE                   # MIT
├── assets/cover.svg          # pack cover
├── skills/
│   └── stoc-<topic>/SKILL.md # 12 skills, one directory each
└── resources/
    ├── README.md             # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md        # adapter to the shared kit, mostly declined
```

## 2027 anchor facts (one-cycle snapshot, not permanent rules)

- STOC 2027 is the **59th** edition: Atlanta, Georgia, USA, **June 6–10, 2027**, part of
  FCRC, with an AI day on June 11.
- Deadlines: papers **November 2, 2026, 11:59pm AoE** on HotCRP; author video two weeks
  later (official pages say both November 16 and 17); notification by **February 1,
  2027**; camera-ready **April 1, 2027**.
- Reading rule: no length bound; abstract + table of contents + first **twelve
  pages** guaranteed; 11-point-plus, single-column, 1-inch margins, letter paper.
- **Not anonymous**; at most **five** submissions per author; all submissions posted
  publicly; AI methodology statement for substantive AI use; SIGACT
  prior/simultaneous-publication policy with the Science/Nature exception.
- Proceedings version: **12 pages**, `acmart` sigconf, open access in the ACM Digital
  Library; an APC may apply to papers not covered by ACM Open.
- PC chair: Shachar Lovett (UC San Diego).
- Previous edition, for contrast: STOC 2026 (58th, Salt Lake City, June 22–26, 2026)
  closed November 4, 2025, 4:59pm EST, and was **double-blind**.
- Sibling beat: FOCS 2026 deadline April 1, 2026 (21:00 UTC), conference
  November 8–11, 2026, New York; no FOCS 2027 call was online on 2026-12-27.

## Fact discipline

Three classes of statement are kept distinguishable throughout the pack:

1. **Verified cycle facts** — carry dates and trace to a numbered source in
   the source map (the twelve-page window, the November 2, 2026 deadline).
2. **Community customs** — practices documented only in how the venue behaves
   (chair-mediated clarification questions, subreviewer delegation), labeled as
   customs rather than rules.
3. **Unverifiable-at-check-time items** — marked 待核实 and phrased as questions
   (the entire STOC 2028 cycle, STOC-specific confirmation of the 2027 APC amount, the
   first double-blind year).

Any statement presenting class 2 or 3 material as class 1 is a bug; fix it
against the live official pages.

## Maintenance notes

- Every date and rule above is a **2027-cycle snapshot**. STOC's reading window
  has already changed size across cycles (10 → 12 pages), and anonymity flipped
  between 2026 and 2027; reopen `acm-stoc.org/stoc<year>/` each fall before
  deadline advice.
- **STOC 2028 had no call linked from `acm-stoc.org` on 2026-12-27.** The historical
  pattern (deadline early November) is a pattern, not a fact, and STOC 2027 describes
  its new policies as experiments.
- PC chairs and committees rotate annually; every name in this pack is a
  one-cycle fact.
- When adding exemplars, follow the dblp verification recipe at the end of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — and
  never attribute between STOC and FOCS from memory.

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
