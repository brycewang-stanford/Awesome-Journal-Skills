# TACAS Skills

Twelve agent skills for papers targeting **TACAS — the International Conference on Tools and
Algorithms for the Construction and Analysis of Systems**, a main conference of **ETAPS** (the
European Joint Conferences on Theory and Practice of Software) and the tools-and-algorithms venue of
formal-methods verification. The pack covers the full arc of a TACAS campaign: choosing among its
**four paper categories** (research, case-study, regular tool, tool-demonstration); building sound
algorithms and honest benchmark evidence; packaging the EasyChair submission under the correct
**per-category blind model**; meeting the **mandatory artifact evaluation** that gates tool-paper
acceptance; and delivering the **Springer LNCS gold-open-access** camera-ready with earned ETAPS
Artifact Badges.

Official basis checked on **2026-12-27** by reading the live pages directly: the ETAPS 2027
(Copenhagen) joint call, the TACAS 2027 and TACAS artifact-evaluation pages, the ETAPS 2026 (Turin) call
and TACAS page, the ETAPS badge and proceedings pages, and the SV-COMP site. The Springer volume pages
and dblp were last read on 2026-07-09 (both refuse automated fetches); the full trail, including
what to recheck each cycle, is in [`resources/official-source-map.md`](resources/official-source-map.md).

> Sibling-venue warning: TACAS is **not** CAV, VMCAI, FMCAD, or SPIN. Several canonical verification
> tools (NuSMV, CPAchecker, Storm) debuted at CAV, not TACAS. No exemplar in this pack is attributed
> to TACAS without a dblp/LNCS check.

## What makes TACAS different from its siblings

These venue mechanics, verified for the 2027 cycle, drive most of the advice in the skills —
and most of the mistakes made by authors arriving from CAV, from a journal, or from a pure-theory
verification venue:

- **Four paper categories, each with its own rules.** **Regular research** (≤18 pp), **case-study**
  (≤18 pp), **regular tool** (≤18 pp), and **tool-demonstration** (≤6 pp) papers differ in page
  limit, anonymity, and artifact obligation. Choosing the category is a substantive decision, not a
  label. (TACAS 2026 allowed 16 pages; the 2027 call raised it to 18. At most 5 papers per author.)
- **A per-category blind model.** **Regular research papers are double-blind**; **case-study, tool,
  and tool-demonstration papers are single-blind** and name their authors and tools. Anonymizing the
  wrong category is a real error.
- **Artifact evaluation is a first-class citizen and, for tools, mandatory.** Regular tool and
  tool-demonstration papers **must** submit an artifact shortly after the paper; it is evaluated **in
  parallel with the PC** and its outcome **feeds acceptance**. Research and case-study artifacts are
  **voluntary and post-acceptance**. Mandatory artifacts are expected to be both
  Functional and Available, DOI included. Badges (**Available / Functional / Reusable**) are awarded by
  the ETAPS Artifact Evaluation Committee and printed on the title page.
- **A mandatory data availability statement** in every ETAPS proceedings paper, just before the
  references and outside the page limit.
- **The LNCS path, gold open access.** TACAS uses Springer **`llncs.cls`** (not ACM `acmart` or IEEE
  `IEEEtran`), and the proceedings are **gold open access under CC-BY since 2018**, with copyright
  retained by the authors — no author-facing APC.
