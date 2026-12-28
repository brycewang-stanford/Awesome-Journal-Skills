# China Journal of Econometrics Skills · 《计量经济学报》

English | [简体中文](README.zh-CN.md) · [MIT](LICENSE) · [Official journal](https://cjoe.cjoe.ac.cn/)

Twelve author self-checks for **China Journal of Econometrics** (CJoE), the Chinese-language journal sponsored by the Academy of Mathematics and Systems Science, Chinese Academy of Sciences. It is distinct from *Journal of Econometrics*. Skills are Chinese-first with English worked diagnostics.

**Use this pack for checks, not authorship or peer review.** The [journal's AIGC statement](https://cjoe.cjoe.ac.cn/CN/column/item361.shtml) prohibits uploading submission or review material to public generative AI platforms. (The statement page could not be independently re-checked on 2026-12-27; open it before relying on the details.) Do not supply a manuscript, reviewer correspondence or screenshots to a public model. Local installation does not guarantee local inference. Authors must retain control of scientific judgments and document permitted non-core assistance. The pack does not generate papers, hypotheses, core models, key results, conclusions or referee reports.

## Start without a manuscript

Use the existing marketplace from this repository or invoke a local copy of the whole plugin from the repository root:

```bash
claude --plugin-dir ./journals/economics-business/China-Journal-of-Econometrics-Skills
```

With a skill-aware client, open [cjoe-workflow](skills/cjoe-workflow/SKILL.md) first. Keep `skills/` and `resources/` together; copying a single skill without its references breaks local links. Try a fictional request: “The study has a variance bound and a monthly forecast. I want to check whether revised indicators were available at the forecast origin.” The first stop is `cjoe-forecast-validation`, not a proof review.

| Skill | Decision |
|---|---|
| [cjoe-workflow](skills/cjoe-workflow/SKILL.md) | Check role, requested action and evidence type before choosing one route. |
| [cjoe-fit-positioning](skills/cjoe-fit-positioning/SKILL.md) | Separate a new measurement problem from a change of sample. |
| [cjoe-theory-audit](skills/cjoe-theory-audit/SKILL.md) | Trace quantifiers, asymptotic regimes and feasible substitutions. |
| [cjoe-simulation-audit](skills/cjoe-simulation-audit/SKILL.md) | Audit valid runs, common draws and failures separately. |
| [cjoe-identification](skills/cjoe-identification/SKILL.md) | Map exposure timing, untreated support and changing target populations. |
| [cjoe-forecast-validation](skills/cjoe-forecast-validation/SKILL.md) | Check release vintages, label availability and benchmark alignment. |
| [cjoe-review-synthesis](skills/cjoe-review-synthesis/SKILL.md) | Compare definitions and estimands before combining claims. |
| [cjoe-data-provenance](skills/cjoe-data-provenance/SKILL.md) | Trace a table cell through linkage, revisions and attrition. |
| [cjoe-references](skills/cjoe-references/SKILL.md) | Reconcile author–year keys, alphabetical order and publication versions. |
| [cjoe-ai-disclosure](skills/cjoe-ai-disclosure/SKILL.md) | Separate prohibited work from the evidence needed for permitted assistance. |
| [cjoe-submission](skills/cjoe-submission/SKILL.md) | Distinguish manuscript fields, written disclosures and live portal checks. |
| [cjoe-revision](skills/cjoe-revision/SKILL.md) | Track which findings depend on a changed condition, date or data vintage. |

## Try the two failure cases

- **Theory and simulation:** 912 intervals cover the target out of 950 valid runs. Out of 1,000 attempts, what happened to the other 50?
- **Applied forecasting:** a March indicator was released in April and revised in May. Which version was used for an April forecast?

[Worked runs](resources/worked-examples/README.md) include contrasting controls and expected outputs. The [offline utility and tests](resources/code/README.md) use only the Python standard library. [Published examples](resources/exemplars/library.md) are separately sourced, not synthetic results.

See the [official source map](resources/official-source-map.md) for the verified scope, filing instructions, AI boundaries and preflight rules. The [resource guide](resources/README.md) explains what automation cannot establish. Neither the venue nor its editors endorse this independent pack.
