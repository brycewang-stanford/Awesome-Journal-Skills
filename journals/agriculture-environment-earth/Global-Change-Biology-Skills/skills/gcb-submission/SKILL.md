---
name: gcb-submission
description: Use when running the final pre-submission preflight for Global Change Biology (GCB) via Wiley's Research Exchange portal — article-type selection, word/abstract caps, scoping questions, suggested reviewers, data archiving, and the graphical abstract needed with revised or final files. Final checks; it does not draft content.
---

# Submission Preflight (gcb-submission)

The last check before pressing submit on **Wiley Research Exchange** (`https://authors.wiley.com/journal/GCB`).
GCB desk-rejects heavily, so the preflight is about removing avoidable reasons to bounce: wrong scope
framing, over-length text, weak answers to the submission questions, or no credible data-archiving plan. Verify
volatile specifics on the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata the portal expects
- Confirming the chosen article type's caps and required elements are met

## Process facts (verify volatile items on the official page)

- **Publisher:** Wiley.
- **Portal:** **Wiley Research Exchange** (`https://authors.wiley.com/journal/GCB`) for new submissions; the older
  ScholarOne address (`mc.manuscriptcentral.com/gcb`) was still given in the October 2024 guidelines.
- **Article types:** Research Articles, Technical Advances, Reviews, Mini Reviews, Opinions, Reports,
  Perspectives, and Letters; GCB Reviews are commissioned. The Opinion/Perspective split has been changing,
  so check the live list.
- **Length:** Research Articles **up to 8,000 words** and Technical Advances 4,000, counting Introduction,
  Materials and Methods, Results, Discussion, and Acknowledgements (not the abstract or references).
  Exceeding the limit needs a justification at submission.
- **Submission questions:** short answers (50 words each in the current page) on the scientific question,
  key findings, importance, fit with GCB's biological **and** global-change scope, and three recent related
  papers; editors triage on these and the abstract. A cover letter is optional.
- **Suggested reviewers:** at least five, with no conflict of interest.
- **Format:** free format at initial submission; any consistent reference style; running title under 45
  characters; line numbers and double spacing help reviewers.
- **Abstract:** **300-word limit**; **6–10 keywords or phrases**.
- **Graphical abstract:** **required with revised and accepted manuscripts**, not at initial submission.
  This pack's advice: depict the driver-to-response mechanism.
- **Data/code:** data need not be supplied at initial submission, but before files go to the publisher the
  data must be archived with a persistent identifier such as a **DOI**, with a **data availability
  statement**, a citation in Methods, and an entry in the references. "Available on request" does not meet
  this.
- **AI use:** describe any generative-AI use in detail in Methods or Acknowledgements; spelling, grammar,
  and general editing tools are outside the rule.
- **Review model:** **single anonymized**; at least two independent reviewers.
- **Fees:** no submission charge; publication is free unless you choose open access (**USD 5,020**).

## Preflight checklist

### Article type & length
- [ ] Article type chosen and its word cap met, or a justification prepared
- [ ] Abstract within 300-word limit, states aim + approach + quantified result + conclusion
- [ ] 6–10 keywords

### Required elements
- [ ] Submission questions answered (scientific question, key finding, importance, scope fit, three papers)
- [ ] At least five suggested reviewers without conflicts
- [ ] **Graphical abstract** showing driver → response mechanism planned (needed at revision/acceptance)
- [ ] **Data availability statement** naming repository + access (not "on request") drafted
- [ ] Data and code staged for a DOI deposit before files go to the publisher (see `gcb-reporting-and-data-policy`)
- [ ] Figures/tables self-contained and accessible (see `gcb-figures-and-tables`)

### Format & metadata
- [ ] Lines numbered; one consistent citation style (no journal template needed at first submission)
- [ ] Scope fit + advance stated in the question answers (see `gcb-cover-letter`)
- [ ] Author list, submitting author's ORCID, affiliations, CRediT roles, conflicts, and funding complete
- [ ] Ethics / permits / sampling compliance stated where applicable

## Last-mile failure modes at upload

These are the avoidable bounces that surface in the final hour. Catch each one here rather than in a
desk-reject letter.

| Failure mode | Where it bites | Pre-upload fix |
|--------------|----------------|----------------|
| Graphical abstract missing/non-mechanistic | Revision and final files | Supply a driver → response figure |
| Abstract over cap | Metadata field | Trim to the current limit |
| Data statement says "on request" | Hold before files go to the publisher | Name repository + DOI + access route |
| Wrong article type for the content | Editorial triage | Match type to contribution and its caps |
| Missing ORCID / conflicts / funding | Portal fields | Complete all author metadata |

## Worked micro-example (illustrative)

A meta-analysis is queued for upload. The preflight catches three things: the graphical abstract was a
forest plot (a result, not the mechanism) — replaced with a warming → biomass-response arrow; the
abstract ran an illustrative 340 words against the 300-word limit — trimmed; and the data statement read
"on request" — rewritten to name the Dryad and Zenodo DOIs with the access route. Article type is
confirmed as a Review (open category), not an unsolicited GCB Review. With those fixed, the
remaining metadata fields pass. The word count is illustrative; verify the current limits before
submitting.

## Referee/editor pushback this preflight pre-empts

- "Scope reads as regional" → confirm the question answers and abstract lead with the global-change
  mechanism.
- "Non-compliant data statement" → verify a DOI deposit is named, not request-only access.
- "Over-length" → confirm the manuscript and abstract meet the current article-type caps.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue gcb-skills   # from a clone of the AJS repository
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

- Missing (at revision) or non-mechanistic graphical abstract (site map / phylogeny)
- "Data available on request" instead of a DOI deposit
- Over-length manuscript or an abstract over the cap
- Wrong scope framing (local/conservation) that invites a desk reject
- Submitting an unsolicited "GCB Review" (use Reviews)

## Output format

```
【Article type】... (cap met? confirm current cap) [Y/N]
【Abstract】word count (300-word limit) + 6–10 keywords
【Graphical abstract】driver → response, ready for revision/acceptance? [Y/N]
【Data statement + DOI deposit】names repo, not "on request"? [Y/N]
【Submission questions + metadata】scope fit, 5 reviewers, ORCID, conflicts complete? [Y/N]
【Next】await decision → gcb-revision-and-rebuttal on revision
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — submission portal, repositories, reference/template tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official GCB URLs behind every fact in this pack
