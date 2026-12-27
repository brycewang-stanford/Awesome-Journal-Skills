---
name: jimf-submission
description: Use when running the final pre-submission preflight for a Journal of International Money and Finance (JIMF) manuscript via Elsevier Editorial Manager — file set, abstract/Highlights/JEL, declarations (competing interest, CRediT), data statement, and house style. Final checks; it does not draft content.
---

# Submission Preflight (jimf-submission)

## When to trigger

- "Submitting tomorrow" — last check before uploading to Elsevier Editorial Manager
- Unsure which files and declarations the Elsevier submission expects
- Confirming the abstract, Highlights, keywords, JEL codes, and references are JIMF/Elsevier-compliant
- Confirming the Data Availability Statement, competing-interest declaration, and CRediT statement are ready

## Process facts (检索于 2026-06；以官网为准 — re-confirm on the live Guide for Authors)

- JIMF is an **Elsevier** journal (ISSN 0261-5606 print; 1873-0639 online; founded 1982), hosted on ScienceDirect. Submission is through **Elsevier Editorial Manager** (https://www.editorialmanager.com/jimf/, still live on 2026-12-27).
- **Submission fee: US$250 per submission**, non-refundable even after a desk rejection; the paper is considered only once it is paid (Guide for Authors via search-engine rendering, 2026-12-27；以官网为准). No society membership is needed. An open-access APC applies only if the author chooses gold OA (**USD 3,210** excluding taxes, [Elsevier APC price list](https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx), prices as of 2 December 2026；以官网为准). For a special issue, read the call for its fee terms.
- **Peer review:** JIMF follows a **single anonymized** review process (Guide for Authors, re-checked 2026-11-24 via search-engine rendering); suitable papers typically go to at least two reviewers. No blinded manuscript is needed.
- **Abstract ≤250 words**; **Highlights** (3–5 bullets, ≤85 characters each, required at submission) and **1 to 7 keywords** in English; **JEL codes** are customary for the field (F3x / E4x / G15 territory), but this pack has not confirmed that JIMF's current guide requires them (the archived 2020 guide asked for up to 6).
- **Declarations** to have ready: **Declaration of Competing Interest** and funding sources. The Guide also asks the corresponding author to acknowledge co-author contributions with **CRediT** roles, and **encourages** (does not require) a **data availability statement** and data deposit under Elsevier's Option B (search-engine rendering of the Guide, 2026-12-27).
- **Editors: 待核实 (re-checked 2026-12-27; the live board page still refuses automated reads).** The 2026-06-22 version of this pack listed Joshua Aizenman, Menzie D. Chinn, John Beirne, and Donghyun Park, but the newest readable copy of the official journal home (Internet Archive, 2025-08-25) names **K.G. Koedijk (Utrecht University) as Co-ordinating Editor**, and the editorial-board page could not be opened on 2026-11-24. Some aggregators (IDEAS-RePEc, older caches) still list James R. Lothian — that is stale. Re-verify the sitting editors on the live Elsevier board page before naming one in a cover letter.

## Preflight checklist

### Manuscript & front matter
- [ ] Title page with all affiliations and the corresponding author
- [ ] **Abstract ≤250 words**, factual, with the headline magnitude
- [ ] **Highlights** (3–5 bullets, each a finding); **keywords**; **JEL codes** present
- [ ] Figures and tables with self-contained notes; references in any one consistent style, alphabetical then chronological (the journal applies its own style at proof stage; Guide, 2026-12-27)
- [ ] Acronyms defined on first use (UIP, ERPT, GFCy, FXI, NEER)
- [ ] Online/supplementary appendix prepared and indexed (see `jimf-internet-appendix`)
- [ ] Substantive checks done first (identification, robustness, positioning) — this is the mechanics pass, not a content review
- [ ] References complete and consistent; in-text citations all resolve in the list

### Files & declarations for Editorial Manager
- [ ] Main manuscript (single-anonymized review — no blinded version needed)
- [ ] Highlights file, and any supplementary appendix file(s)
- [ ] **Declaration of Competing Interest** statement
- [ ] Funding/grant acknowledgments; **CRediT** author-contribution statement
- [ ] **Data Availability Statement** (encouraged); data/code deposit (Mendeley Data or repository link) ready where possible
- [ ] Suggested reviewers if the journal requests them; cover letter naming the international contribution
- [ ] Review model checked on the live Guide (single anonymized as of 2026-11-24)
- [ ] **US$250 submission fee** ready to pay at submission (non-refundable)
- [ ] OA choice decided; APC not confused with the submission fee

### Cover letter
- [ ] One paragraph: the international question, the design, the headline finding, and why it is JIMF (not JIE/JME/JMCB/JFE)
- [ ] Confirms the paper is not under review elsewhere and is original
- [ ] Does NOT name a specific editor from memory (verify the board first)

## Deciding on the transfer and OA questions

- **Transfers:** a manuscript moved through Elsevier's article transfer service does not pay a second submission fee (Guide, 2026-12-27). Any other paper rejected elsewhere is a fresh submission here and pays the US$250 fee.
- **Open access is a choice, not a requirement.** JIMF is a subscription journal with an optional gold-OA route at an APC of USD 3,210 excluding taxes (Elsevier price list, 2 December 2026). Do not confuse the APC with the US$250 submission fee, which every submission pays.
- **Anonymization:** JIMF uses single-anonymized review (re-checked 2026-11-24), so the author-visible manuscript with a title page is fine; re-check the live Guide in case the model changes.
- **Suggested/opposed reviewers**: if Editorial Manager requests them, suggest international-finance specialists in the paper's sub-program and avoid conflicts.

## Final-pass desk-reject screen

Before uploading, read the paper as an editor doing a 10-minute triage: Is the international contribution unmistakable on page 1? Is the abstract under 250 words with a number? Are Highlights and keywords present, with JEL codes ready in case the form asks? Is the cover letter saying why JIMF and not a sibling? Is the US$250 fee ready to pay, and the data availability statement written (encouraged, not required)? A "no" on any of these is a common, avoidable desk-reject and should be fixed before submission, not after.

## What this preflight does not do

This is a mechanics-and-compliance check, not a content review. It confirms the file set, front matter, declarations, and house style are submission-ready; it does not judge whether the identification holds (`jimf-identification`), whether the result is robust (`jimf-robustness`), or whether the contribution is staked (`jimf-literature-positioning`). Run those substantive checks first; a perfectly formatted submission with a weak design wastes a review cycle. The preflight's value is catching the avoidable rejections — missing Highlights, an over-long abstract, an unpaid submission fee, a cover letter that never says why JIMF.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jimf-skills   # from a clone of the AJS repository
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

- Uploading without Highlights or keywords — a visible Elsevier-compliance gap
- An abstract over 250 words or with undefined acronyms
- Missing the Declaration of Competing Interest, or a CRediT or data statement the submission system asks for
- A cover letter that does not say why the paper is *international money and finance* specifically
- Naming a current editor from memory when the board page is the source of truth
- Leaving the data/code package until after acceptance (the deposit is encouraged, not required, but it is easier to build now)

## Output format

```text
【Front matter】abstract ≤250w + Highlights + keywords + JEL? [Y/N]
【Declarations】competing interest + CRediT + funding + data statement? [Y/N]
【Files】manuscript with title page (no blinded version) + Highlights + appendix ready? [Y/N]
【Cover letter】states the international contribution; no editor named from memory? [Y/N]
【Review model】single-anonymized (re-checked 2026-11-24) still current? [Y/N]
【Source check】Elsevier process facts verified / 待核实 / 检索于 2026-12-27
【Next step】submit via Editorial Manager → jimf-referee-strategy for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
