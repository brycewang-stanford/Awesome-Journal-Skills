---
name: respol-submission
description: Use when running the final pre-submission preflight for Research Policy (RP) via Elsevier's online submission system — article-type choice, length/abstract limits, double-blind anonymization, data & code statement, and the out-of-scope desk-screen. Final checks; it does not draft content.
---

# Submission Preflight (respol-submission)

## When to trigger

- "Submitting tomorrow" — last check before uploading to the Elsevier submission system
- Choosing between a full article and a Research Note, and what each requires
- Confirming length, abstract, anonymization, and declaration rules are RP-compliant
- Making sure the paper will not trip the out-of-scope desk screen

## Process facts (source map refreshed 2026-12-28；以官网为准)

- RP is **Elsevier's** flagship innovation-studies journal (Print ISSN 0048-7333); manuscripts go through the **Elsevier online submission system** (Editorial Manager), which assembles a single PDF for review; editable source files (Word/LaTeX) are required at acceptance for typesetting.
- **Review model: double-blind** — upload author names and affiliations on a separate title page; the manuscript must be anonymized; author identities are concealed from referees and vice versa (re-verified 2026-11-24).
- **Article types & length:** full articles ~**8,000–10,000 words** including footnotes, references, and text in tables; **Research Notes** ~**3,000–5,000 words** (not a faster, lighter article — a Note requires a cover letter explaining its rationale, contribution, and why the Note format) (re-verified 2026-11-24).
- **Scope desk-screen:** a paper whose literature is "almost entirely economics or management journals" is likely desk-rejected as out of scope; the cover letter and references must show innovation-studies (SPRU-tradition) grounding (RP FAQ, search rendering 2026-12-28；以官网为准).
- **Data & code:** state data availability during submission; a reason is required if the data cannot be accessed or posted, and the statement appears with the published article. The guide counts software and code as research data but prescribes no fixed wording (guide for authors, 2024-02 archive capture read 2026-12-28; submission-form rule re-verified 2026-11-24).
- **Editorial routing:** RP runs a **distributed editorial team (no single Editor-in-Chief)**; **Maria Savona** (SPRU / Luiss) is the **Coordinating Editor** (re-verified 2026-12-28 on her University of Sussex profile). **You choose the handling editor at submission**: pick the RP Editor whose expertise is closest to the paper, but nobody who, in the last five years, was at the same institution as you or a co-author, worked with any of you, or had another professional or personal relationship with any of you; raise doubtful cases in the cover letter, because an undeclared conflict leads to rejection (RP FAQ, 2026-12-28). Name the *innovation-studies area* in the cover letter.
- **Fees:** publishing via the **subscription route carries no APC and no submission fee**; the optional gold **open-access APC is USD 4,500 excluding taxes** on the journal home (re-verified 2026-11-24; Elsevier shows a personalized APC by country/affiliation, so confirm the exact figure live). There is no society-style per-submission fee.
- **Front matter (re-verified 2026-11-24):** abstract ≤ **250 words**; **1 to 7 keywords**; **highlights required at submission** (3 to 5 bullets, ≤ 85 characters each, separate editable file); a generative-AI declaration section if AI was used. Whether JEL codes are still requested is 待核实 (the 2024 guide asked for up to 6; no current page read on 2026-12-28 mentions them).

## Preflight checklist

### Scope & article type
- [ ] References and cover letter visibly anchor the paper in innovation studies (not econ/management-only)
- [ ] Article type chosen deliberately: full article vs. Research Note (with the Note rationale cover letter if applicable)
- [ ] The cover letter names the innovation-studies contribution and the reason for the chosen handling editor

### Format & anonymization
- [ ] Length within the article-type limit (full up to 8–10k incl. notes/refs/tables; Note ~3–5k)
- [ ] Manuscript fully **anonymized** for double-blind review (no author names, acknowledgements, or identifying file metadata); own published work stays cited, worded neutrally as "Author (date)"
- [ ] Abstract ≤ 250 words; 1–7 keywords (JEL if the form requests them — 待核实); highlights file (3–5 bullets, ≤ 85 characters) uploaded
- [ ] Tables and figures legible, numbered, with self-contained notes; references in one consistent style (2024 guide: any style is accepted at submission)
- [ ] Editable source files (Word/LaTeX) ready for the acceptance stage

### Declarations
- [ ] Data (and code) availability statement included and consistent with the analysis
- [ ] Funding, competing-interest, and authorship statements prepared per Elsevier policy
- [ ] Confirmed the paper is not under review elsewhere; AI not listed as an author

## Full article vs. Research Note (decide before you format)

| | Full article | Research Note |
|---|---|---|
| Length | up to 8,000–10,000 words incl. notes/refs/tables | ~3,000–5,000 words |
| Best for | a developed mechanism + full evidence and robustness | a focused, complete contribution (a finding, a measurement, a replication-with-twist) |
| Cover letter | states the innovation-studies contribution | **must additionally justify the Note format** — RP stresses a Note is *not* a faster/lighter article |
| Common mistake | padding a Note-sized idea into a thin full article | submitting an underdeveloped full article as a "Note" to dodge rigor |

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue research-policy-skills   # from a clone of the AJS repository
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

- Submitting a paper whose lit base is "all econ/management" — the canonical out-of-scope desk reject
- Treating a Research Note as a quick, lighter article (it needs its own justifying cover letter)
- Leaving author-identifying traces in a double-blind submission (acknowledgements, file metadata, "as we showed in [own work]")
- Omitting or mismatching the data/code availability statement
- Asserting an exact word/abstract limit or fee as fixed when it is volatile — mark 待核实 and check live

## Output format

```text
【Journal】Research Policy
【Skill】respol-submission
【Scope】lit base + cover letter anchored in innovation studies? [Y/N]
【Article type】full / Research Note (+ Note rationale letter if Note)
【Length & abstract】within limits (or 待核实)? [Y/N]
【Anonymization】double-blind clean (text + metadata)? [Y/N]
【Data/code statement】included and consistent? [Y/N]
【Declarations】funding / competing interest / authorship ready? [Y/N]
【Next step】submit via Elsevier system → respol-review-process for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
