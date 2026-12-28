---
name: nejm
description: Use when targeting The New England Journal of Medicine (NEJM) or deciding whether a clinical medicine manuscript fits this venue. Encodes the journal's fit, framing, practice-changing evidence bar, CONSORT/registration requirements, house style, official-submission re-check, and desk-reject heuristics.
---

# The New England Journal of Medicine (nejm)

## Journal positioning

The New England Journal of Medicine, published by the Massachusetts Medical Society, is one of the leading general medical journals. It publishes clinical trials, epidemiological studies, and clinical reviews that change or define standard-of-care practice across all of medicine. The NEJM editorial culture is centered on clinical practice impact: a study must be definitive, practice-changing, and broadly relevant to physicians across specialties — not merely statistically significant or methodologically rigorous in the abstract. The readership is the global physician and clinical-researcher community; non-clinicians are a secondary audience. This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on nejm.org.

## When to trigger

- The author names NEJM or The New England Journal of Medicine as the target venue.
- A randomized controlled trial, definitive epidemiological study, or landmark diagnostic-accuracy study has clear practice-changing implications across medicine.
- A clinical research team needs to calibrate whether their study meets the NEJM significance bar or should route to The Lancet, JAMA, or a specialty journal.
- The author needs NEJM's specific format requirements (structured abstract, CONSORT, registration) and desk-reject risks before submitting.

## Scope & topic fit

- Randomized controlled trials with definitive efficacy and safety data for interventions relevant across a broad clinical population — these are NEJM's core product.
- Landmark epidemiological studies (large prospective cohorts, definitive case-control studies) that establish causal links between exposures and clinical outcomes at population scale.
- Diagnostic-accuracy studies for novel biomarkers or imaging strategies when the population and clinical implications are broad and the design is definitive.
- Device and procedure trials: non-inferiority, superiority, or equivalence trials for surgical interventions, devices, or procedures when the clinical impact is field-defining.
- Global health and pandemic-response studies with broad public-health implications, including vaccine trials, outbreak surveillance, and therapeutic trials in high-burden diseases.
- Clinical cases: Brief Report is NEJM's format for 1-3 patients or a single family (it is not a short trial report). Case Records of the Massachusetts General Hospital is not among the article types on the author page checked.

## Method & evidence bar

- Practice-changing evidence is the editorial standard: a positive RCT must be definitive (adequately powered, pre-specified primary endpoint, appropriate control arm), not exploratory or hypothesis-generating.
- Trial registration is mandatory: all clinical trials must be registered in an acceptable registry (one on the WHO's list, such as ClinicalTrials.gov, or a WHO ICTRP primary registry) before the onset of patient enrollment; NEJM checks this at submission, before peer review.
- Randomized trials should include a CONSORT-format flow diagram, and the editors encourage authors to supply the information in the CONSORT checklist. STROBE (observational), STARD (diagnostic), and PRISMA (systematic reviews) are good practice, but the NEJM author pages checked do not name them as submission requirements.
- Pre-specified analysis plans: primary endpoints, secondary endpoints, subgroup analyses, and statistical methods must be pre-specified; post-hoc subgroup fishing is a desk-reject trigger.
- Safety data: all efficacy trials must provide complete adverse-event reporting; NEJM applies a high standard for safety characterization.

## Structure & house style

- NEJM uses a **structured abstract** for Original Articles: Background, Methods, Results, Conclusions — four labeled paragraphs, 250 words at most in total, with the trial registration number.
- The structured abstract must convey the trial design, population, intervention, primary endpoint, key result with effect size and confidence interval, and clinical conclusion — not p-values alone.
- The introduction should be brief (2–3 paragraphs) and frame the clinical gap directly; write for a generalist physician, not a subspecialist.
- Tables and figures must be self-contained; trials should include a CONSORT-format flow diagram.
- Supplementary appendix carries extended methods, additional analyses, and supplementary tables; the main paper must be readable without it.
- NEJM posts every author's ICMJE disclosure form with each research article.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.nejm.org/author-center/article-types, https://www.nejm.org/author-center/new-manuscripts, and https://www.nejm.org/about-nejm/editorial-policies (taken from this repository's NEJM depth-pack source map, verified 2026-11-23; nejm.org refuses automated reads, so that map rests on search renderings, and the limits and policies below were checked again on 2026-12-27 against archive copies of 2025-06-04, 2025-07-07, and 2026-07-31 respectively).
- Verified essentials, as of 2026-11-23 unless another date is given:
  - Original Article: at most 2,700 words (excluding abstract, figure legends, and table notes), 5 tables and figures combined, and 40 references; structured abstract of at most 250 words.
  - Trials: registration before enrollment, ICMJE data-sharing statement, and (for all interventional trials) protocol and statistical analysis plan with the submission.
  - Each author's ICMJE disclosure form is filed through CONVEY during revision, before acceptance, not at first submission (https://www.nejm.org/author-center/revised-manuscripts, archive copy of 2025-06-16, read 2026-12-28). Any AI use is described in both the cover letter and the submitted work; a cover letter is otherwise optional (archive copy of 2025-07-07).
  - No submission or publication fees (archive copy of 2026-07-31). At least two peer reviewers; the NEJM pages read name no blinding model, but authors are not anonymized: the title page lists them (archive copies, read 2026-12-28).
