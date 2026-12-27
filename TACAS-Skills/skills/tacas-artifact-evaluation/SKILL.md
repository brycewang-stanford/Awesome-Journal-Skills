---
name: tacas-artifact-evaluation
description: Use when packaging a TACAS (ETAPS) artifact for the ETAPS Artifact Badges (Available, Functional, Reusable), covering the two-round model (mandatory, PC-parallel evaluation for tool and tool-demo papers vs voluntary post-acceptance evaluation for research and case-study papers), what the AEC checks on the TACAS VM or your Docker image, DOI-issuing archives, and evaluator-proof documentation.
---

# TACAS Artifact Evaluation

Use this for the artifact track. TACAS treats the artifact as a **first-class citizen**, and the
process differs from most venues in two ways: for **tool** papers it is **mandatory and runs in
parallel with paper review**, and badging follows the **ETAPS Artifact Badge** guidelines, decided
by the **Artifact Evaluation Committee (AEC)** and printed on the paper's title page.

The mechanics below are TACAS 2027's (etaps.org/2027/conferences/ae-tacas, read 2026-12-27).

## The two rounds (know which one you are in)

| Round | Applies to | Timing | Consequence |
|---|---|---|---|
| Round 1 — mandatory | Regular **tool** + **tool-demonstration** papers | Oct 29, 2026, two weeks after the paper; evaluated **with the PC** | Outcome **feeds the acceptance decision** |
| Round 2 — voluntary | Regular **research** + **case-study** papers | Jan 11, 2027, **after** acceptance notification | Earns title-page badges; does not gate acceptance |

The consequence for a tool paper is blunt: a package that does not build or run on the clean
evaluation VM can cost the paper, not merely a badge. Treat the artifact as a co-equal deliverable
due about two weeks after the paper. Round-1 artifacts are expected to satisfy **both Functional and
Available**, so the DOI deposit must exist by then, not at camera-ready. If special hardware, extreme
resources, or licensing make that impossible, ask the AEC chairs for an exemption early.

Evaluation has three steps: a **smoke test** (at most one round of questions, clarifications only, no
changes to the artifact), the full review, and an **open rebuttal** (Nov 28 - Dec 4, 2026) in which you
discuss directly with the reviewers and may propose minor fixes.

## The ETAPS Artifact Badges

| Badge | What it certifies | What earns it |
|---|---|---|
| **Available** | The artifact is permanently, publicly retrievable | Deposit in a DOI-issuing archive (Zenodo, figshare, Dryad); a source-code host alone does not count |
| **Functional** | The artifact runs and does what the paper says | A clean-VM install, a smoke run, and documented expected outputs |
| **Reusable** | Others can build on and adapt it | The Functional bar plus careful docs, structure, licensing, and generality |

The AEC decides which subset a given artifact receives; ETAPS gives at most one of *Functional* and
*Reusable*, and *Available* requires a DOI cited in the paper's data availability statement. *Available* is low-cost, high-value (archive
the package); *Functional* and *Reusable* require the evaluator's own run to succeed on the provided
VM, so the failure mode is always "did not run in their environment," never "the idea was weak."

## What the AEC opens first

| Claim type | First thing inspected | Common failure caught |
|---|---|---|
| A verification tool | The README and one smoke command on the VM | Undocumented deps; unpinned downloads; only-builds-on-authors'-machine |
| A benchmark comparison | The script that regenerates the headline table | Numbers in the PDF no script reproduces |
| A soundness claim | The validation / witness-checking path | "Fast" results that were never checked for correctness |
| A tool-demonstration | The documented demo walkthrough | The demo the paper describes cannot be driven on the VM |

Assume a bounded evaluator time budget: offer a representative subset that finishes within about 8 hours
on a modern notebook, next to the full experiments. Design for the first ten minutes
to succeed: a smoke run that finishes fast and prints an expected output.

## Packaging plan

```text
[Format]      a Docker image, or files that build and run on the provided TACAS VM (Ubuntu 26.04 in
              2027, amd64 and arm64). Do not submit a virtual machine of your own
[Network]     reasonable access is allowed; pin versions, and keep the main artifact in the archive.
              Vendored dependencies remain the safer choice
[Upload]      OpenReview: the submitted paper plus a ZIP with LICENSE, README, the artifact link, the
              badges you apply for, and the platforms you tested
[README]      one screen: what it is, smoke run, per-claim reproduction, expected outputs + runtimes
[Mapping]     an explicit table: paper claim -> script -> expected result
[Benchmarks]  the actual task set vendored (or documented access), not just a pointer
[Validation]  a witness-checking or cross-tool script for any soundness/correctness claim
[License]     an OSI-approved license so the artifact can be badged Reusable
[Archive]     deposit in a DOI-issuing repository for the Available badge (by the artifact deadline)
```

## Anonymity by category (do not get this backwards)

- **No TACAS artifact needs anonymizing.** The 2027 page says so directly, and adds that you need not
  rename your tool in the paper or the artifact, even at some loss of anonymity.
- **Round-2 research artifacts are submitted after acceptance**, so anonymity is no longer the concern.
  The double-blind rule still binds the research **paper**: any website or repository it links to at
  submission must not name the authors.

## Worked vignette: badging a model-checking tool

A regular tool paper contributes a new checker. To target Available + Functional + Reusable: ship a
Docker image (or a package for the TACAS VM) with the tool prebuilt; a `smoke.sh` that verifies one small bundled task in under a
minute; a `reproduce/` directory whose scripts regenerate the benchmark table from logged runs; a
claim-to-script mapping in the README; the vendored benchmark set; a witness-validation script for
the soundness claim; and an Apache/MIT license. State honestly which results are turnkey and which
need the full (slow) benchmark run. Deposit it on Zenodo before the artifact deadline for the DOI.

## Calibration

- The badge set, the round structure, and the VM image are set per edition on the ETAPS
  site's TACAS artifact page — confirm the current guidelines and image before packaging.
- Do not conflate the mandatory Round-1 deadline with the voluntary Round-2 or the camera-ready;
  they are distinct dates.

## Output format

```text
[Round] mandatory (tool/tool-demo, PC-parallel) / voluntary (research/case-study, post-acceptance)
[Target badges] Available / Functional / Reusable
[Clean run] does build + smoke run succeed on the provided VM or via Docker? downloads pinned? yes/no
[Claim mapping] <claim -> script -> expected result present? yes/no>
[Archive] DOI-issuing deposit ready for Available? yes/no
[Fixes before upload] <ordered list>
```
