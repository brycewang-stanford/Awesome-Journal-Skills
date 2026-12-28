---
name: nature-communications
description: Use when targeting Nature Communications (Nat Commun) or deciding whether a multidisciplinary open-access manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Nature Communications (nature-communications)

## Journal positioning

Nature Communications is Springer Nature's fully open-access multidisciplinary journal, publishing across the life, health, social, physical, chemical, and Earth sciences. Unlike Nature itself, it does not require cross-disciplinary significance: its own statement is that papers "represent important advances of significance to specialists within each field". The journal's positioning sits between Nature/Science (exceptional global significance) and routine specialist journals: a paper here must be an important advance for its field, explained clearly enough for scientists from other backgrounds. Transparent peer review is not optional: reviewer reports and author rebuttals are published with every research article (submissions from November 2022).

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Springer Nature / Nature Communications site.

## When to trigger

- The author names Nature Communications (or Nat Commun) as the target venue.
- A paper has been considered at Nature or a Nature portfolio journal and needs re-routing to the most natural open-access alternative.
- A solid, complete study needs a high-visibility open-access home that is not field-restrictive.
- The author needs the journal's scope boundaries, reporting requirements, and desk-reject heuristics before submitting.

## Scope & topic fit

- All natural, health, and social sciences (biology, chemistry, physics, earth/environmental science, materials, engineering, clinical/biomedical, human behaviour) provided the advance is important to specialists in its field.
- Integrative or cross-disciplinary studies that do not fit neatly into a single Nature portfolio journal's narrower remit.
- Studies completing an important line of work (definitive mechanism, large-scale validation, comprehensive dataset with biological/physical insight) rather than opening a new research direction.
- Applied advances — new materials, computational methods, biomedical technologies — where broad disciplinary relevance is clear.
- Clinical/translational studies that are an important advance for specialists in their field; mechanistic support strengthens the case.

## Method & evidence bar

- The advance must be technically sound and complete: controls, replication, and statistics adequate for publication in the relevant discipline's top specialist journal.
- A Nature-family reporting summary is required for life-science, behavioural/social, and ecology/environmental papers, covering statistics, randomization, blinding, sample sizes, and replication; equivalent rigor is expected for physical and earth sciences.
- A data availability statement is mandatory, plus a code availability statement when custom code is central; deposition in recognized community repositories is expected.
- For human-participant studies: ethics, consent, registration, and relevant reporting guidelines (CONSORT, STROBE, PRISMA) are required.
- Reviewers' comments and authors' rebuttals are published alongside every research article; reviewers may stay anonymous.
- The bar is methodological completeness, not necessarily novelty of technique: an established method applied rigorously to an important question is acceptable.

## Structure & house style

- Original research appears as Articles of any length (no Letters format), plus Registered Reports in select disciplines; Reviews, Perspectives, and Comments are commissioned. Articles have a structured Methods section in the main text, with extended protocols in Supplementary Information.
- The abstract is unreferenced, up to 200 words, and serves as both a general introduction and a brief non-technical summary of the main results and their implications.
- The main text opens with a section headed "Introduction", followed by Results, Discussion, and Methods — unlike most Nature-branded journals, where the introduction has no heading.
- The author pages do not offer Extended Data (unlike Nature itself); additional figures and tables go into Supplementary Information.
- Word and figure limits are recommended rather than enforced at first submission, which needs no particular format; the manuscript should be complete but not padded.
- Assume the review history will be public: write rebuttal letters accordingly.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.nature.com/ncomms/submit/how-to-submit and https://www.nature.com/ncomms/submit/article. nature.com returned HTTP 503 on 2026-12-27, so they were read that day as archive snapshots of 2026-11-03 and 2025-09-27.
- Verified essentials, as of those snapshots:
  - Article: main text ideally up to 5,000 words (excluding abstract, Methods, references, and legends); title up to 15 words; abstract up to 200 words; up to 10 display items (no more than 4 below 2,000 words); about 70 references.
  - A cover letter is needed; presubmission enquiries are not considered. Competing-interests and author-contributions statements are required, and custom code central to the claims must be available to editors and reviewers at submission.
  - Double-anonymized review is optional. Transparent peer review applies to all primary research submitted from 1 November 2022 (https://www.nature.com/ncomms/submit/tpr-faq, search rendering 2026-12-27). LLM use must be documented in the Methods section.
  - No submission fee or page charges; 2026 APC GBP 5,490 / USD 7,350 / EUR 6,150 (https://www.nature.com/ncomms/open-access, snapshot 2026-12-20). The acceptance date sets the price, so a paper accepted in 2027 may pay a different one; discretionary waivers must be requested at submission. Licence: CC BY or CC BY-NC-ND.
- Re-check the life-sciences reporting summary (or equivalent for other fields), data/code/materials availability and repository expectations.
- Re-check the APC for the year of acceptance, waivers, and any institutional OA agreement.
- Re-check ethics/consent/registration, competing-interests and funding disclosure, and AI-use disclosure.
- Make sure all co-authors accept that reviewer comments and rebuttals will be published.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence explaining why this result is an important advance for specialists in the field, in words a scientist from another field can follow.
- [ ] The reporting summary is complete; statistics include effect sizes, confidence intervals, and sample sizes, not bare p-values.
- [ ] Data and code are deposited or a justified exception is documented before submission.
- [ ] The advance is positioned as genuinely complete (not preliminary or a methods note) and the manuscript's scope warrants a multidisciplinary venue.
- [ ] Ethics/consent/registration documentation is ready for any human-participant or vertebrate-animal work.
- [ ] All co-authors know that the reviewer reports and rebuttals will be published with the article.

## Common desk-reject triggers

- The advance is incremental for its own field: relevance to one field is enough here, but the advance must be important to its specialists.
- The reporting summary is incomplete or missing for a life-sciences paper: policy asks for a completed one before the manuscript goes to review, so a gap here delays the paper.
- The paper is preliminary or focused on a single technique without an advance in understanding.
- Framing is too narrow or too technical; the abstract and introduction read for specialists only.
- The manuscript is really a data descriptor, or a methods paper whose method is not itself an important advance for its field (those have dedicated venues).

## Re-routing decision

- Exceptional cross-disciplinary significance → `nature` or `science`.
- The paper clears the bar of a specific Nature portfolio journal (genetics, chemistry, physics, materials, medicine) → try that venue first; a declined paper can be transferred, but it must still be an important advance for its field.
- AAAS open-access equivalent → `science-advances`.
- Multidisciplinary with a China-flagship positioning and broad scope → `national-science-review` or `the-innovation`.
- Solid but incremental within its discipline → a specialty journal in the relevant field.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Nature Communications
[Topic tags] <2–3 closest topics>
[Method/evidence] <is the advance complete and rigorous by discipline standards, and important to specialists in the field?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <word limit / reporting summary / data-code deposition / OA license / ethics / transparent peer review>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
