---
name: environmental-science-and-technology
description: Use when targeting Environmental Science & Technology (ES&T) or deciding whether an environmental science or engineering manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Environmental Science & Technology (environmental-science-and-technology)

## Journal positioning

Environmental Science & Technology (ES&T) is the flagship ACS journal for environmental science and engineering, publishing primary research across the full spectrum from molecular environmental chemistry to environmental systems, exposure science, green engineering, and environmental policy at the science-policy interface. It is the discipline's workhorse venue: the audience is broad within environmental science but technically sophisticated, and the bar is a clear mechanistic or quantitative advance with demonstrated environmental relevance rather than Nature-family broad significance. ES&T Letters publishes shorter, urgent results; the main journal carries full Articles.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the ACS Publications site and the submission system.

## When to trigger

- The author names ES&T or Environmental Science & Technology as the target venue.
- An environmental chemistry, exposure, fate-and-transport, remediation, or green-engineering paper needs venue selection or framing guidance.
- The author is deciding between the main ES&T journal and ES&T Letters, or comparing ES&T with other environmental science venues.
- The author wants to check desk-reject risks before submitting.

## Scope & topic fit

- Environmental chemistry: fate, transport, transformation, and toxicology of pollutants and emerging contaminants in air, water, soil, and biota.
- Exposure science and environmental health: measurement, modeling, and mechanistic understanding of human and ecological exposure pathways.
- Green chemistry and green engineering: synthesis, process, or product design that reduces environmental impact with quantified evidence.
- Environmental systems, life-cycle assessment, and environmental footprint analysis with mechanistic or quantitative substance.
- Water and wastewater treatment technology with mechanistic insight or demonstrated performance advance.
- Atmospheric chemistry, aerosol science, and air quality processes at molecular-to-regional scales.

## Method & evidence bar

- Mechanism matters: a study should explain why a phenomenon occurs or why a technology works, not merely report that it does.
- Environmental relevance is required: experiments conducted at unrealistic concentrations or conditions must justify the relevance to real-world exposure or fate.
- Analytical rigor: method validation, detection limits, quality assurance, and appropriate blanks/controls are expected as a baseline, not a differentiator.
- Statistical analysis and uncertainty quantification must be appropriate to the data; significant figures and error propagation should be defensible.
- For treatment/engineering papers, performance must be benchmarked against relevant comparators under comparable conditions.
- Data/code availability: every published article must deposit its materials, data, and protocols in a public database; SI should contain sufficient methods for reproducibility.

## Structure & house style

- The introduction must establish the environmental problem and knowledge gap concisely, then state precisely what this study contributes mechanistically or quantitatively.
- ES&T uses Introduction, Materials and Methods, and Results and Discussion, with no separate Conclusion section; the methods section is expected to be complete enough for reproduction.
- The Results and Discussion should be argument-driven, not a sequential tour of figures; connect measurements to mechanism and to environmental significance.
- SI carries raw data, supplementary figures, extended methods, and QA/QC documentation.
- ACS style: references in ACS format; SI in separate files; abstract 150–200 words, one unstructured paragraph without references. A TOC graphic is required for Research Articles, Features, Reviews, Policy Analysis, and Perspectives.
- For ES&T Letters: shorter, urgent-result framing; its Letters run up to 3,000 words.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://researcher-resources.acs.org/publish/author_guidelines?coden=esthag (read 2026-12-27; the review-model and fee items below come from this repository's dedicated ES&T pack, verified 2026-11-24).
- Verified essentials, as of those dates:
  - Research Article and Policy Analysis 7,000 words; Review 10,000; Feature 5,000; Perspective 4,000. The count includes abstract, main text, and captions, and excludes references, graphics, and tables; over-length papers are returned or rejected.
  - Required: cover letter with every submission, 5–8 keywords, a data statement with repository and accession codes, and AI use disclosed in Acknowledgments. Suggest at least four non-conflicted reviewers.
  - Reviewers are anonymous but see author identities. The subscription route has no author fee; open access is optional.
  - For the full workflow install `est-skills`.
- Choose between a Research Article here and a Letter in ES&T Letters; in ES&T itself, "Letter to the Editor" is 500-word correspondence, not a research format.
- Confirm Supporting Information organization and what must be included (full methods, QA/QC, raw data).
- Deposit data in a public database, which ES&T requires for all published articles (author guidelines above, re-read 2026-12-28); use a general repository if no specialist one fits.
- Complete ACS authorship, funding, and competing-interest disclosure forms.
- Note ACS AI-use policy for text and figures.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the environmental mechanism or quantitative advance and its significance to real-world environmental conditions.
- [ ] The contribution is framed as mechanistic understanding or engineering advance, not as "the first study to measure X in location Y."
- [ ] Experimental conditions are justified as environmentally relevant, or scope conditions are explicitly delimited.
- [ ] Analytical QA/QC, blanks, recoveries, and detection limits are reported or referenced to SI.
- [ ] All data used for central conclusions are deposited in a public repository, and the manuscript's data statement names it.
- [ ] Article type and journal (ES&T Research Article vs. ES&T Letters) are confirmed and length is within current limits.

## Common desk-reject triggers

- Purely descriptive monitoring study with no mechanistic insight or advance beyond existing baseline knowledge.
- Experiments conducted at concentrations or conditions so far from environmental reality that relevance is not demonstrated.
- Missing QA/QC: no blanks, no recoveries, no detection-limit reporting for analytical work.
- A treatment/technology paper that benchmarks only against no-treatment control without comparison to state-of-the-art alternatives.
- Scope that belongs in a domain journal (pure toxicology without environmental chemistry; pure civil engineering without environmental mechanism).

## Re-routing decision

Papers with strong environmental chemistry but very specialized chemistry focus may fit `journal-of-the-american-chemical-society` if the chemical advance is primary. Papers with a dominant sustainability-systems or policy angle and cross-disciplinary integration may fit `nature-sustainability` or `one-earth` if significance is broad. Energy-environment intersection with engineering focus fits `energy-and-environmental-science`. Atmospheric chemistry or aerosol emphasis fits `atmospheric-chemistry-and-physics`; wider atmospheric science fits `journal-of-geophysical-research-atmospheres`, or `nature-geoscience` if significance is broad.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Environmental Science & Technology
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the mechanistic/quantitative advance and environmental relevance clear the ES&T bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type / length / abstract / SI methods / QA-QC / data-sharing / disclosures>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
