---
name: soctheory-submission
description: Use when running the final pre-submission preflight for a Sociological Theory (ST) manuscript — Manuscript Central portal, ASA format and length cap, abstract, masking for double-anonymous review, ASA-style references, fee, ethics/originality, and required files. The guidelines ask for no data-availability statement or replication package.
---

# Pre-Submission Preflight (soctheory-submission)

> ST is theory-focused, and its guidelines ask for no dataset, code, or replication package. The
> preflight centers on the *theory paper's* format, masking, ASA style, and ethics — not on
> empirical materials. Data, if present at all, is illustrative.

## Journal facts (verified; volatile items flagged)

- **Publisher / owner**: SAGE for the American Sociological Association (ASA); ST is the ASA's dedicated theory journal. Founded **1983**; published **quarterly (March / June / September / December)**.
- **Review**: **double-anonymous** (author and reviewer identities masked). ASA requires masking and treats simultaneous submission elsewhere as unethical.
- **Acceptance rate** is published: **9.6%** on the SAGE journal home (average review time 12.3 weeks; snapshot 2026-10-17), and about 9.5% for 2025 in the editors' ASA annual report, which also says roughly 52% of new submissions were desk-rejected, among other reasons because a paper was "primarily empirical in aims and goals". The **number of reviewers per manuscript** is not stated in the guidelines, on ASA's pages, or in the editors' 2025 report (read 2026-12-27); say so if asked.
- **Processing fee**: **$25 non-refundable** on new manuscripts, waived for ASA student members (Source 1); the ASA submission page adds that R&Rs are not charged (Source 4). The guidelines and ASA's page state no ASA-membership requirement to submit (read 2026-12-27): the fee covers "all new manuscripts" unless authored by ASA student members, so *student membership* only triggers the waiver.

## When to trigger

- "I'm about to submit to Sociological Theory"
- Final check before clicking submit in Manuscript Central
- Unsure which files the portal expects for a theory paper

## Pre-submission checklist

### Scope & fit
- [ ] The paper makes a **conceptual contribution** (new theory / re-read tradition / metatheory / formal construction / synthesis), not an empirical study
- [ ] It intervenes in a specific theoretical conversation and makes an explicit move
- [ ] There is **no hypothesis test, no estimation, no results section**; any data is illustrative
- [ ] Fit confirmed against the current ST aims & scope (verify on the official page)

### Format (verify exact current requirements on the SAGE/ST author page)
- [ ] Standard 12-pt font, double-spaced, 1.5-inch margins all around; submitted as a **Microsoft Word** document (papers usually run around 40 manuscript pages)
- [ ] **Within the length cap: max 14,500 words inclusive of footnotes, references, tables, figures, and appendices** (检索于 2026-12-27；以官网为准)
- [ ] Title page separate from the anonymized manuscript body
- [ ] Abstract of **fewer than 150 words**, on its own page headed by the title, with no author identification
- [ ] References, footnotes, tables, and figures in separate sections after the text; tables one per sheet with a "Table 2 about here" note in the text; figures captioned, with a "Fig. 1 about here" note
- [ ] Figures are conceptual (mechanism diagrams / typologies / process models), never data plots (the ST guidelines state no resolution or file type, read 2026-12-28)
- [ ] Propositions numbered consistently and matched to any figure

