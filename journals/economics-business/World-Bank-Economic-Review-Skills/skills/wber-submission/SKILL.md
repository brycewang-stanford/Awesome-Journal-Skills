---
name: wber-submission
description: Use when running the final pre-submission preflight for The World Bank Economic Review (WBER) via the ScholarOne ManuscriptCentral portal — the 40-page total cap, single-anonymized title page, JEL codes, endmatter data availability statement, and Short Paper limits. Final checks; it does not draft content.
---

# Submission Preflight (wber-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on ManuscriptCentral
- Unsure which files and format rules the WBER portal expects
- Confirming the 40-page cap, single-anonymized title page, and data availability statement are in order
- Deciding between the full-length and short-format track

## Process facts (检索于 2026-12-27；以官网为准)

- WBER is published by **Oxford University Press for the World Bank**; submission is through the **ScholarOne ManuscriptCentral** portal (`mc.manuscriptcentral.com/wber`), as **PDF**.
- **Editor (verified 2026-12-27): Eric Edmonds (Dartmouth College)** — Nina Pavcnik is no longer listed as editor. Co-editors on the OUP board page: Manuela Angelucci, Susan Godlonton, Remi Jedwab, Leora Klapper, Gianmarco León-Ciliotta, Norman Loayza, David J. McKenzie, Bob Rijkers, Alessandro Tarozzi, and Roy van der Weide. Re-verify on the OUP editorial-board page before naming an editor.
- **Length cap:** standard submissions **must not exceed 40 pages total**, at 12-point font, double-spaced, Times New Roman (or similar), one-inch margins — and the 40 pages **include all content subject to review**: tables, figures, references, footnotes, and appendices. A supplementary **online appendix**, uploaded as a separate file, is encouraged for additional material and sits outside the 40 pages.
- **Review model:** **single-anonymized** — only referees are anonymous. **Author names and affiliations go on the title page.** Do not blind the manuscript as if it were double-blind.
- **Data availability statement:** required for published articles, in the **endmatter under the heading "Data availability"**, with a link or unique identifier for the data where possible. Public release of data and code (where ethically possible) is a **condition of publication**; if you cannot release, **say so in the cover letter at submission**.
- **Tracks:** full-length articles **and Short Papers** — main text **under 7,000 words** (excluding abstract, references, tables, figures), abstract **≤150 words**, **up to 5 exhibits**, self-contained; select "Short Paper" as the article type. The editors aim for a first-round Short Paper decision within 6 weeks.
- **Review route:** the current guidelines (read 2026-12-28) describe no accept-or-reject route without revisions. The September 2025 version had one ("revisionless", for senior researchers); do not plan on it unless the portal still offers it.
- **JEL codes:** authors should provide them on submission. **Funding:** name sources (or state none) during submission, and in a "Funding" section placed before the Acknowledgements, beginning "This work was supported by". **Alt text:** required for every figure, in the main file under its caption, preceded by "Alt text:".
- **Editorial independence:** consistency with World Bank policy plays no role in selection — do not pitch the paper as endorsing a Bank position.
- **Not stated in the guidelines read:** an abstract limit for standard articles, a keyword rule, or a submission fee. **References:** Chicago author-date, 18th edition. **Open-access charge:** USD 4,185 excluding taxes (OUP charge lookup, May 2026 archive copy, read 2026-12-28), only if you choose open access after acceptance; recheck the live form.
- **AI use:** the WBER guidelines do not mention it, but [OUP's policy for its journals](https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors) applies: disclose generative-AI use at initial submission in the cover letter **and** the Acknowledgements (tool and version, how used, your checking), and update it at each revision. AI that was integral to the research method may also have to be described in the methodology section. Spelling or grammar correction and reference formatting are exempt.

## Preflight checklist

### Format & length
- [ ] One **PDF**; font **12 point**; **double spaced**; Times New Roman or similar; **one-inch margins**
- [ ] **≤40 pages total**, counting tables, figures, references, footnotes, and appendices
- [ ] Figures/tables legible at print size; notes self-contained (source, estimator, clustering, units)
- [ ] Standard errors / confidence intervals reported, not stars alone (craft advice; the guidelines have no rule on asterisks)

### Title page & front matter
- [ ] **Author names + affiliations on the title page** (single-anonymized — not blinded)
- [ ] **"Data availability" statement in the endmatter**, with a link or identifier
- [ ] Abstract present (≤150 words for a Short Paper; no stated limit otherwise); JEL codes ready
- [ ] Track chosen: full-length vs. Short Paper

### Files & policy
- [ ] Data + code package prepared (or restricted-data access path + synthetic extract documented)
- [ ] Field instruments included for own-data studies
- [ ] Cover letter names the development question, the magnitude, and "why WBER"
- [ ] Confirmed not under review elsewhere; conflicts/funding disclosed; generative-AI use disclosed in the cover letter and Acknowledgements; AI not listed as an author

## Last decisions before you press submit

- **Track:** full-length vs. short-format — confirm the paper's scope matches the track and you are not padding or amputating.
- **Cover letter:** does it open with the development question and the policy decision, state the headline magnitude, name the identification in one line, and answer "why WBER, not JDE/World Development/Research Observer"?
- **Suggested reviewers (if the portal asks):** span both the identification and policy archetypes; disclose genuine conflicts.
- **Disclosures:** funding, conflicts, and the confirmation the paper is not under review elsewhere; AI is not an author.
- **Data availability:** draft the endmatter statement now and have the package ready — public release of data and code is a condition of publication, although the guidelines do not require the deposit to exist at first submission.
- **Final read of the PDF:** exhibits legible at print size, no broken cross-references, page count confirmed ≤40.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue wber-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Anti-patterns

- Blinding the manuscript as if review were double-blind (it is single-anonymized; names go on the title page)
- Exceeding 40 pages because appendices/references were assumed not to count — they do
- Holding data you cannot release and not saying so in the cover letter
- Significance asterisks with no standard errors / confidence intervals
- Pitching the paper as aligned with World Bank policy (selection is independent)
- Padding a clean single-result paper into a full article when the short-format track fits
- A cover letter that restates the abstract and never says "why WBER"
- Leaving the data/code package unbuilt until acceptance, when release is a condition of publication

## Why papers get returned before review

WBER says the decision to send a paper to referees is made by the editors, generally within one to two weeks. It publishes no desk-reject statistics; from the scope and format rules, the avoidable causes are: a rich-country setting (out of scope), a survey better suited to the Research Observer, an over-length manuscript that ignored the 40-page cap, undisclosed data restrictions, or a blinded manuscript that mistook the review model. Clearing this preflight does not guarantee review on the merits, but failing it invites a return without review. Treat the preflight as the gate that gets your paper *to* the referees, not as the review itself.

## Worked preflight (illustrative)

A paper is "ready" at 46 pages because the authors assumed the appendix and references did not count toward the limit. The WBER preflight catches it: the 40-page cap **includes** tables, figures, references, footnotes, and appendices, so they move four secondary specification tables and a long data-construction note to a supplementary file, trimming the main PDF to 39 pages. They then notice the manuscript was blinded (author names stripped) as if for double-blind review — wrong model; WBER is single-anonymized, so they restore names and affiliations on the title page and add a "Data availability" statement with the openICPSR DOI to the endmatter. Two tables that showed only asterisks now report standard errors. Only then do they upload to ManuscriptCentral.

## Output format

```text
【Format】PDF / 12pt / double-spaced / 1in margins? [Y/N]
【Length】≤40 pages total incl. tables/figures/refs/appendices? [Y/N]
【Title page】author names + affiliations (single-anon)? [Y/N]
【DAS】endmatter "Data availability" statement with link/identifier? [Y/N]
【Abstract/JEL】JEL present; abstract ≤150 words if Short Paper? [Y/N]
【Exhibits】SE/CI reported; alt text under figures? [Y/N]
【Track】full-length / short-format chosen
【Cover letter】question + magnitude + why-WBER? [Y/N]
【Next step】submit via ScholarOne → wber-rebuttal after the decision
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official OUP / WBER URLs and volatile facts
