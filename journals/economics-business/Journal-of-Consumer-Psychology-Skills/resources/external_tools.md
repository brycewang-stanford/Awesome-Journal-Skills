# External Tools for Journal of Consumer Psychology

Most JCP papers rest on several experiments, so the tools below follow a study from design to deposit.

## Planning and running studies

| Tool or source | Use |
|----------------|-----|
| A priori power analysis | Set the N per cell before collection, and give the pilot or earlier estimate behind the assumed effect. For a study that predicts an effect will disappear, power the interaction rather than the simple effect |
| OSF Registries or AsPredicted | Register hypotheses, design, sample size, exclusions and analysis plan. JCP lets authors choose whether to preregister. Give the review file a link that hides your names. OSF has taken no new projects since 2026-11-16 and becomes read-only after 2027-02-19 (https://www.cos.io/osf-changes, read 2026-12-28), so use it only for a project you already have |
| Prolific, MTurk, CloudResearch | Recruit online samples. Record the platform, screening rules, attention checks and N before and after exclusions. The double-blind rule covers where the data were collected, so check how much the manuscript itself may say |
| Pretest of stimuli | Show that the manipulation moves the intended construct and leaves the nearest confounds alone, before the main study is run |

## Analysis

| Tool or source | Use |
|----------------|-----|
| PROCESS (Hayes) or lavaan | Bootstrapped confidence interval for an indirect effect, and the index of moderated mediation. With a measured mediator, call the evidence correlational |
| Spotlight or floodlight analysis | Probe an interaction: simple effects at chosen values, or the range of a continuous moderator in which the effect is reliable |
| StatsPAI `mediate` and `romano_wolf` | Mediation estimates, and a correction when one study tests several outcomes; see [execution-with-mcp](shared/empirical-methods/execution-with-mcp.md) |
| [Code kit](code/) | Built for observational panels (difference-in-differences, instruments, regression discontinuity). An experimental paper needs little of it. It has no template for ANOVA, moderated mediation or floodlight analysis |

## Files the journal asks for

| Tool or source | Use |
|----------------|-----|
| Methodological Details Appendix | Collect every item, scenario and stimulus, including measures you do not report in the text |
| ResearchBox, or a Dataverse with anonymous preview links | Hold data, materials and code. A first submission commits you to share on request; a revision must link to data the editor and associate editor can open |
| APA style | Format statistics and references. The author guidelines still name the 6th edition; see the [source map](official-source-map.md) |
| [Exemplar library](exemplars/library.md) | Find published JCP papers by topic before you claim that a process is new |
