---
name: tjyj-replication
description: "Use when planning or validating the data, code and derivation files for 《统计研究》 (Statistical Research), from first upload to the ten-day response after a proposed acceptance. Distinguish permission for editorial access from permission for public release."
---

# 《统计研究》 · 复现材料 | Replication handoff

Use the two [official documents under D](../../resources/official-source-map.md) together. The announcement describes the submission commitment and a later deadline. Its attached specification also calls for files **at submission**. Do not translate either into “all materials can wait” or “every raw dataset must be public”.

## Determine applicability and stage

- Record the original submission date, study components and latest message. For submissions from **2025-10-01 inclusive**, the announcement ties entry to agreement with the requirements. Do not backdate a new requirement to earlier submissions without evidence of applicability.
- The specification’s closing scope lists empirical, experimental, simulation and calibration work. Section II(A)(1) separately mentions empirical analysis, simulations, experiments and mathematical proofs at submission. Check the initial upload fields for applicable materials, including original data, code, supporting screenshots and methods. For a pure proof or calibration paper, identify the exact clauses that do and do not mention it. If the instructions or upload slots conflict, record the question for the author to resolve with the editor.
- After final review, use **receipt of the proposed-acceptance notice** as the trigger for the ten-day response, not submission, revision, publication or an inferred decision date. Consult the actual notice for details. If the date is unknown, do not invent a due date.

## Assemble only permitted artifacts

| Evidence | Check against the specification |
|---|---|
| Public input | Source, precise retrieval location, search parameters, access date and transformations |
| Survey or case study | Collection time and place, sample and design, verification evidence, schedule, instrument and coding process where applicable |
| Empirical or simulation analysis | Raw input or permitted sample, cleaning code and logs, final analysis dataset, final estimation code and logs |
| Random draws | Generation process, seed, software and OS versions, code and results |
| Experiment | Design, participant selection, protected source observations, experiment and analysis code, ethical handling |
| Mathematical model | Derivations for lemmas, propositions and corollaries; map proof-only claims without forcing in fictitious data |

Check the variable dictionary against manuscript notation. Ask for a readme covering preprocessing, versions and exact run order. For each figure, table, online exhibit and proposition, trace an input, transformation and output or proof locator. A logfile without the corresponding code cannot establish reproduction. Use [execution-with-mcp](../../resources/shared/empirical-methods/execution-with-mcp.md) only for authorized local work. Do not execute unreviewed third-party code or transfer data to an external runtime.

## Resolve access before handoff

Separate rights to **process locally**, **provide privately to the editor** and **release publicly**. A valid analysis license need not allow either transfer. A desensitized sample can illustrate code only if permitted and safe; it does not establish reproduction of restricted results. Identify unsupported outputs explicitly.

The announcement calls for uploading reasons if the author declines public release; the specification also calls for supporting evidence when declining provision. Check both against the actual notice within the ten-day window. Never attach confidential contracts or identifying evidence without permission and a suitable channel. Neither silence nor an explanatory note guarantees acceptance. The notice states that if neither the materials nor the explanation is provided within the ten days, the submission is rejected.

Return a stage-by-file matrix with rights, owner, status, missing evidence and the next decision. Do not equate a complete inventory with successful reproduction. The [worked handoff](../../resources/worked-examples/handoff.md) illustrates both outcomes.

## Worked decision: a license boundary

```text
Synthetic study: empirical article submitted in 2026; proposed acceptance
received, exact receipt date not yet provided.
Available: author-owned code and logs. Vendor data: local processing only.
Missing: confirmation of whether a sample may leave the secure facility.
Disposition: keep the raw file and any unauthorized sample local. Check
the notice date now, inventory releasable code, and identify what evidence
can safely support the explanation for restricted inputs. Mark outputs
dependent on those inputs as not independently reproduced.
Do not silently substitute simulated rows for the original observations.
```
