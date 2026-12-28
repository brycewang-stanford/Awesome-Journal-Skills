---
name: journal-of-marketing-research
description: Use when targeting Journal of Marketing Research (JMR) or deciding whether a marketing manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of Marketing Research (journal-of-marketing-research)

## Journal positioning

JMR is an American Marketing Association FT50 journal and the field's standard-bearer for methodological and substantive rigor. It publishes work that advances marketing knowledge through strong research design — quantitative modeling, measurement, and behavioral experiments — and is unusually demanding about the methods bar. JMR is the home for both the modeling/quantitative and the behavioral wings of marketing, judged on whether the design is sound and the substantive insight is real. Readership is the research-active marketing professoriate.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the AMA / SAGE site and the submission system.

## When to trigger

- The author names JMR (or the AMA / FT50 rigorous-methods marketing tier) as the venue.
- A quantitative-modeling, measurement, or behavioral-experiment marketing paper needs positioning for a venue that prizes design rigor.
- A substantive paper whose strength is its identification, measurement, or experimental control needs framing for the right audience.
- The author needs JMR's desk-reject risks and a credible JM / Marketing Science / JCR / JCP alternative list.

## Scope & topic fit

- Quantitative marketing: choice models, econometrics of marketing, pricing, advertising response, customer analytics, measurement and psychometrics.
- Behavioral marketing: consumer judgment and decision-making tested with rigorous lab/field experiments and process evidence.
- Methodology papers that give marketing researchers a better tool (estimation, measurement, experimental design) with a marketing payoff.
- Substantive findings that depend on, and showcase, a strong research design, and new marketing theory; the [JMR editorial statement](https://www.ama.org/editorial-guidelines-journal-of-marketing-research-2/) (read 2026-12-28) also welcomes qualitative data, meta-analyses, and analytical economic models that yield marketing insight.

## Method & evidence bar

- Design rigor is the defining filter: identification, internal/external validity, measurement validity, and statistical-inference correctness are scrutinized hard.
- Behavioral submissions need multi-study designs with mediation/moderation evidence and ruled-out alternatives; single-study, single-effect papers rarely clear the bar.
- Modeling submissions need correct estimation, identification of structural parameters, and robustness/out-of-sample checks.
- Replicability and transparency (data, code, materials, pre-registration where relevant) are taken seriously.

## Structure & house style

- The front end states the substantive question and why the design is the right way to answer it; the contribution is design + insight, not significance.
- Behavioral papers report a study chain that builds from effect to process to boundary conditions; modeling papers foreground identification and model fit.
- JMR uses an unstructured abstract (up to 200 words) and a single Web Appendix for additional studies, robustness, and technical detail.
- Writing keeps method detail rigorous but legible; the substantive takeaway is never buried under technique.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.ama.org/submission-guidelines-american-marketing-association-journals/ and https://journals.sagepub.com/author-instructions/mrj (facts below from the JMR depth pack's source map, verified 2026-11-23; AMA pages read live, the SAGE page through an undated copy on Sage's China reading platform, sage.cnpereading.com).
- Verified essentials, as of that date:
  - Double-anonymized review; separate title page and anonymized main document, through ScholarOne (mc.manuscriptcentral.com/ama_jmr).
  - 50-page maximum including references, tables, figures, and print appendices; one anonymized Web Appendix PDF is allowed outside the limit.
  - Unstructured abstract of up to 200 words in the third person; title of no more than 25 words; 3-8 keywords.
  - Report actual p-values (three digits, no asterisks), standard errors, and effect sizes; a Data Availability Statement is required, replication materials go to JMR's Dataverse at conditional acceptance and are reviewed by a Data Editor, and preregistration is encouraged but not required.
  - No fee to submit or publish on the subscription route.
- For the full workflow install `jmr-skills`.
- Re-check the abstract, page, and keyword limits, anonymization, AMA reference style, and web-appendix rules.
- Re-check current data/code/materials transparency, pre-registration, ethics/IRB, and AI-use disclosure policies.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the substantive marketing insight and why the design is the right vehicle for it.
- [ ] The contribution is stated as design + insight, not as a p-value or a single effect.
- [ ] Behavioral work has multi-study process and boundary evidence; modeling work has identification and robustness.
- [ ] The introduction positions the paper against recent JMR / JM / Marketing Science work.
- [ ] Abstract, web appendix, materials, and transparency disclosures match the current JMR guide.

## Common desk-reject triggers

- A single-study behavioral effect with no process evidence or ruled-out alternatives.
- A modeling paper with identification problems or no robustness/out-of-sample validation.
- A substantively thin paper that is "rigorous" but answers a question no one is asking.
- A method demonstration with no marketing payoff.

## Re-routing decision

- Broad substantive/strategic contribution with managerial reach → `journal-of-marketing`.
- Analytical/structural IO modeling where the model itself is the contribution → `marketing-science`.
- Consumer-behavior theory for an interdisciplinary audience → `journal-of-consumer-research`; psychological-process consumer work → `journal-of-consumer-psychology`.
- Strong but narrower marketing-strategy / B2B work → `journal-of-the-academy-of-marketing-science`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of Marketing Research
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the design rigor clear JMR's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / abstract / length / web appendix / pre-registration / transparency>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