- For the full workflow install `nejm-skills`.
- Confirm trial registration: the registration number goes in the abstract, and the registry name and number in the manuscript; registration must precede first patient enrollment.
- For randomized trials, include the CONSORT-format flow diagram and provide the CONSORT checklist information in the manuscript or supplementary appendix.
- Re-check article-type requirements: Original Article, Special Article, Brief Report, Clinical Problem-Solving, Clinical Practice Review, Other Review, Perspective, Sounding Board — each has distinct format and length norms.
- Verify competing-interests disclosures: every author files the ICMJE form at revision, and NEJM posts the forms with the article; a separate, stricter policy covers reviews and editorials.
- Confirm data-sharing: NEJM adheres to the ICMJE data-sharing policy — trials must include a data-sharing statement specifying what data will be shared, with whom, and when.
- Check AI-use disclosure, IRB/ethics approval, informed consent documentation, and any DSMB (Data Safety Monitoring Board) statement for trials.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating what clinical practice this paper changes and for which patient population — if this cannot be stated clearly, the paper may not be NEJM-tier.
- [ ] The trial is prospectively registered in a registry NEJM accepts; the registration number and date appear in the manuscript.
- [ ] The CONSORT flow diagram is ready as a figure, and the CONSORT checklist information is covered in the manuscript or appendix.
- [ ] The primary endpoint is pre-specified and clearly distinguished from secondary and exploratory endpoints in the analysis plan.
- [ ] The structured abstract is drafted with all four sections (Background, Methods, Results, Conclusions) in NEJM format; effect size with 95% CI is stated in Results.
- [ ] Competing-interests and data-sharing statements are prepared for all authors.

## Common desk-reject triggers

- Trials that are not prospectively registered, or registered after enrollment began; NEJM's policy page says manuscripts describing primary results of nonregistered trials will be turned away before peer review.
- Studies that are adequately powered but do not produce practice-changing findings: a well-conducted trial of a marginal intervention is not NEJM-tier.
- Post-hoc subgroup analyses presented as primary findings without pre-specification.
- A missing CONSORT flow diagram, or one that does not account for all randomized participants.
- Observational studies framed with causal language without a credible epidemiological design (propensity matching alone is insufficient for NEJM-level causal inference claims).
- Single-center trials for conditions where multicenter evidence is expected — underpowered or ungeneralizable designs for the significance level claimed.

## Re-routing decision

- Landmark clinical evidence in oncology → `the-lancet-oncology` or `journal-of-clinical-oncology`.
- High-impact cardiology trial → `circulation` or `european-heart-journal`.
- Global-health or policy-focused clinical study → `the-lancet` or `jama`.
- Translational (mechanism-to-clinic) framing → `nature-medicine` or `science-translational-medicine`.
- Solid but not paradigm-shifting → `jama`, `the-bmj`, or `annals-of-internal-medicine`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] The New England Journal of Medicine
[Topic tags] <2–3 closest topics>
[Method/evidence] <is this practice-changing, adequately powered, pre-registered, and CONSORT-compliant?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <trial registration / CONSORT checklist / structured abstract / data sharing / COI / IRB / article type>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
