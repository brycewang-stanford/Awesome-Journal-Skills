---
name: cancer-cell
description: Use when targeting Cancer Cell or deciding whether a cancer-biology manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Cancer Cell (cancer-cell)

## Journal positioning

Cancer Cell is Cell Press's flagship cancer-biology journal, publishing mechanistic studies that illuminate how tumors initiate, progress, resist therapy, or interact with the immune microenvironment — and that carry explicit translational or clinical relevance. The readership spans cancer biologists, oncologists, and physician-scientists, so a paper must deliver both mechanistic depth and a clear statement of why the finding matters for cancer biology or patient care. It also publishes clinical and translational work, including clinical trials that yield biological insight, and the aims page asks submissions to take a systemic perspective on cancer (https://www.cell.com/cancer-cell/aims, archive snapshot of 2025-07-03, read 2026-12-28). Descriptive oncology and biomarker discovery without mechanism or biological insight do not belong here.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Cell Press site or submission system.

## When to trigger

- The author names Cancer Cell as the target venue.
- A mechanistic cancer study asks whether its translational framing and evidence depth meet the bar.
- A manuscript sits between Cancer Cell and Cancer Discovery, Nature Cancer, or Cell and the author needs to differentiate.
- The author needs Cancer Cell's most common desk-reject patterns and credible re-routing options.

## Scope & topic fit

- Oncogenic signaling, tumor-suppressor pathways, and driver mutations — studied mechanistically, not descriptively.
- Tumor immunology and the immune microenvironment: mechanism of immune evasion, checkpoint biology, cancer-immune co-evolution.
- Therapy resistance mechanisms with direct relevance to clinical strategies: genetic, epigenetic, or cellular plasticity routes.
- Metabolic reprogramming in cancer, including nutrient sensing and the interaction between cancer cells and the tumor microenvironment.
- Cancer stem cells, clonal evolution, intra-tumor heterogeneity — when the mechanistic insight is clear and the translational implication is explicit.
- Early detection, precision medicine, liquid biopsy, or multi-omic work when it yields biological insight, not only a diagnostic readout.

## Method & evidence bar

- For laboratory studies, treat mechanism as mandatory (clinical trials are judged on the biological insight they yield): a phenotype alone — even in a genetically engineered mouse model or patient-derived xenograft — does not meet the bar without a molecular explanation.
- Genetic validation is expected: at least two orthogonal perturbations (knockout/knockin, RNAi/CRISPR, pharmacological) targeting the same node; rescue experiments for causal claims.
- In vivo models must be fit-for-purpose; purely cell-line-based studies face high skepticism unless the mechanistic logic is very strong and the biology inaccessible in vivo.
- Translational anchor is required: patient-derived material, clinical cohort correlation, or direct clinical implication must be stated and supported, not merely mentioned.
- STAR Methods format required; reagents/cell lines/sequences/data deposited per Cell Press community standards.
- Statistical rigor expected: sample sizes, replicates (biological vs. technical), and appropriate tests reported; code/data availability required.

## Structure & house style

- Cell Press format: an unstructured one-paragraph Summary, with Highlights and an eTOC blurb supplied at final submission; title is declarative and mechanistic, not a question.
- STAR Methods section is mandatory and must be self-contained; key resources table (antibodies, cell lines, organisms, software, reagents) is a Cell Press standard.
- Figures should narrate a coherent mechanistic story across panels; supplemental figures carry additional validation; the main figure pathway should be readable without the supplement.
- The introduction positions the study against the current mechanistic understanding, not just citing incidence statistics; the final paragraph of the introduction should state the key advance clearly.
- eTOC blurb (third person, at most 50 words) and 3–4 Highlights (at most 85 characters each) carry the plain-language statement of context and significance.
- Data and code availability statement required; image quantification and source data for all graphs expected.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.cell.com/cancer-cell/information-for-authors (facts below verified 2026-11-24 in the depth pack's source map, partly through search rendering because cell.com refuses automated reads).
- Verified essentials, as of that date:
  - First submission is format-free (PDF or Word, under 20 MB in total), but the Declaration of Interests form is required from the start. The limits below apply at final submission.
  - Articles up to 7,000 words, Reports up to 4,000 (STAR Methods and references excluded); up to 8 main figures and tables; Summary up to 150 words; title up to 145 characters. A square graphical abstract is also requested. Source: the final-file checklist, https://www.cell.com/pb-assets/journals/EM/MasterFFCs/CCELLFFC-1753703594713.pdf (read directly 2026-12-27).
  - Single-anonymous review is the Cell Press standard; generative-AI use in writing needs its own declaration.
  - Optional open access USD 10,400 excluding taxes; the subscription route has only color-figure charges.
- For the full workflow install `cancer-cell-skills`.
- Confirm the key resources table format for this submission cycle.
- Re-check funding and author-contribution statement requirements.
- Verify data/code/reagent deposition requirements (GEO for sequencing, PDB for structures, cell-line authentication).
- Preprints: only the original submitted version of primary research may be posted; later versions, including the accepted one, are not supported (https://www.cell.com/cancer-cell/information-for-authors/journal-policies, search rendering read 2026-12-28).
- Confirm license options.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this mechanism matters for cancer biology or cancer therapy broadly — beyond the tumor type studied.
- [ ] The advance is framed as a mechanistic insight, not as "we show for the first time that gene X is mutated/overexpressed in cancer Y."
- [ ] At least two orthogonal genetic/pharmacological perturbations support the core causal claim.
- [ ] Patient-derived material or clinical data is integrated, not merely cited as motivation.
- [ ] STAR Methods, key resources table, and data/code deposition are prepared.
- [ ] The framing positions the paper against the relevant mechanistic canon in this cancer type or pathway.

## Common desk-reject triggers

- Purely descriptive: a gene is mutated/overexpressed/deleted in cancer, with no mechanistic explanation of how or why.
- Mechanism is proposed but evidence is indirect — no rescue, no orthogonal validation, correlation only.
- Translational hook is absent or superficial: the introduction cites patient statistics, but no patient-derived data or clinical correlation appears in the study.
- Study is entirely cell-line-based with no in vivo component and the biology could be addressed in vivo.
- Clinical-trial or biomarker-discovery papers that yield no biological insight — better suited to JCO, JAMA Oncology, or another clinical oncology journal.

## Re-routing decision

- Strong mechanistic story but less explicit translational angle → `cell` (if the advance is truly paradigm-shifting at the molecular level) or `molecular-cell` (if the mechanism is primarily molecular/structural).
- High-impact translational or clinical-trial result with mechanistic context → also consider `cancer-discovery` (AACR).
- Mechanistic immunology of cancer → `immunity` or `nature-immunology` if immunology is the primary advance, not the cancer angle.
- Solid mechanistic study below the Cancer Cell significance bar → Cell Reports, Cancer Research, or Oncogene.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Cancer Cell
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the mechanism + translational anchor clear Cancer Cell's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type/length / STAR Methods / key resources table / data-code deposition / ethics / disclosure>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
