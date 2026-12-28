# External Tools for Experimental Economics

Listed in the order an experiment needs them: before the sessions, during them, in the analysis, and at submission.

| Tool or source | Use it for | Skill |
|----------------|------------|-------|
| AEA RCT Registry, AsPredicted | A dated pre-analysis plan naming the primary outcome, the primary comparison, the test and the exclusion rules, filed before data collection | [`expecon-topic-selection`](../skills/expecon-topic-selection/SKILL.md) |
| Registered Report (an article type of this journal) | Questions where a null would be as informative as a positive result: the design is judged before the data exist | [`expecon-topic-selection`](../skills/expecon-topic-selection/SKILL.md) |
| Power simulation by group | The sample size. Simulate matching groups, using variances from a pilot or earlier studies, and state the smallest effect you could detect | [`expecon-robustness`](../skills/expecon-robustness/SKILL.md) |
| z-Tree, oTree | Running the sessions. Keep the `.ztt` files or the whole oTree project with pinned requirements; the Data Editor asks for the programs | [`expecon-replication-package`](../skills/expecon-replication-package/SKILL.md) |
| ORSEE, hroot | Recruiting every treatment from the same pool, and documenting who was eligible | [`expecon-identification`](../skills/expecon-identification/SKILL.md) |
| BDM, Holt–Laury menu, binarized scoring rule, one randomly paid round | Making a truthful answer the best-paid one for each thing you elicit: valuations, risk attitudes, beliefs, repeated decisions. Report the exchange rate and the average payment | [`expecon-identification`](../skills/expecon-identification/SKILL.md) |
| Comprehension quiz | Pass rates by treatment, with the rule for failures fixed in advance. It answers the objection that the effect is confusion | [`expecon-identification`](../skills/expecon-identification/SKILL.md) |
| Permutation or Mann–Whitney test on group means; `wild_cluster_bootstrap` in StatsPAI ([guide](shared/empirical-methods/execution-with-mcp.md)) | Inference with few independent groups or sessions | [`expecon-robustness`](../skills/expecon-robustness/SKILL.md) |
| `romano_wolf` in StatsPAI, or Holm | Several outcomes or treatment comparisons. The single pre-registered primary test stands outside the correction | [`expecon-robustness`](../skills/expecon-robustness/SKILL.md) |
| CDF and round-by-round plots | Effects that sit in the tails, and learning or decay that an average over rounds hides | [`expecon-tables-figures`](../skills/expecon-tables-figures/SKILL.md) |
| Harvard Dataverse, Zenodo, OpenICPSR | The public deposit the ESA policy requires. New OSF projects can no longer be created | [`expecon-replication-package`](../skills/expecon-replication-package/SKILL.md) |
| Journal of the Economic Science Association (JESA) | The alternative for a short replication, a null result, a software note or a comment | [`expecon-submission`](../skills/expecon-submission/SKILL.md) |
| `tools/preflight.py` in this repository | Abstract length, keywords, references and exhibits before upload to Editorial Manager. Attach the participants' instructions yourself | [`expecon-submission`](../skills/expecon-submission/SKILL.md) |

The Stata and Python files in [`code/`](code/) are written for observational data. They help with field-experiment panels, not with group-level tests from the lab. Policies and fees are in [`official-source-map.md`](official-source-map.md).
