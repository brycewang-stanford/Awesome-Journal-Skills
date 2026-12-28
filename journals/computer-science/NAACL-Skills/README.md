# NAACL Skills

Twelve agent skills for papers targeting **NAACL — the Annual Conference of
the Nations of the Americas Chapter of the Association for Computational
Linguistics**. The chapter voted in September 2024 to replace "North
American" with "Nations of the Americas" in its name, a change that made
explicit what its recent programs already were: an *ACL flagship whose home
region runs from Canada to Argentina, with theme tracks like "Languages of
Latin America" (Mexico City, 2024) and "NLP in a Multicultural World"
(Albuquerque, 2025) and workshops such as AmericasNLP at its side.

Two structural facts drive everything in this pack:

1. **NAACL owns no reviewing.** Papers are reviewed inside ACL Rolling
   Review (ARR) cycles on OpenReview; authors later *commit* the finished
   review package to a NAACL edition, whose committee sorts commitments
   into the main conference, **Findings of NAACL**, or rejection.
2. **NAACL is not annual.** The chapter stands down when the ACL main
   meeting is hosted in the Americas — there was no NAACL 2023 and no
   NAACL 2026 (ACL 2026 met in San Diego). The next edition, **NAACL 2027**,
   is now announced: **San Francisco, June 1-5, 2027**, fed by the ARR
   October 2026 cycle (submission October 12, 2026) with commitment by
   December 23, 2026 (now passed) — a cycle it shares with COLING 2027, so commitment
   now means naming a primary venue. Planning for NAACL therefore means
   planning ARR timing around a conference that sometimes is not there,
   with explicit fallbacks.

Official basis checked on **2026-07-08**: naacl.org, the NAACL 2024/2025
edition sites and calls, the renaming vote announcements, the 2027 edition
placeholder site, the ARR CFP and dates pages, and the ACL Anthology's
NAACL and Findings listings. At build time the verification gateway blocked
direct fetches of the official domains, so facts were confirmed through
web-search renderings of exact official URLs, cross-checked against ACL
portal announcements. **Re-verified 2026-12-27** by direct fetch: the
NAACL 2027 site, call for papers and FAQ, and the ARR CFP and dates pages.
The full trail, access dates, and every item to recheck live in
[`resources/official-source-map.md`](resources/official-source-map.md).

## What is distinctly NAACL here

- **The calendar check comes before the style check.** Every skill that
  touches deadlines starts from "does a NAACL edition exist for this cycle
  at all?" — the question authors at annual venues never ask.
- **Commitment is a strategic act.** Reviews are portable across the *ACL
  family for 6 months after the meta-review; deciding whether a package waits for NAACL, commits to a
  sibling, or re-enters ARR is treated as a first-class decision with a
  decision tree, not an afterthought.
- **The Americas identity is operational, not decorative.** Skills carry
  the consequences: community-owned language data and its release
  constraints, glossing discipline for Nahuatl or Guaraní examples,
  variety-scoped claims (es-MX vs es-AR), accent-correct Anthology
  metadata, and visa lead times for hemispheric host cities.
- **Findings is explained as a capacity mechanism**, so authors triage
  soundness objections (which kill both tiers) differently from
  excitement objections (which often decide only the tier).

## The twelve skills

| Skill | One-line job |
| --- | --- |
| [`naacl-topic-selection`](skills/naacl-topic-selection/SKILL.md) | Decide NAACL vs ACL/EMNLP/EACL/AACL/COLING/LREC/TACL/ML venues by timing, audience, and theme leverage — not imaginary prestige tiers. |
| [`naacl-workflow`](skills/naacl-workflow/SKILL.md) | Run the skipped-year calendar: provisional backward plans, milestone owners, and the commit-vs-wait-vs-reroute decision tree. |
| [`naacl-submission`](skills/naacl-submission/SKILL.md) | Audit the ARR upload: cycle sanity, format/anonymity/checklist gates, and the form declarations that quietly gate everything. |
| [`naacl-writing-style`](skills/naacl-writing-style/SKILL.md) | Scope every claim to tested languages and varieties; make glossed examples carry arguments; write Limitations that pre-empt reviews. |
| [`naacl-related-work`](skills/naacl-related-work/SKILL.md) | Cover five lineages including the regional/community one; cite Findings and workshops correctly; end with a falsifiable delta sentence. |
| [`naacl-experiments`](skills/naacl-experiments/SKILL.md) | Match designs to coverage claims, keep comparisons budget-fair, guard against translationese, and survive the five reviewer probes. |
| [`naacl-reproducibility`](skills/naacl-reproducibility/SKILL.md) | Treat the Responsible NLP checklist as a contract; pin models, prompts, and per-language preprocessing; state an honest release level. |
| [`naacl-artifact-evaluation`](skills/naacl-artifact-evaluation/SKILL.md) | Package data/prompts/guidelines for checklist cross-examination, including community-owned and Indigenous-language data constraints. |
| [`naacl-supplementary`](skills/naacl-supplementary/SKILL.md) | Allocate material across the four review tiers; budget the three-line cost of glossed examples; keep claims out of orphan tiers. |
| [`naacl-review-process`](skills/naacl-review-process/SKILL.md) | Model the ARR-reviews-then-NAACL-decides machine, Main-vs-Findings mechanics, and what a skipped year does to commitment. |
| [`naacl-author-response`](skills/naacl-author-response/SKILL.md) | Spend the short window on what changes the frozen record NAACL's SACs will read at commitment. |
| [`naacl-camera-ready`](skills/naacl-camera-ready/SKILL.md) | Merge promises + de-anonymization into the Anthology version; restore community credits; protect names with correct diacritics. |

