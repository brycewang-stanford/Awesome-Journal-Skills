# External Tools for INFORMS Journal on Computing

What a computational paper for this journal calls on, by task. The experiment is the evidence here, so most entries serve a fair comparison or a repository that runs.

## Instances and competitors

| Tool or source | What to use it for |
|----------------|--------------------|
| MIPLIB-class libraries | Mixed-integer programming instances that referees know. Report the whole set you chose, not the part you win |
| TSPLIB-style and other problem-specific libraries | Routing, scheduling, packing and network problems with published best results |
| A documented instance generator | When no public set fits. Keep the parameter ranges and the seeds, and deposit the instances themselves |
| SimOpt testbed (see [`exemplars/library.md`](exemplars/library.md)) | Simulation-optimization problems with a common interface for comparing solvers |
| CPLEX, Gurobi, SCIP or HiGHS | The solver baseline for exact methods, run at default and tuned. Record the version and every parameter changed |
| The competitor's own code | Re-run it on your machine. Look first in the journal's GitHub organization; run times copied from another paper come from other hardware |

## Running and measuring

| Tool | What to use it for |
|------|--------------------|
| Run scripts with a fixed time limit, thread count and seeds | One command per table. Log raw output, not only averages |
| A separate tuning set | The same budget for your method and for its competitors, never on the test instances |
| Performance profile (Dolan–Moré) | Compares several methods over a full instance set in one figure, with time-outs counted |
| Wilcoxon signed-rank test, with a Holm correction for several methods | Paired comparisons on run times, which are too skewed for a t-test |
| Log-scale plot of time or memory against size | Shows whether growth agrees with the complexity you prove |
| Time-to-target or quality-over-time plot | Heuristics and other methods that can be stopped early |
| Pinned environment: `requirements.txt`, `Manifest.toml` | Lets a referee rebuild what you ran |

The Stata and Python scripts in [`code/`](code/) estimate causal effects. An algorithm paper has no use for them; they serve only a paper that evaluates a computing tool with observational or experimental data.

## Repository and submission

| Tool or check | What to use it for |
|---------------|--------------------|
| Template repository, `github.com/INFORMSJoC/2019.0000` | Start here. It has `README.md`, `LICENSE` and `AUTHORS`, with `src/`, `data/`, `scripts/`, `results/` and `docs/` |
| IJOC software and data site, https://informsjoc.github.io/ | How earlier papers laid out their code, and code you can compare against |
| Clean-machine test | Follow your own README from the start and regenerate every table before a referee tries |
| `JOC-template.tex` | The journal's LaTeX format. Check the 25-page limit in this template, not in your own |
| Abstract check | At most 300 words and no formulas or notation |
| `tools/preflight.py` (repository root) | Compares the file with the journal's stated limits: `--venue informs-journal-on-computing-skills` |
| ScholarOne, `mc.manuscriptcentral.com/ijoc` | The submission site, and the place to see the current list of areas and the blinding instructions (待核实: official pages disagree on blinding) |

Rules and dates are in [`official-source-map.md`](official-source-map.md).
