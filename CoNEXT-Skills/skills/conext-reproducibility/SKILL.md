---
name: conext-reproducibility
description: Use when building the reproducibility story for an ACM CoNEXT paper — pinned traces and configs, a runnable artifact, an honest data-availability posture, and the Artifact Appendix the CoNEXT artifact evaluation committee needs — remembering that the ACM badge opt-in is due before the submission deadline.
---

# CoNEXT Reproducibility

Build the reproducible-networking story alongside the experiments, not after acceptance. CoNEXT runs
a dedicated **reproducibility committee** that awards **optional ACM badges**, and the single most
missed rule is that **badge eligibility requires opting in before the paper submission deadline** —
you cannot bolt it on later. Even for authors who skip badging, a reproducible artifact strengthens
a double-anonymous, one-shot-revision review.

## The timing trap (read this first)

```text
[Before the submission deadline]  OPT IN for ACM badging (required for eligibility)
[At submission]                   artifact SUMMARY in the appendix (required if you plan any
                                  release); no link that can identify you
[AE window after acceptance]      submit to the artifact evaluation committee by its deadline
                                  (CoNEXT 2027 dates not yet posted, checked 2026-12-27)
[Camera-ready]                    promised releases are checked for availability; badge pointers and
                                  description must be in the final paper (conext-artifact-evaluation)
```

Miss the opt-in and the strongest artifact in the world cannot earn a badge this cycle.

## What "reproducible" means for a networking paper

Networking reproducibility is harder than "here is the code," because the result depends on an
environment:

- **Traces:** the exact captures, with vantage points, dates, and anonymization documented, plus the
  extraction scripts that turn raw captures into the paper's inputs.
- **Configs:** the exact parameters, topology, and settings used for each figure — not a
  representative example.
- **Environment:** hardware models, firmware, kernel/OS versions, link rates, and buffer depths for
  a testbed; container/VM images where feasible.
- **Pipeline:** a scripted path from raw data/trace to each table and figure, so the numbers
  regenerate rather than being hand-copied.

## Pin provenance at collection time

You cannot reconstruct provenance after the campaign ends:

- Record capture vantage points, timestamps, and anonymization method **as you collect**.
- Snapshot configs and firmware/OS versions **at run time**; a later "we think it was v2.1" is not
  reproducible.
- For ML-for-networking, pin model identifiers and dates and **cache raw model outputs** — a package
  that needs live API calls re-samples rather than reproduces.

## Honest data-availability posture

- If you can release traces/code, do — with a DOI-issuing archive (Zenodo/figshare/Software
  Heritage) and an open license.
- If operator agreements or privacy limits block release, **say so and why**, and release what you
  can (aggregate data, synthetic traces, the analysis pipeline). "Available upon request" reads as a
  scored weakness, not a neutral placeholder.
- Keep the availability statement **honest and matched** to what the artifact actually contains — a
  reviewer or the committee will check.

## Anonymity of the artifact (double-anonymous review)

- The call forbids references to external repositories or technical reports that can identify you, and
  encourages simply stating that code will be released. If you do link an artifact, put it behind an
  **anonymizing service** first; scrub commit metadata,
  internal hostnames, and owner-identifying paths.
- Topology diagrams and configs can leak an operator or institution — sanitize AS numbers, hostnames,
  and IP ranges you own.
- The reproducibility material referenced at review time must not de-anonymize you.

## The artifact description

The same content serves the submission-time appendix summary and, after acceptance, the Artifact
Appendix for the evaluation committee (CoNEXT 2026 used the standard `ae.tex` template). It should let
an evaluator start quickly:

- What the artifact contains (code, traces, configs, testbed scripts) and pointers to each.
- The hardware/software the evaluator needs, and any hardware you must provide access to (some
  networking artifacts need specific switches/NICs — flag this early).
- A short "getting started" path and the claims the artifact supports.

## Pre-submission reproducibility audit

```text
[Opt-in]        badge opt-in done BEFORE the submission deadline? (if badging) yes/no
[Traces]        captures + vantage points + dates + extraction scripts present? yes/no
[Configs]       exact per-figure configs and topology recorded? yes/no
[Environment]   hardware/firmware/OS versions pinned; image where feasible? yes/no
[Pipeline]      raw -> figure regenerates by script? yes/no
[Availability]  honest statement; DOI archive or a documented reason not to release? yes/no
[Anonymity]     artifact re-hosted anonymously; metadata scrubbed? yes/no
```

## Output format

```text
[Reproducibility status] ready / gaps
[Badge intent] opt-in before submission? yes/no/n-a
[Provenance] traces/configs/environment pinned at collection time
[Availability] what is released, where (DOI), and any documented restriction
[Anonymity] artifact anonymized for double-anonymous review
[Artifact description] appendix summary at submission; Artifact Appendix drafted (post-accept)
```