## Resources

| Path | Contents |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | Fourteen sources with URLs and access dates, the verified fact list, the access-method note, and the recheck list. |
| [`resources/external_tools.md`](resources/external_tools.md) | Live official surfaces plus five ordered author-side verification passes. |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | Five Anthology-verified NAACL papers (2013-2022) as writing models, with an anti-misattribution omissions list. |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | A fictional code-switched-QA abstract/introduction rebuilt from unscoped to NAACL register. |
| [`resources/code/README.md`](resources/code/README.md) | Adapter to the shared ML-conference reproducibility kit plus four NLP-specific manual checks. |

## Installation and use

This directory is a self-contained Claude Code plugin with its own
marketplace manifest.

```bash
# From a clone of the repository
claude plugin marketplace add ./journals/computer-science/NAACL-Skills
claude plugin install naacl-skills

# Or reference skills directly in an agent setup by path:
#   journals/computer-science/NAACL-Skills/skills/<skill-name>/SKILL.md
```

Typical invocations once installed:

- "Is this paper better aimed at NAACL 2027 or EMNLP?" →
  `naacl-topic-selection` + `naacl-workflow`
- "Audit my ARR submission before Friday's deadline" → `naacl-submission`
- "Reviews came back — draft the response" → `naacl-author-response` with
  `naacl-review-process` for triage
- "We got Findings — what now?" → `naacl-review-process` +
  `naacl-camera-ready`

## The moving parts, in one glossary

| Term | What it means in this pack |
| --- | --- |
| **ARR cycle** | A recurring ACL Rolling Review round on OpenReview (identified by month/year) that produces reviews plus a meta-review; not an acceptance. |
| **Commitment** | The author-initiated step of forwarding a completed ARR review package to a specific NAACL edition for a decision. |
| **Findings of NAACL** | The archival, Anthology-indexed acceptance tier for sound papers outside the main program's capacity; presentation arrangements vary by edition. |
| **Skipped year** | An ACL-in-the-Americas year in which no NAACL edition convenes (2023, 2026); packages reroute or revise, since reviews can be committed for only 6 months. |
| **Limitations section** | The mandatory, uncounted section after the conclusion; its absence is a desk-reject ground under the ARR CFP. |
| **Responsible NLP checklist** | The questionnaire (since October 2026 a separate form due within 48h of the deadline) whose misleading answers are themselves desk-reject grounds; treated in this pack as a contract. |
| **AoE** | Anywhere on Earth (UTC-12), the clock every ARR deadline runs on. |
| **待核实** | "To be verified" — this pack's marker for any statement that could not be pinned to an official rendering by the access date. |

## Sibling packs in this repository

[`ACL-Skills`](https://github.com/brycewang-stanford/Awesome-Journal-Skills/tree/main/journals/computer-science/ACL-Skills), [`EMNLP-Skills`](https://github.com/brycewang-stanford/Awesome-Journal-Skills/tree/main/journals/computer-science/EMNLP-Skills), and this
pack cover three venues that share one review machine but differ in
identity and calendar. The division of labor: venue-generic ARR mechanics
appear in each pack only as far as its own venue's decisions require, and
the NAACL-specific material here — the skipped-year planning, the
commitment pool dynamics after a gap year, the Americas-language data and
writing practices — appears nowhere else. If your paper is venue-undecided,
start with [`naacl-topic-selection`](skills/naacl-topic-selection/SKILL.md),
which routes across the family honestly rather than recruiting for NAACL.

## Honesty and maintenance rules

This pack was built on 2026-07-08, between NAACL editions, and was moved
to the published NAACL 2027 call on 2026-11-24:

- NAACL 2027 dates, venue, feeding cycle, commitment deadline, theme track
  ("Language as a Medium for Agentic Communication") and presentation
  policy now come from the live call; NAACL 2024/2025 dates and mechanics
  remain **historical anchors** that show the machine's shape.
- Items NAACL has not published yet (registration fees, travel support,
  venue building) are listed in the source map, and
  skills route the reader to live pages at every deadline-sensitive step.
- ARR mechanics (page budgets, checklist enforcement, preprint policy,
  cycle cadence) change between cycles; the CFP and dates pages govern,
  and this pack defers to them by construction.
- When the edition after NAACL 2027 publishes its call, update: the
  source map's edition status and recheck section, the workflow skill's
  calendar block, the submission skill's check-zero example, and this
  README's second structural fact.

## License

MIT — see [LICENSE](LICENSE). Not affiliated with or endorsed by the NAACL
chapter, the ACL, ACL Rolling Review, or OpenReview; all trademarks belong
to their owners.
