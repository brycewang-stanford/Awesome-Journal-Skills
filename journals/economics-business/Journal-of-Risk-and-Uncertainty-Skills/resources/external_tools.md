# External Tools for Journal of Risk and Uncertainty

Official rules are in [`official-source-map.md`](official-source-map.md). The code kit in [`code/`](code/) is for observational data. It contains no elicitation task and no structural estimation of preferences.

## Experiments

| Tool or method | Use it to |
|----------------|-----------|
| z-Tree, oTree or Qualtrics | Run the decision screens. Keep the source file: with instructions and payment rule it is what lets a stranger repeat the study |
| Price lists (Holt–Laury and others) | Find a switching point or certainty equivalent. One list cannot separate curvature from weighting, so add menus that vary probabilities at fixed outcomes; report multiple switching |
| Becker–DeGroot–Marschak | Elicit a price. State that it is incentive compatible only under expected utility |
| Matching-probability task | Measure ambiguity attitudes, or repeat a price-list result with a second device |
| One randomly paid decision | Avoid wealth effects across tasks. Say that it assumes participants treat each decision in isolation |
| Saved random seeds and comprehension-check records | Regenerate the lottery order and show how the analysis sample was formed |
| Registry entry, if the study was preregistered | Link it, separate confirmatory from exploratory tests, and list deviations |

## Field data

| Source or method | Use it to |
|------------------|-----------|
| Wages matched to fatality risk by job | Estimate a VSL, with probes for workers' selection into risky jobs |
| Published VSL meta-analyses | Place a new estimate in the existing range and discuss publication selection |
| Insurer or administrative records | Study take-up as premiums and losses vary. Record access terms for the data statement |
| A separate survey of subjective probabilities | Tell a preference from a misjudged risk |
| [`04_iv.do`](code/stata/04_iv.do) and [`05_rdd.do`](code/stata/05_rdd.do) | Use premium or eligibility variation that moves price while beliefs stay put |

## Estimation and exhibits

| Tool | Use it to |
|------|-----------|
| Maximum likelihood, GMM or simulated moments | Estimate curvature, weighting, loss aversion or an ambiguity index. Test the code by recovering known parameters from simulated choices |
| CRRA, CARA and expo-power utility; Prelec and Tversky–Kahneman weighting | Show how far the parameter moves with the functional form |
| Mixture or random-coefficient models | Check that an average is not hiding two types of participant |
| `romano_wolf` in [`execution-with-mcp.md`](shared/empirical-methods/execution-with-mcp.md) | Correct for tests across many menus or treatments |
| A plot of w(p) against the 45° line, with a confidence band | Show the departure from expected utility at a glance |

## Submission

| Tool | Use it to |
|------|-----------|
| [Submission guidelines](https://link.springer.com/journal/11166/submission-guidelines) | Re-read the page limit and declarations; this pack read an archive copy |
| [Aims and scope](https://link.springer.com/journal/11166/aims-and-scope) | Confirm that the paper is not finance, game theory, a note, or built on Likert scales treated as cardinal |
| `python3 tools/preflight.py paper.docx --venue jru-skills` (from the repository root) | Check abstract length, keywords and required statements |
| Page count of the full PDF | Stay within 40 pages with notes, references, tables and legends; over 50 is rejected without review |