- **The ETAPS umbrella and a single annual round.** TACAS is co-located with **ESOP, FoSSaCS, and
  iFS** (the 2027 merger of FASE and iFM) on a shared schedule, submitted via **EasyChair**, reviewed in a **single annual round**
  with a rebuttal (unlike ESOP's two rounds).
- **It hosts SV-COMP.** TACAS is home to the **International Competition on Software Verification
  (SV-COMP)** and co-locates VerifyThis — a verifier to be ranked on the common task set is a
  competition contribution, not a stand-alone tool paper.

## Skills

| Skill | What it does |
| --- | --- |
| [`tacas-topic-selection`](skills/tacas-topic-selection/SKILL.md) | Route between TACAS and its siblings (CAV, VMCAI, FMCAD, SPIN, journals) and — distinctively — pick the right one of the four categories, and separate a tool paper from a SV-COMP entry. |
| [`tacas-workflow`](skills/tacas-workflow/SKILL.md) | Run the single-round year backward from the EasyChair deadline through the mandatory tool-paper artifact deadline, rebuttal, notification, voluntary artifact, LNCS camera-ready, and presentation. |
| [`tacas-writing-style`](skills/tacas-writing-style/SKILL.md) | Lead with the construction/analysis contribution and an explicit soundness claim; match structure to category; keep to the 18/6-page LNCS budget. |
| [`tacas-related-work`](skills/tacas-related-work/SKILL.md) | Cover the verification lanes, write delta-first positioning, credit solvers/benchmarks, and keep research-paper self-citations anonymous. |
| [`tacas-experiments`](skills/tacas-experiments/SKILL.md) | Shared benchmarks, fairly configured baselines, honest wall-clock reporting, soundness validation, reproducibility on the clean VM, and SV-COMP vs tool-paper evaluation. |
| [`tacas-reproducibility`](skills/tacas-reproducibility/SKILL.md) | Package for the TACAS VM or Docker: pinned deps, claim-to-script mapping, honest reproducibility levels. |
| [`tacas-supplementary`](skills/tacas-supplementary/SKILL.md) | Split content between the reviewed pages, the appendix/website, and the artifact by decision-criticality — nothing that decides acceptance lives outside the body. |
| [`tacas-submission`](skills/tacas-submission/SKILL.md) | Final EasyChair audit: pick the category, meet the LNCS page limit, apply the right blind mode, stage the mandatory tool-paper artifact, desk-risk triage. |
| [`tacas-review-process`](skills/tacas-review-process/SKILL.md) | Model the pipeline — per-category blind review, the single annual PC round with rebuttal, the parallel mandatory artifact evaluation — and where author leverage exists. |
| [`tacas-author-response`](skills/tacas-author-response/SKILL.md) | Write the short single-round rebuttal answering soundness, benchmark-fairness, and artifact objections with checkable evidence, anonymous where the category requires. |
| [`tacas-artifact-evaluation`](skills/tacas-artifact-evaluation/SKILL.md) | Convert the package into ETAPS badges (Available / Functional / Reusable) through the two-round model — mandatory-with-the-PC for tools, voluntary post-acceptance for research. |
| [`tacas-camera-ready`](skills/tacas-camera-ready/SKILL.md) | De-anonymize (research), complete LNCS metadata and the Springer CC-BY rights form, permanentize artifact links, and add earned badges to the title page. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Eighteen sources with URLs and access dates; verified 2027 facts; the access-method note; the list of items to recheck each cycle; the machine-readable rules block. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official ETAPS/TACAS/EasyChair/LNCS/SV-COMP surfaces plus cross-check sources for when the gateway blocks a direct fetch, and author-side verification passes. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | dblp/LNCS-verified TACAS papers across categories (BMC, CBMC, Z3, LTSmin), with sibling-venue guardrails and self-check questions. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional bounded-refinement-checker tool paper's introduction rebuilt to the TACAS arc, before → after. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter to the shared replication-package tooling, plus the TACAS-specific checks (clean-VM run, badge readiness) the generic kit cannot make. |

## Installation and use

As a Claude Code plugin (this directory is a self-contained plugin with its own marketplace
manifest):

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/TACAS-Skills
claude plugin install tacas-skills
```

Or use the files directly: each `skills/tacas-*/SKILL.md` is a standalone instruction file whose
frontmatter `description` tells an agent when to trigger it. Typical invocations:

- "Is this a TACAS research paper, a tool paper, or a SV-COMP entry?" → `tacas-topic-selection`
- "Audit my draft against the TACAS category rules before EasyChair" → `tacas-submission`
- "Get this tool's artifact ready for the mandatory evaluation and the badges" → `tacas-artifact-evaluation`
- "Reviewers doubt our soundness and baseline fairness — draft the rebuttal" → `tacas-author-response`

## Pack structure

```text
TACAS-Skills/
├── .claude-plugin/            # plugin.json + marketplace.json (12 skills declared)
├── README.md                  # this file
├── README.zh-CN.md            # 中文说明
├── LICENSE                    # MIT
├── assets/cover.svg           # pack cover
├── skills/
│   └── tacas-<topic>/SKILL.md # 12 skills, one directory each
└── resources/
    ├── README.md              # resource guide + suggested route
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md         # adapter to shared package tooling
```

## Suggested use

1. **Before writing** — run `tacas-topic-selection`; TACAS overlaps CAV, and the **category** you
   pick fixes your page limit, blind mode, and artifact obligation. Skim the exemplars to see what
   foundational and tool contributions look like at TACAS.
2. **While building the tool/evidence** — keep `tacas-experiments` and `tacas-reproducibility` beside
   the work; shared benchmarks, fair baselines, and a clean-VM artifact cannot be retrofitted at the
   deadline.
3. **While writing** — `tacas-writing-style` for the body against the worked example,
   `tacas-supplementary` for the body/appendix/artifact split, `tacas-related-work` for delta-first
   positioning.
4. **Deadline weeks** — `tacas-submission` end to end on the final LNCS PDF, then (for a tool paper)
   the **mandatory artifact** on its firm post-paper deadline.
5. **After submission** — `tacas-review-process` to calibrate, `tacas-author-response` for the
   rebuttal, then `tacas-artifact-evaluation` and `tacas-camera-ready` — or the routing table in
   `tacas-topic-selection` if the decision goes the other way.

## 2026/2027-cycle anchor facts (historical snapshot, not permanent rules)

- TACAS 2027 is the **33rd** edition, at **ETAPS 2027 (30th)** in **Copenhagen, Denmark**, **April 10-15,
  2027** (main conferences April 12-15). Cycle: paper Oct 15, 2026; mandatory tool artifact Oct 29; open
  artifact rebuttal Nov 28 - Dec 4; paper rebuttal Dec 7-9; notification Dec 22; voluntary artifact Jan 11,
  2027; final version Jan 25. PC chairs Christian Schilling and Naijun Zhan. The submission window is
  closed; ETAPS 2028 is in Karlsruhe, April 2-7, 2028, with no call yet.
- TACAS 2026 was the **32nd** edition, at ETAPS 2026 in Turin, Italy, main conferences 13-16 April 2026.
  PC chairs Sebastian Junges and Guy Katz.
- Categories: **research / case-study / regular tool / tool-demonstration**. Format: Springer
  **`llncs.cls`** via **EasyChair**. Review: **double-blind research, single-blind tool/case-study**,
  single annual round with rebuttal. Artifact: **mandatory** for tool/tool-demo, **voluntary** for
  research/case-study; badges **Available / Functional / Reusable**. Proceedings: **LNCS, gold open
  access (CC-BY)**. TACAS hosts **SV-COMP** (16th edition at TACAS 2027).

## Fact discipline

This pack separates three classes of statement, and the skills are written to keep them
distinguishable:

1. **Verified 2027 facts** — carry dates/limits and trace to a numbered source in the source
   map (e.g., the four categories, the per-category blind model, the mandatory tool-paper artifact,
   LNCS gold open access).
2. **Reported facts** — read only via secondary renderings and labeled as such (e.g., the
   TACAS 2026 submission total).
3. **Items not published yet** — named as such, to be rechecked each cycle (e.g., anything about
   TACAS 2028).

If any statement presents class 2 or 3 material in class 1 voice, treat it as a bug and fix it
against the live official pages.

## Maintenance notes

- Every date and limit above is a **cycle snapshot**. TACAS/ETAPS re-decide structure per edition —
  page limits, badge sets, and the schedule — so verify on the current ETAPS joint CfP and TACAS
  page each year.
- TACAS has no standing editor-in-chief and no author-facing APC; PC chairs rotate per edition and
  ETAPS funds the gold open access centrally.
- When adding exemplar papers, follow the verification recipe at the end of
  [`resources/exemplars/library.md`](resources/exemplars/library.md) — a familiar tool name is not
  proof of a TACAS placement (CAV is the easiest confusion).

## License

MIT — see [`LICENSE`](LICENSE). 中文版说明见 [`README.zh-CN.md`](README.zh-CN.md)。
