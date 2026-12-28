---
name: jama-structured-abstract
description: Use when writing or auditing the JAMA structured abstract and the Key Points box for a JAMA manuscript. Enforces the exact JAMA heading set and quantified results; it does NOT design the study or run statistics.
---

# Structured Abstract & Key Points (jama-structured-abstract)

## When to trigger

- The abstract is a single block paragraph rather than JAMA's structured headings
- Results in the abstract lack effect sizes / 95% CIs
- A trial abstract has no Trial Registration line
- The manuscript lacks a Key Points section (required for research manuscripts and systematic reviews)

## The JAMA structured-abstract headings (Original Investigation)

Use these headings in order. The abstract is limited to 350 words (Instructions for Authors, archive capture of 2026-12-20; confirm before submission).

1. **Importance** — why the clinical question matters to a broad audience (1–2 sentences).
2. **Objective** — the precise question/hypothesis, ideally one sentence.
3. **Design**, **Setting**, **Participants** — three separate sections at submission (JAMA combines them as "Design, Setting, and Participants" when editing accepted papers): study type, dates, follow-up duration; setting and number of sites; eligibility and sample size.
4. **Intervention(s)** (trials) or **Exposure(s)** (observational) — what was given/compared or what was studied.
5. **Main Outcome(s) and Measure(s)** — the **pre-specified primary outcome** and key secondary outcomes, defined; state if any outcome was post hoc.
6. **Results** — sample numbers and key demographics; the primary outcome with **effect size and 95% CI**; salient secondary outcomes and harms. Lead with numbers, not adjectives.
7. **Conclusions and Relevance** — what the primary outcome supports and its clinical implication. Do **not** overstate; do not promote a secondary outcome.
8. **Trial Registration** — for clinical trials only, the registry name, registration number, and registry URL (e.g., ClinicalTrials.gov, NCT number, https://clinicaltrials.gov).

For meta-analyses, use Importance; Objective; Data Sources; Study Selection; Data Extraction and Synthesis; Main Outcome(s) and Measure(s); Results; Conclusions and Relevance. For systematic reviews without meta-analysis, use Importance; Objective; Evidence Review; Findings; Conclusions and Relevance. Both are also limited to 350 words. Narrative reviews use a 3-part abstract (Importance; Observations; Conclusions and Relevance) of no more than 300 words. Reporting a protocol registration (e.g., PROSPERO) is good practice; JAMA's instructions do not ask for it in the abstract.

## Key Points box

Research manuscripts and systematic reviews require a **Key Points** section, placed before the abstract (narrative reviews take none):

- **Question** — the study question in one sentence.
- **Findings** — the main result, in basic numbers, stating whether it was statistically significant, without test results or measures of variance (no CIs or P values); note the design (e.g., "In this randomized trial of N patients …").
- **Meaning** — the clinical takeaway in one restrained sentence.

Limit it to 75-100 words. It must agree exactly with the abstract and the body.

## Worked example: a JAMA Results line and Key Points (illustrative)

Vignette (illustrative): a multicenter randomized clinical trial, N = 1,900 adults with heart failure with preserved ejection fraction, exercise program vs usual care; pre-specified primary outcome 6-minute walk distance at 12 weeks.

- Abstract Results line: "Among 1,900 participants (mean age, 71 years; 54% women), 12-week 6-minute walk distance increased by a mean of 31 m (95% CI, 18-44 m) vs usual care; heart-failure hospitalization did not differ (absolute risk difference, -0.9 percentage points [95% CI, -3.2 to 1.4])."
- Key Points: Question — does the program improve functional capacity in HFpEF? Findings — in this randomized clinical trial of 1,900 adults, 6-minute walk distance improved by 31 m more than with usual care, a significant difference. Meaning — exercise may improve capacity, though hospitalization was unchanged.

The Conclusions stay bound to the primary outcome and the Key Points agree with the abstract.

## Reviewer pushback and the JAMA fix

- "Results give adjectives, not effect sizes." Fix: replace "markedly improved" with the estimate + 95% CI.
- "Conclusion rests on a secondary outcome." Fix: re-anchor Conclusions and Relevance on the primary outcome.
- "Key Points contradict the abstract." Fix: reconcile the number and design statement; add any missing registration line.

Calibration anchors (hedge where uncertain): the structured-heading set, numbers-first Results, and the Key Points section are durable JAMA features; word ceilings can change — confirm against current author guidelines.

## Checklist

- [ ] All required headings present and in order
- [ ] Importance frames general medical relevance, not just novelty
- [ ] Design, Setting, and Participants are separate sections that give dates, setting, eligibility, N, follow-up
- [ ] Primary outcome named and pre-specified; post hoc analyses flagged
- [ ] Primary result reported with effect size + 95% CI
- [ ] Conclusion matches the primary outcome — no spin, no secondary-outcome promotion
- [ ] Trial Registration line (registry, number, URL) present for trials
- [ ] Key Points box present (Question / Findings / Meaning) and consistent with the body
- [ ] Within the word limits (abstract ≤350; Key Points 75-100)

## Anti-patterns

- Block-paragraph abstract ignoring JAMA's headings
- Results section with adjectives ("markedly improved") but no numbers/CIs
- Conclusion that overstates or rests on a secondary/post hoc outcome
- Missing Trial Registration line on a trial
- Key Points that contradict the abstract or omit the design
- Reporting only a p-value for the primary outcome in the abstract

## Output format

```
【Headings present & ordered】yes / no
【Primary result + 95% CI in abstract】...
【Conclusion matches primary outcome】yes / spin to fix: ...
【Trial Registration line】present / missing / n.a.
【Key Points box (Q/F/M)】present + consistent / missing
【Word counts vs limits】abstract X/350 / Key Points X/100
【Next skill】jama-ethics-registration
```
