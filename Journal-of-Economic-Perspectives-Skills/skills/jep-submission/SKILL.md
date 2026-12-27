---
name: jep-submission
description: Use when running the final pre-submission preflight for a Journal of Economic Perspectives (JEP) proposal or manuscript — email-based submission, the accessibility bar, the per-author AEA disclosure statement, the AI-use description, and open-access status. Final checks; it does not draft content.
---

# Submission Preflight (jep-submission)

## When to trigger

- "Sending the proposal/manuscript tomorrow" — last check before emailing the editors
- Unsure what JEP expects in a proposal vs. a manuscript and how to send it
- Confirming the accessibility bar, front matter, and AEA disclosure are met
- Verifying the piece reads as JEP (synthesis) and not as research or JEL

## Process facts (检索于 2026-12-27；以官网为准)

- JEP is the **American Economic Association's** open-access, non-technical synthesis journal (founded 1987; print ISSN 0895-3309, online ISSN 1944-7965; four issues/year), **freely available** at no charge.
- **Largely invited / commissioned.** Submit a **2–5 page proposal** (preferred over a finished manuscript); about **10–15%** of published articles originate as unsolicited proposals. With few exceptions, authors have a PhD in economics or a closely related field.
- **What JEP is not:** it does **not publish literature reviews** or book reviews. Each article should **argue for the author's point of view** and set out where it departs from other views.
- **Submission method:** send the proposal (or paper) as a **Word or PDF email attachment to jep@aeapubs.org** — re-confirm the address on the official submissions page. The JEP pages name no online submission system; review is **editor-driven**.
- **Accessibility bar:** readable by **90 percent or more of the AEA membership**; "scholarly without relying too heavily on mathematical notation"; explain via economic intuition. A derivation is sometimes acceptable but usually belongs in an appendix.
- **AEA policies apply:** disclosure policy (interested-party financial support summing to ≥ US$10,000 over three years; funding sources stated); each author supplies a disclosure statement even with nothing to disclose, including IRB status. **AI cannot be an author, and any AI use in preparing the manuscript, drafting or editing included, must be briefly described at submission.** Data and code for empirical/simulation/experimental content are due **prior to acceptance**, in a trusted repository such as the AEA's.
- **House style:** JEP publishes no style guide, abstract limit, article length, or JEL-code rule; the editors settle these with invited authors. Write for **clarity**.

## Preflight checklist

### Is it JEP-shaped?
- [ ] A **synthesis for a broad audience**, not a new research result (else: research journal)
- [ ] It argues a **point of view**; it is not a literature review (JEP does not publish those)
- [ ] Not the long technical **survey of record** (else: JEL)
- [ ] Opposing views set out fairly and the evidence weighed; not an op-ed
- [ ] Readable by ~90% of AEA members; any math kept to an appendix or cut

### Proposal vs. manuscript
- [ ] If approaching cold: a **2–5 page proposal** (not a full manuscript) is what to send
- [ ] If invited: the draft matches the **agreed scope/angle/length** (see `jep-editor-strategy`)
- [ ] Sent as **Word or PDF** by email to **jep@aeapubs.org** (re-confirmed)

### Front matter & accessibility
- [ ] Plain-language, hook-forward **abstract** (no machinery); **JEL codes** and keywords only if the editors ask for them
- [ ] First page conveys question + stakes + rough answer
- [ ] Exhibits self-explanatory; no significance asterisks or coefficient tables (`jep-exhibits-for-general-readers`)

### Declarations (AEA)
- [ ] **Disclosure statement** (interested-party ≥ US$10,000 / 3 yrs; funding sources or "none")
- [ ] **AI not listed as an author**; any AI use, language editing included, described in the submission email
- [ ] If any empirical/simulation/experimental content: aware **data and code** are required prior to acceptance (AEA Data and Code Repository)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jep-skills   # from a clone of the AJS repository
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

- Emailing a **full unsolicited manuscript** when JEP wants a 2–5 page proposal
- Sending a draft that still reads as a research paper or a JEL survey
- Pitching a literature review, which JEP says it does not publish
- Using an AI tool to draft or edit and not saying so in the submission
- Equations, proofs, or significance asterisks left in the body
- Treating the open-access status as if there were an author-paid APC at submission
- Missing the AEA disclosure statement or listing AI as an author

## Output format

```
【JEP-shaped】synthesis (not research / not JEL / not op-ed)? [Y/N]
【Proposal vs. manuscript】2–5pp proposal (cold) or invited draft on-scope? [Y/N]
【Accessibility】readable by ~90% AEA; no body math/asterisks? [Y/N]
【Front matter】plain abstract? [Y/N]
【Declarations】AEA disclosure per author + AI use described (+ data/code if empirical)? [Y/N]
【Send】Word/PDF email to jep@aeapubs.org (re-confirmed)? [Y/N]
【Next step】await editor response → jep-revision when the letter arrives
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — 8-section pre-submission self-check
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official AEA/JEP URLs behind every fact
