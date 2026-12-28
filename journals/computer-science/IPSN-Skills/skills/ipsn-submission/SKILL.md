---
name: ipsn-submission
description: Use when auditing an IPSN-lineage submission for HotCRP readiness, covering the IP-style vs SPOTS-style framing, the ACM two-column template and the 12-page budget, the double-blind sweep for hardware/deployment papers, dataset/artifact links, and desk-reject triage — routed to the current successor (SenSys) call because IPSN no longer runs standalone.
---

# IPSN Submission

Run this audit before uploading. IPSN merged into **SenSys (Embedded AI and Sensing Systems)** from
2025-2026, so the rules that bind you are the SenSys rules. The numbers below are the SenSys 2027 call,
with IPSN 2024 for comparison, both re-read on 2026-12-27 (see `resources/official-source-map.md`).
Both SenSys 2027 deadlines have passed and no SenSys 2028 call is published, so reopen the live call
first. Both venues are **double-blind**, use the **ACM** template, and submit through **HotCRP**.

## Settle the framing before the PDF

IPSN once had two tracks. The 2015 call was the last to name them, IPSN 2024 had none, and the SenSys
2027 call has none. Use them as a framing test, not as a form field:

- **IP style** (Information Processing): algorithms, estimation, signal processing, inference,
  learning, localization. Reviewed by method reviewers who check soundness, baselines, and whether
  the information-processing claim holds.
- **SPOTS style** (Sensor Platforms, Tools and Design Methods): hardware, embedded software, tools,
  measurement, deployments. Reviewed for reusability, measured design trade-offs, and real-system
  evidence.

In SenSys 2027 your topic choices steer the reviewer pool instead. The one separate category is
Visions, Experiences, Tools, Datasets, and Benchmarks, which can be a full or a short paper.

## Format and page budget

- **ACM `acmart.cls`, `sigconf` preferred**, unmodified, two-column, **9 pt** (SenSys 2027; IPSN 2024 was the same). This is a compact
  two-column budget — not FSE's generous single-column journal budget; do not carry that habit over.
- **Page budget (verify per cycle):** SenSys 2027 allows **≤12 pages** (full) or **≤6** (short, only in
  the category above), with **references and optional appendices unlimited and outside the cap**. IPSN
  2024 counted references inside its 12 pages; that no longer applies. Reviewers need not read
  appendices, so everything needed to judge the paper lives inside the budget.
- Margins, font, and column layout are fixed by the template; editorial compression, not template
  tampering, recovers space.

## Double-blind sweep (hardware papers leak in unusual places)

IPSN is **double-blind**. Sensor-systems papers leak identity through hardware and deployment
artifacts more than software papers do:

```bash
# Mechanical pass on the submission PDF and any anonymized artifact archive
pdfinfo paper.pdf | grep -Ei 'author|creator|producer'
pdftotext paper.pdf - | grep -nEi 'github\.com/[a-z0-9-]+|gitlab|zenodo\.org/record|doi\.org|acknowledg|grant|university|@[a-z0-9.]+\.edu' | head
unzip -l artifact.zip | grep -Ei '\.git/|\.DS_Store|/home/|/Users/|firmware.*owner' | head
```

The IPSN-specific leaks to hunt by eye:

- **Board photos and PCB silkscreen** showing a lab logo, university name, or a distinctive bench.
- **Oscilloscope / logic-analyzer screenshots** with a captured hostname or lab watermark.
- **Testbed and building names** ("our 4th-floor CS testbed", a named bridge or campus) that
  identify the institution.
- **Firmware repo owners, dataset DOIs, and IEEE DataPort links** that resolve to an author.
- **Deployment site coordinates or photos** that pinpoint an author's city or institution.

Re-host datasets and firmware behind an anonymizing archive before upload, and blur or crop
identifying hardware imagery.

## Dataset and artifact at submission

- Provide an **anonymized** dataset/firmware link or archive, and state what will be released after
  acceptance. The SenSys 2027 call sets no penalty for a missing release story, but in a
  community with this artifact culture reviewers tend to notice it.
- Log **energy/latency measurement conditions** and **ground truth** now; these cannot be
  reconstructed at review time.

## Desk-risk triage

| Finding at audit time | Severity | Real fix |
|---|---|---|
| Main text over the page budget | Desk-reject-grade | Cut or move to the artifact; references and appendices are already outside the cap |
| Template altered (margins, shrunk font, single-column) | Format violation: the SenSys 2025 call refused review for it; the 2027 call names no penalty | Recompile clean on the ACM template, recover space editorially |
| Identity leak in PDF, board photo, testbed name, or dataset link | Anonymity violation (desk-reject risk) | Re-anonymize imagery and re-host artifacts; scrub PDF metadata |
| Topics that do not match the contribution (platform paper tagged as an estimator, or the reverse) | Reviewer mismatch | Fix the topic choices before the deadline |
| Short paper outside the visions/experiences/tools/datasets/benchmarks category | Wrong paper type | Submit as a full paper |
| Human-participant study without an ethical statement | Missing required statement | Add it in generic wording, no institution named |
| No dataset/firmware release story | Reviewer concern, not a stated rule | Add an anonymized package + a release statement |
| Same work under review elsewhere | Dual-submission exposure | Withdraw one venue; verify the current concurrent-submission wording |

## Final-week order of operations

1. Confirm the **live successor (SenSys) call** and which of its two deadlines you target.
2. Freeze the body early; measurements and figures can be re-plotted, the argument cannot.
3. Register title/abstract/authors/conflicts and topics before the abstract cutoff (one week before
   the paper deadline in SenSys 2027).
4. Build the anonymized dataset/firmware package and place its link and release statement in the paper.
5. Run the mechanical anonymity checks on the *final* PDF and archive, plus an eyes-on pass over
   every board photo, scope screenshot, and testbed name.
6. Fill every HotCRP field — topic tags matching your contribution, conflicts for every coauthor's
   institution and recent collaborators — a day early.
7. Re-download the uploaded PDF and read it cold.

## Reverify each cycle

- That the venue is the current SenSys edition at CPS-IoT Week (IPSN does not run standalone).
- The paper categories, the page budget, and the ACM template revision.
- Dual-submission wording and artifact timing — cycle-volatile. SenSys 2027 has no rebuttal stage in
  its timeline, and follows the ACM authorship policy on AI: describe AI used in the research in the
  methods section.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue ipsn-skills   # from a clone of the AJS repository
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

## Output format

```text
[IPSN/SenSys submission status] ready / blocked / needs work
[Framing] IP-style / SPOTS-style + SenSys paper category; topics match the primary novelty? yes/no
[Format] pages used, ACM template compliance (two-column 9 pt)
[Anonymity] clean / leaks: <PDF metadata | board photo | testbed name | dataset link>
[Dataset/artifact] anonymized link present? release statement present?
[Fix queue] <ordered, with owners and dates before the AoE cutoff>
```
