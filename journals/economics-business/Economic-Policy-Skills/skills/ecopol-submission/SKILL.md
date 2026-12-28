---
name: ecopol-submission
description: Use when running the final preflight for an Economic Policy (EP) manuscript — the commissioning route, the conference-ready draft, and the camera-ready version (not an open submission portal). Final checks; it does not draft content.
---

# Submission / Commissioning Preflight (ecopol-submission)

## When to trigger

- You have a commissioning invitation and need a conference-ready draft checked
- You are pitching the Managing Editor to be commissioned and want the proposal tight
- The paper has been through the panel and you are preparing the camera-ready version
- A coauthor assumes there is an open submission portal and you need to correct the route
- Final format/style check before the file goes to the journal

## EP has no open portal — it is commissioned

The single most important preflight fact: since the 2025 relaunch as *Economic Policy: Papers on European and Global Issues*, EP is **online-only and commissioned** — "all articles are invited by the Managing Editor"; **EP does not accept unsolicited submissions** (verified 2026-12-27；以官网为准). The current **Managing Editor is Şebnem Kalemli-Özcan (Brown University)**, with Co-Chairs Clemens Fuest, Moritz Schularick and Charles Wyplosz (verified 2026-12-27 — re-confirm on the live editorial-board page before pitching). There is no Manuscript-Central-style portal where you upload a cold submission. No official page describes a pitching procedure either; editorial enquiries go to ep.pegi@economic-policy.org. The realistic "submission" paths are:

1. **Get commissioned.** Show strong related work, pitch the Managing Editor on a timely policy question, and be visible in the CEPR / CESifo / Sciences Po policy networks. The proposal must read as a Panel-worthy, timely policy question (see `ecopol-topic-selection`).
2. **Deliver a conference-ready draft.** The first draft is typically due 8–12 weeks after the invitation. Commissioned papers are **embargoed until the conference**: do not circulate or post a working draft before then ([author FAQ](https://economic-policy.org/author-faq/), read 2026-12-28). The paper is presented at a biannual conference and discussed by two invited discussants.
3. **Produce the camera-ready.** After the panel, the final version is published with the discussants' comments within six months of presentation, after the journal has fact-checked and replicated the results (检索于 2026-12-27；以官网为准).

Authors receive a **journal template and style guidance at the time of commissioning**; files are submitted in **editable format (Microsoft Word or LaTeX)**, with author affiliations in the file (review is **not** anonymized) (检索于 2026-12-27；以官网为准). The public guidelines state **no word or abstract limit**. They still link a May 2005 style sheet that expects a final paper of roughly 35 journal pages at about 460 words per page "unless otherwise specified"; it predates the relaunch, so treat it as background and follow the template you are given.

Declarations the guidelines do state: every author discloses potential **conflicts of interest at submission** (including any role on the journal); **funding sources are named in the manuscript**; any **use of AI** is disclosed both in the cover letter and in the Methods or Acknowledgements section; and the cover letter lists related preprints and papers, with copies and an explanation of how this one differs.

## Preflight by stage

### Stage 1 — Commissioning pitch
- [ ] Headline policy sentence is timely, important, and Panel-worthy (`ecopol-topic-selection` passed)
- [ ] Related work visible; a clear hook for the Managing Editor's thematic priorities
- [ ] European or global policy relevance is explicit

### Stage 2 — Conference-ready draft
- [ ] Main text accessible to a policy reader; technical machinery in the appendix (`ecopol-writing-style`)
- [ ] Identification and robustness done; top discussant objections pre-empted (`ecopol-referee-strategy`)
- [ ] Headline exhibits in policy units, CIs shown, no asterisk-driven headline (`ecopol-tables-figures`)
- [ ] Data + code package ready for a provenance challenge (`ecopol-replication-package`)
- [ ] File in editable format (Word/LaTeX); affiliations as they should appear; alt text under each figure legend
- [ ] Conflicts of interest disclosed at the point of submission
- [ ] No working draft circulated or posted before the conference (embargo)

### Stage 3 — Camera-ready (post-panel)
- [ ] All discussant points addressed (fixed or rebutted in text) — they publish alongside you
- [ ] Journal template applied; style guidance followed
- [ ] Every figure has an "Alt text:" line directly under its legend in the main manuscript file
- [ ] Data, programs and full source list submitted — the journal replicates before publication and may refuse a paper that withholds them without good reason
- [ ] COI disclosed; funding named in the manuscript; AI use disclosed in cover letter **and** Methods/Acknowledgements

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue economic-policy-skills   # from a clone of the AJS repository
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

- Looking for an open submission portal and concluding the journal is closed — the route is commissioning (检索于 2026-12-27；以官网为准)
- Pitching a topic that is academically novel but not timely or policy-decision-relevant
- Submitting a PDF-only manuscript when editable Word/LaTeX is required
- Treating discussant comments as optional — they are published next to your paper
- Inventing word limits or fees — the public guidelines state neither; use the commissioning template

## Output format

```text
【Journal】Economic Policy (EP)
【Skill】ecopol-submission
【Route】commissioned — no open portal (检索于 2026-12-27)
【Stage】pitch / conference-ready / camera-ready
【Format】editable Word or LaTeX; affiliations set? [Y/N]
【Accessible main text + technical appendix】[Y/N]
【Discussant points addressed (if post-panel)】[Y/N]
【Data/code for verification ready】[Y/N]
【Limits】no public word/abstract limit — check commissioning template
【Next step】deliver to Managing Editor → ecopol-rebuttal after the panel
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