### Masking for double-anonymous review
- [ ] No author-identifying content in the manuscript body
  - Identifying references removed, "including references to their own past publications" (ST's wording); never "in our earlier paper"
  - Acknowledgments, credits, and grant numbers go in the asterisked title footnote on the **title page**, not in the body
- [ ] Document file properties scrubbed of author name/affiliation
- [ ] File names contain no author or institution name

### References & citations
- [ ] **ASA Style Guide** author–date in-text citations; full reference list (7th edition, June 2022)
- [ ] Every in-text citation appears in the reference list and vice versa
- [ ] The recent, live conversation in the target tradition is cited, not only the classics
- [ ] Every attributed paper's venue is verified (no ST/ASR/AJS misattribution — see exemplars library)
- [ ] All references are real and accurately represented (no fabricated or mis-cited sources)

### Ethics & originality (ASA Code of Ethics)
- [ ] Manuscript is original, unpublished, and **not under review at another journal** (the ASA treats simultaneous submission as unethical)
- [ ] Authorship reflects genuine intellectual contribution; order agreed by all authors
- [ ] Any prior conference/working-paper version disclosed as required (ASA lets you share the submitted version anywhere at any time)
- [ ] Substantive generative-AI use (literature synthesis, translation, figures, and the like) disclosed on the title page and in the manuscript, per SAGE's publisher-wide policy; spelling, basic grammar, and formatting help normally need no disclosure (检索于 2026-12-27；以官网为准)
- [ ] Similarity check run; self-overlap disclosed
- [ ] Corresponding author's ORCID iD ready (ST collects it during online submission)

### Portal files (Manuscript Central / SAGE Track)
- [ ] Anonymized main manuscript (body + figures + references), required format
- [ ] Separate title page with author info and corresponding author
- [ ] Abstract entered in the system
- [ ] **Manuscript processing fee** paid: ST charges a **$25 non-refundable processing fee, waived for ASA student members**, via SAGE Track (Source 1)
- [ ] Related interests declared on the title page ([SAGE publisher-wide policy](https://www.sagepub.com/journals/publication-ethics-policies/declaration-of-conflicting-interests), read 2026-12-27; the ST guidelines do not mention it), plus any forms the system requires

## Desk-reject triggers to preempt

The editors name three reasons in their 2025 report: poor fit, an extremely low chance of surviving the first
round of review, and papers "primarily empirical in aims and goals." Item 1 is theirs; the rest is this pack's list.

1. **It's an empirical study** (tests a hypothesis, reports estimates) — route to ASR/AJS.
2. **A literature review** with no original theoretical move — route to ARS.
3. **An application** that does not change the theory it applies.
4. **Conceptual relabeling** presented as new theory.
5. **No engaged tradition** — freestanding speculation.
6. **Out of scope / masking / length / format failures.**

## Manuscript Central operation notes

- ST submits through **`mc.manuscriptcentral.com/soct`** (SAGE's web-based system; confirm the
  current URL on the ST author page).
- Enter author metadata only in the system, never in the anonymized manuscript.
- Choose the article type that matches the paper from the options the system offers.
- Pay the processing fee at submission (waived for ASA student members).
- Keep within the file-size and file-type limits the portal states.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue sociological-theory-skills   # from a clone of the AJS repository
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

- Submitting a paper that is really an empirical study or a literature review
- Author identity leaking through "our prior study," acknowledgments, or file properties
- Reference list missing the recent conversation reviewers belong to
- A sibling-journal paper cited as if it were ST (canon error)
- Figures that are data plots (they signal an empirical paper) or undefined boxes-and-arrows
- Submitting while the paper is under review elsewhere (ASA: unethical)

## Output format

```
【Scope】conceptual contribution, no test: yes / fix
【Format】length ≤ 14,500 incl. all / abstract < 150 words / Word file / figures conceptual: pass / fix
【Masking】body + properties + filenames clean: yes / fix
【References】ASA style; recent conversation cited; venues verified; all real: yes / fix
【Ethics】original, not under review elsewhere, authorship correct, ORCID: yes / fix
【Portal】anonymized MS + title page + abstract + fee paid + forms: complete / missing [...]
【Next step】await decision → soctheory-review-process; R&R → soctheory-rebuttal
```

## Related resources

- [`templates/checklist.md`](templates/checklist.md) — 8-section pre-submission self-check (scope / format / masking / abstract / theory / figures / references / ethics & portal)
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — Theory-building tools (citation mapping, reference managers, conceptual-diagram software, argument-logic aids)
