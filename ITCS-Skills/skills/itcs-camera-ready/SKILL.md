---
name: itcs-camera-ready
description: Use when preparing an accepted ITCS paper for open-access publication in LIPIcs — switching to the lipics-v2021 document class, de-anonymizing, completing LIPIcs metadata (ACM CCS, keywords, funding), folding in reviewer-noted fixes, and passing the Schloss Dagstuhl production checks.
---

# ITCS Camera-Ready

On acceptance, an ITCS paper becomes an **open-access LIPIcs article** (Schloss Dagstuhl),
Creative-Commons-licensed, with **no article-processing charge**. The camera-ready is a distinct
production process from submission: it uses the **`lipics-v2021` document class** (not the free
single-column submission format), requires **LIPIcs-specific metadata**, and is checked by the
Dagstuhl editorial office. This skill runs that pass. The deadline and any ITCS-specific page
limit come with the acceptance instructions — the [ITCS 2027 call](https://itcs-conf.org/) states
neither (read 2026-12-27; see
[`../../resources/official-source-map.md`](../../resources/official-source-map.md)).

**A one-page alternative exists.** The ITCS 2027 call lets authors ask the PC chair to publish
only a one-page abstract in the proceedings, with a URL to the full paper. Consider it when a
journal would object to a full conference version.

## Switch to the LIPIcs class

- **Use `lipics-v2021`** (the current LIPIcs LaTeX class from Dagstuhl). Do not submit the
  submission-time single-column format as camera-ready; the class controls layout, the DROPS
  metadata, and the license block.
- **Re-fit content to the LIPIcs style.** The class changes spacing and float handling; check that
  theorem environments, the appendix, and any figures still render cleanly.
- **Keep the length in the LIPIcs range.** The series recommends (does not require) at most 20
  main-text pages, for example 15 pages plus 5 of appendix, and expects about one page of
  flexibility around any limit a conference sets. The ITCS 2027 call states no number (read
  2026-12-27); follow the acceptance instructions.
- **Keep the class defaults:** `pdflatex`, the `plainurl` bibliography style, no author-year
  citations and no `natbib`.

## De-anonymize completely

The submission was lightweight double-blind; the camera-ready is fully attributed:

- **Restore author names, affiliations, ORCIDs, and emails** in the LIPIcs author blocks.
- **Restore acknowledgements and funding** lines you removed for anonymity — LIPIcs has a dedicated
  funding field; list grants and agencies there.
- **Convert third-person self-references back to natural form** where appropriate, and make sure
  no "[Author, YEAR]" placeholder from the blinding survives.

## Complete the LIPIcs metadata

LIPIcs/DROPS requires structured metadata beyond the PDF body:

- **ACM 2012 CCS concepts** — pick the Computing Classification System categories that match the
  paper; the class provides the `\ccsdesc` macro.
- **Keywords** — a short, specific list for indexing.
- **Author ORCIDs** where available: the LIPIcs instructions list e-mail, ORCID and funding as
  optional fields.
- **Funding** — per-author funding statements in the LIPIcs funding field.
- **Related-version links** — declare the arXiv/ECCC/ePrint full version as a "Related Version"
  (e.g., "Full Version") so the open record is linked from the published article.
- **Category / acknowledgements / license** blocks as the class template specifies.
- **Generative-AI disclosure** — Dagstuhl's own policy also asks for substantive use to be
  disclosed in the manuscript (for example in the acknowledgements or before the references), so
  carry the submission's AI Disclosure statement over.

## Fold in reviewer-noted fixes

Even without a rebuttal or revision round, the reviews often flag concrete corrections. The
camera-ready is where they land:

- Correct any misstated claim, add a missing citation, clarify a definition, or repair a proof gap
  the reviews identified.
- *Add* the clarification where the page allowance permits, rather than cutting — but keep the
  first-pages merits window clean (see [`itcs-writing-style`](../itcs-writing-style/SKILL.md)).
- Ensure the camera-ready and the public **full version stay in sync** after these edits (see
  [`itcs-reproducibility`](../itcs-reproducibility/SKILL.md)).

## Dagstuhl production checks

- **Compile with the exact `lipics-v2021` class and required packages**; the DROPS pipeline is
  strict about a clean build and correct metadata macros.
- **Leave the class's fonts, spacing, and colors alone** — Dagstuhl does the final typesetting from
  your LaTeX sources, produces the PDF/A itself, and replaces overrides with the defaults.
- **Bibliography** complete and consistently formatted; DOIs where available.
- **License and author approval:** articles appear under CC BY; answer Dagstuhl's author-approval
  request, where metadata corrections can still be made.
- **Register at least one author** to present: talks are in person. ITCS 2027 also asks authors to
  upload a pre-recorded talk of 20-25 minutes, which is posted online.

## Camera-ready checklist

```text
[Class]        lipics-v2021 used; content re-fit; page limit met (if the acceptance letter sets one)
[De-anonymize] names, affiliations, ORCIDs, emails, acknowledgements, funding restored
[Metadata]     ACM CCS, keywords, ORCIDs, funding, Related-Version (arXiv/ECCC/ePrint) all set
[Fixes]        reviewer-noted corrections folded in; merits window still clean
[Sync]         camera-ready and public full version agree
[Production]   clean lipics-v2021 build, no style overrides, author approval done, bib complete
[Presentation] a presenting author registered; 20-25 minute recorded talk uploaded (ITCS 2027)
```

## Reverify each cycle

- The camera-ready deadline and the current LIPIcs class version.
- Whether ITCS sets a camera-ready page limit (none stated for 2027) and whether the one-page-abstract option remains.
- The required metadata fields (CCS version, ORCID policy, funding format) on the DROPS/LIPIcs
  author instructions.

## Output format

```text
[ITCS camera-ready status] ready / needs work
[Class] lipics-v2021 building cleanly? stated page limit met? yes/no
[De-anonymized] all author/affiliation/funding fields restored? yes/no
[Metadata] CCS + keywords + ORCIDs + funding + Related-Version complete? yes/no
[Fixes+sync] reviewer corrections in; full version consistent? yes/no
[Fix queue] <ordered, with the production deadline>
```
