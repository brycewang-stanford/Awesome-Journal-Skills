---
name: angewandte-chemie-international-edition
description: Use when targeting Angewandte Chemie International Edition (Angew Chem Int Ed) or deciding whether a chemistry manuscript fits this GDCh/Wiley venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Angewandte Chemie International Edition (angewandte-chemie-international-edition)

## Journal positioning

Angewandte Chemie International Edition, owned by the German Chemical Society (GDCh) and published by Wiley-VCH, is one of the two broadest and most prestigious general chemistry journals alongside JACS, and the primary European-flagship venue for chemistry. It publishes Communications (short, high-impact), Research Articles (comprehensive studies; the category once called Full Papers), Reviews, Minireviews, Scientific Perspectives, Viewpoint Articles, and Highlights across the full scope of chemistry. The novelty bar for Communications is high: the result must represent a genuine conceptual or practical advance, not merely a new example within an established class. Reviews and Minireviews both start with a Review Proposal form; for Scientific Perspectives, Viewpoint Articles, and Highlights, contact the editorial office first (the archived notice says unsolicited Perspectives and Highlights cannot be considered).

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Wiley submission portal.

## When to trigger

- The author names Angewandte Chemie, Angew Chem, or ACIE as the target venue.
- A chemistry manuscript has high novelty and broad-community relevance and the author is choosing between Angew Chem Int Ed, `journal-of-the-american-chemical-society`, and `nature-chemistry`.
- A short Communication needs evaluation against ACIE's specific novelty bar and framing conventions.
- The author needs ACIE's desk-reject risks and credible alternative-venue guidance.

## Scope & topic fit

- Synthetic chemistry: new bond-forming reactions, catalytic methodologies, total synthesis with enabling chemistry innovation.
- Physical, computational, and theoretical chemistry: new frameworks, high-level calculations with experimental validation, mechanistic elucidation.
- Inorganic and coordination chemistry: novel compound classes, unusual bonding, reactivity, and catalysis.
- Materials and nanochemistry at the molecular level: self-assembly, supramolecular architecture, functional materials with molecular insight.
- Chemical biology and medicinal chemistry when the advance is chemical in character — new probes, mechanisms, or strategies.

## Method & evidence bar

- Communications must be complete, not preliminary: the central claim must be fully supported by the experiments presented; the journal will not accept "proof of concept" without proof.
- Mechanistic claims require supporting evidence: kinetics, isotope labelling, computational modeling, or spectroscopic characterisation — not just product observation.
- Research Articles require comprehensive substrate scope, control experiments, and detailed SI with all characterisation data.
- New compounds require full spectroscopic characterisation; crystal structures are valued where obtainable.
- Computational studies must specify the level of theory, software, and benchmarking against experiment; standalone computational papers need experimental validation or direct predictive utility.

## Structure & house style

- Communications are short (typically 2,500 words) with a tight narrative: context → gap → result → significance in the first paragraph.
- Research Articles run up to 5,000 words in a conventional structure (Introduction, Results and Discussion, Conclusion) with an extensive SI.
- An abstract of at most 200 words appears before the main text; it must be accessible to the broad chemistry readership.
- A Table of Contents graphic with a text of up to 50 words is required.
- Angewandte style uses numbered references in superscript square brackets, not author-year.
- Detailed experimental procedures, full characterization data, and computational details go in the Supporting Information, not in the article itself.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official Notice to Authors: https://onlinelibrary.wiley.com/page/journal/15213773/homepage/notice-to-authors (Wiley refuses automated reads; checked 2026-12-27 through search renderings of the live version 10/26 and an archive snapshot of 2024-07-25, version 06/24).
- Verified essentials (lengths, abstract, keywords, and TOC text from the 10/26 version; the rest from the 2024 snapshot, so confirm live):
  - Length from the start of the abstract to the end of the conclusion, references excluded: Communication typically 2,500 words, Research Article up to 5,000, Review up to 12,000. Minireview: up to 5,000 words (references included, per the 2024 snapshot).
  - Abstract up to 200 words; up to five keywords, at least two from the journal's keyword list; TOC text up to 50 words (450 characters) with an image of at most 5.5 × 5.0 cm or 11.5 × 2.5 cm; short cover letter justifying publication in the journal, with suggested impartial reviewers.
  - Strict single-anonymous review; data availability statement required; ORCID required for the submitting author; conflicts of interest declared even when there are none.
  - AI-tool use described in the Methods or Acknowledgements (spelling, grammar, and general editing exempt); preprints allowed, original submitted version only.
- The older page `.../homepage/2002_guideline.html` with character-based limits still appears in searches; do not use it.
- Crystallographic data must be deposited with the CCDC/FIZ Karlsruhe service before submission (2024 snapshot).
- Hybrid journal: open access is optional and carries a charge; check the current amount on the journal's Open Access page. No GDCh member discount on that charge was found.
- Confirm funding disclosure requirements.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence articulating the conceptual or practical advance that distinguishes this from the prior literature.
- [ ] The Communication is complete (not preliminary): the central claim is fully supported by the presented experiments.
- [ ] Mechanistic assertions are backed by direct experimental or high-level computational evidence, not inferred from yield or selectivity alone.
- [ ] All new compounds are fully characterised with spectral data in SI; crystal structures deposited if reported.
- [ ] The first paragraph positions the work against recent ACIE/JACS literature without assuming sub-field specialist knowledge.

## Common desk-reject triggers

- A Communication presenting a new substrate scope or a new example within an established methodology without a fresh conceptual element.
- Mechanistic claims supported only by product distribution or yield data, without kinetic, labelling, or spectroscopic evidence.
- Insufficient characterisation data: missing NMR spectra, HRMS, or crystal structure data for key new compounds.
- A Research Article that is essentially an incremental extension of a prior JACS/ACIE Communication without the comprehensive mechanistic depth that justifies the longer format.
- Abstract and introduction pitched at specialists; the broad chemistry reader cannot determine the significance from the first paragraph.

## Re-routing decision

- ACS-community focus, or where a broader organic/inorganic/biochemistry community is the primary audience → `journal-of-the-american-chemical-society`.
- Conceptual advance for the broadest possible chemistry readership requiring a narrative essay framing → `nature-chemistry`.
- Catalysis mechanism of primary significance across sub-fields → `nature-catalysis`.
- Invited comprehensive review of a mature field → `chemical-reviews` (ACS) or `chemical-society-reviews` (RSC).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Angewandte Chemie International Edition
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the result clear the ACIE novelty bar with mechanistic completeness?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type Communication/Research Article / length / graphical abstract / CCDC / APC / disclosure>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
