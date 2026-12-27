---
name: ca-a-cancer-journal-for-clinicians
description: "Use when targeting CA: A Cancer Journal for Clinicians (CA Cancer J Clin) or deciding whether an oncology manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics."
---

# CA: A Cancer Journal for Clinicians (ca-a-cancer-journal-for-clinicians)

## Journal positioning

CA: A Cancer Journal for Clinicians is published for the American Cancer Society by Wiley. It publishes comprehensive, mostly invited reviews, American Cancer Society guidelines, and the recurring Cancer Statistics articles on the burden of cancer in the United States. The readership is broad-practice oncology: oncologists, primary-care clinicians, cancer researchers, and public-health professionals who need synthesis, not primary data discovery. Most articles are solicited reviews. Original research is generally not accepted, with two exceptions: the American Cancer Society's own Cancer Statistics articles and, by pre-submission query, high-impact phase III randomized trials.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the ACS / Wiley site and the editorial submission system.

## When to trigger

- An author is invited by the CA editors to write a review, clinical update, or cancer-statistics analysis.
- A comprehensive review of a major cancer topic is planned and the author wants to assess whether to approach the CA editors with an outline and abstract.
- A potentially practice-changing phase III randomized trial is ready and the author is weighing a pre-submission query to CA.
- The author needs to understand CA's editorial DNA before responding to an invitation or drafting an inquiry letter.
- A primary-research cancer manuscript is being mis-targeted here and needs re-routing.

## Scope & topic fit

- The annual Cancer Statistics series (U.S. incidence, mortality, survival, trends): the defining franchise of the journal, written by American Cancer Society authors; outside statistics papers are not considered.
- Authoritative, clinician-oriented reviews of cancer prevention, screening, diagnosis, treatment, and survivorship across major cancer types.
- Global cancer burden analyses and international epidemiological updates commissioned alongside the statistics reports.
- American Cancer Society guidelines for prevention and survivorship care, by ACS authors; unsolicited guidelines, systematic reviews, and meta-analyses are not considered.
- Prospective, high-impact phase III randomized trials that could inform standards of care (query first; secondary analyses are not considered).
- Emerging modalities (immunotherapy, targeted agents, precision oncology, liquid biopsy) covered as clinician-facing synthesis once sufficient evidence warrants a definitive statement.

## Method & evidence bar

- Reviews must synthesize the highest-quality evidence (meta-analyses, landmark trials, major cohort studies) rather than re-reporting a single dataset.
- The Cancer Statistics content demands rigorous epidemiological methods, transparent data sourcing from registries (SEER, NPCR, ACS surveillance databases), and clear uncertainty/confidence-interval reporting.
- Clinical updates must reflect current guideline landscapes (ASCO, NCCN, ACS guidelines) and situate recommendations within the evidence hierarchy.
- Statistical claims require complete methodological transparency; suppress-rule handling and population-denominator choices must be reported.
- Primary clinical-trial data only through the phase III randomized-trial route; mechanistic laboratory research is outside scope.

## Structure & house style

- Invited articles follow a narrative review structure with a strong clinical-takeaway orientation throughout; subsection headers should guide busy clinicians efficiently.
- The abstract (250 words or less) should distill the key clinical message; recommendations should be actionable and readable by non-oncologists.
- Tables and figures must be publication-quality and clinician-interpretable; data-dense epidemiological maps and trend charts are signature exhibits for the statistics series.
- Author credentials and conflict-of-interest status are prominent; the ACS editorial brand requires transparent funding and affiliation disclosure.
- Referencing must be comprehensive but prioritized toward landmark studies and clinical evidence rather than exhaustive literature cataloguing.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://acsjournals.onlinelibrary.wiley.com/hub/journal/15424863/homepage/forauthors.html (the site refused automated reads; read 2026-12-27 from an archive snapshot of 2024-11-25, the newest available; that text is marked as updated 16 September 2022, so re-check every point on the live page).
- Verified essentials, as of those readings:
  - Every unsolicited manuscript needs the editors' approval of an outline and abstract first; otherwise it is returned without review. Email the editorial office; sending a finished manuscript at the proposal stage is discouraged.
  - Review articles: 7,000 to 10,000 words including references and tables (more at the editor's discretion); abstract 250 words or less; 3–7 MeSH keywords; AMA style.
  - Single-anonymous review. Conflict-of-interest and funding statements must be in the manuscript file; work written with industry assistance or funded by tobacco companies is not considered.
  - No submission, page, or color fees; accepted papers appear under CC BY-NC-ND at no charge, but another license required by a funder carries an APC.
- Re-check figure-preparation requirements and table formatting standards.
- Re-check conflict-of-interest and funding-disclosure requirements (ACS standards are strict given the journal's public-health role), AI-use disclosure, and data-source citation requirements for statistics content.
- If registry or surveillance data are used, confirm data-use agreements, deposition or availability statements, and any suppression or confidentiality obligations.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] The manuscript was invited, or the editors have approved a pre-submission outline and abstract.
- [ ] The central message is phrased as a clinical or public-health takeaway, not as a discovery claim.
- [ ] Every epidemiological figure traces to a named registry or surveillance database with explicit methodology.
- [ ] The review covers the current guideline landscape and situates evidence recommendations within it.
- [ ] Conflict-of-interest, ACS affiliation, and funding disclosures are complete and ready.

## Common desk-reject triggers

- Unsolicited manuscripts sent without an approved pre-submission inquiry, and primary research other than phase III randomized trials.
- Case reports, letters to the editor, and unsolicited systematic reviews, meta-analyses, statistics, or guideline papers.
- Reviews that rehash a narrow single-institution dataset rather than synthesizing the field-wide evidence base.
- Cancer statistics or epidemiology content that lacks transparent methodology, registry sourcing, or uncertainty quantification.
- Manuscripts addressing highly specialized mechanistic or translational questions of limited direct clinical practice relevance.
- Clinical updates that are not anchored to current major guidelines or evidence hierarchies, reducing utility to practicing clinicians.

## Re-routing decision

Unsolicited primary oncology research belongs at `journal-of-clinical-oncology` (ASCO flagship for definitive clinical trials), `the-lancet-oncology` (practice-changing clinical oncology), or `cancer-discovery` (AACR, high-impact translational/clinical biology). Mechanistic cancer biology without clinical synthesis framing belongs at `cancer-cell`. Epidemiological cancer research as a standalone study fits `jama`, `the-lancet`, or specialty oncology journals rather than CA.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] CA: A Cancer Journal for Clinicians
[Topic tags] <2–3 closest topics>
[Method/evidence] <is the content an invited or pre-approved review, or a high-impact phase III trial, not other primary data?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <invitation status / article type / abstract / COI disclosure / registry data sourcing>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
