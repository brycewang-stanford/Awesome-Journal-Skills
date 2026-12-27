---
name: poq-transparency-and-data-policy
description: "Use when preparing the transparency materials for a Public Opinion Quarterly (POQ) manuscript — the AAPOR-standard \"Appendix A: Disclosure Elements\", the replication package deposited to POQ's Harvard Dataverse, and the Data Availability Statement. POQ requires materials that reproduce exactly all published tables and figures, archived before typesetting. Prepares the materials; it does not waive requirements."
---

# Transparency & Data Policy (poq-transparency-and-data-policy)

POQ has two transparency demands that distinguish it from generic social-science venues: **AAPOR-standard
methodological disclosure** of every survey, and a **replication package** that reproduces exactly all
published tables and figures, archived in **POQ's Dataverse before the paper advances to typesetting**.
Build both as you go so acceptance does not stall.

## When to trigger

- Assembling **Appendix A: Disclosure Elements** for every dataset reported
- Building the replication/reproduction package for POQ's Dataverse
- A manuscript was accepted and the office requested materials before typesetting
- Data cannot be fully shared (privacy, ethics, provider restrictions) and you need the exemption path

## AAPOR disclosure — Appendix A: Disclosure Elements

POQ requires manuscripts to **disclose these elements for all data reported (if applicable) or link to
publicly available / published documentation**, gathered in an **"Appendix A: Disclosure Elements"**:

1. **Funding** — who sponsored the data collection.
2. **Exact question wording** of all survey questions used.
3. **Population under study** — a clear description.
4. **Sample design** — frame, selection, stratification, clustering.
5. **Method and dates of data collection** — mode(s) and field period.
6. **Response rate and how it was calculated** — per **AAPOR Standard Definitions** (state RR1–RR6 and
   show the disposition-code computation).
7. **Sample sizes and a discussion of the precision** of the findings.
8. **Design effect due to clustering and weighting** — discuss the adjustment.

POQ's own **Appendix A template** goes further than these eight: it also covers the research sponsor and
conductor, contact and incentive strategies, weighting, data-quality checks, panel details, interviewer
or coder training, screening, stimuli and sample dispositions, and asks you to say which elements do not
apply and why. Every article or note needs one, and it is published with the paper. The template follows
AAPOR's standards as of June 2024.

**AI in data collection or processing.** AAPOR revised its Code in **June 2026**. Its disclosure standards
now require saying what AI was used for (for example generating responses, interviewing, cleaning, coding)
and at which steps researchers validated it, and make clear when a sample includes AI-generated rather
than human responses. POQ applies the AAPOR Code, so report this in Appendix A even though POQ's template
does not list it yet.

For secondary data, **link to the public documentation** rather than reproducing it.

## Replication package — POQ Dataverse (Harvard)

1. **Deposit to POQ's Dataverse** on Harvard Dataverse (the journal's permanent archive with
   persistent identifiers) — not a personal website or generic cloud link.
2. **Reproduce exactly** all published tables and figures: data + code + documentation sufficient to
   regenerate every reported result. Master script + README + pinned versions + seeds.
3. **Archived before typesetting** — accepted manuscripts do not advance until materials are in place.
4. **Data Availability Statement (DAS)** in the article's endmatter, required once the paper is accepted.
5. **At minimum**, for quantitative work: a data file, a codebook for each data file, a script that
   produces every table and figure, and a readme. Qualitative work is held to the same standard or must
   justify an exception.

## When data cannot be shared (exemption path)

- **Ask the editors for an exemption in writing**, preferably at submission, otherwise right after an
  R&R invitation. Grounds: risk to respondents, data owners who prohibit disclosure, or another
  compelling ethical reason.
- For restricted data, attach the license agreements and your IRB materials; for re-identification risk,
  attach the IRB materials. Requests are judged case by case.
- A **twelve-month embargo** from the article's appearance in an issue may be requested. The request must
  describe the other manuscripts planned from the data, and the files must still be uploaded.
- Access instructions and **synthetic data** help readers but are good practice, not a stated POQ rule.

## Build-as-you-go checklist

- [ ] **Appendix A** filled in from POQ's template (all elements, or links) for every dataset
- [ ] Response rate stated **with AAPOR definition + calculation**
- [ ] One **master script** regenerates **every** table and figure
- [ ] **README** + provenance + **seeds** + **pinned versions**
- [ ] Exhibit numbers in the manuscript **match** package output exactly
- [ ] **Data Availability Statement** drafted for the endmatter
- [ ] Restricted data: written exemption or embargo request with license/IRB documents

## Anti-patterns

- A response rate with no AAPOR definition or calculation (an Appendix A failure)
- Treating the deposit as a post-publication afterthought (it gates typesetting)
- Code that does not actually reproduce the printed tables/figures
- A personal URL instead of POQ's Dataverse
- Assuming restricted data are exempt without a written request approved by the editors

## Output format

```
【Appendix A】every template element present, linked, or marked not applicable? [Y/N]
【Response rate】AAPOR definition + calculation shown? [Y/N]
【Repository】POQ Dataverse (Harvard) — package staged? [Y/N]
【Reproduces tables/figures?】master script verified locally? [Y/N]
【Documentation】README + provenance + seeds + pinned versions? [Y/N]
【DAS】drafted for endmatter? [Y/N]
【AI used in data collection/processing?】task + validation disclosed in Appendix A? [Y/N/NA]
【Restricted data?】exemption or embargo requested in writing? [Y/N/NA]
【Next】poq-review-process
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reproducibility tooling and the AAPOR disclosure checklist
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — AAPOR disclosure elements, POQ Dataverse, DAS, embargo
