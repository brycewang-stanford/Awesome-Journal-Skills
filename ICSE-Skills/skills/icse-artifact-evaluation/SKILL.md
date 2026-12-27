---
name: icse-artifact-evaluation
description: Use when preparing an artifact for the ICSE Artifact Evaluation track after paper acceptance, covering the ACM badge system (Available, Evaluated as Functional or Reusable, Results Reproduced/Replicated), evaluator-proof packaging, archival requirements, open licensing, and the January-window timeline anchored to recent cycles.
---

# ICSE Artifact Evaluation

ICSE's artifact track is a *post-acceptance, opt-in* evaluation: once the
paper is in, you submit the artifact to a separate committee that awards ACM-
standard badges printed on the published paper. It is the formal payoff of the
verifiability work done at review time — if `icse-reproducibility` was
followed, this skill is mostly packaging and paperwork.

## The badge system, as ICSE runs it

Verified against the ICSE 2027 artifact-evaluation track, the latest published
(read 2026-12-27; ICSE follows the ACM Artifact Review and Badging standard,
version 1.1; 2027 labels the second badge "Artifacts Evaluated — Functional or
Reusable"):

| Badge | Who applies | What evaluators check |
|---|---|---|
| **Artifacts Available** | Authors of papers accepted to Research, SEIP, NIER, SEIS, Demonstrations; the 2027 call names SEET in one list and Doctoral Symposium in another, so authors in those two tracks should ask the AE chairs | Artifact is on a publicly accessible archival repository, with a DOI or link plus a unique identifier — not a personal web page or a GitHub repository, which can be deleted or rewritten |
| **Artifacts Evaluated** (Functional or Reusable) | Same tracks | Functional: documented, consistent, complete, exercisable. Reusable: quality that also "significantly exceeds minimal functionality", with careful documentation and structure that supports reuse and repurposing by others |
| **Results Reproduced / Replicated** | Authors of *prior published* SE work (ICSE tracks above) | Independent obtainment of the paper's results, per the ACM definitions; a peer-reviewed paper reporting the replication must be submitted as evidence |

Two structural notes. First, Available is about *archival*, Reusable about
*quality* — a beautifully engineered artifact on a transient URL fails the
first, a DOI'd tarball nobody can run fails the second; aim for both. Second,
the Reproduced/Replicated badges are a lane for already-published work, which
is also how your artifact gets *used*: build it expecting a stranger to
attempt exactly that next year.

## Timeline anchor

ICSE 2026 ran artifact registration on January 8 and submission on
January 15, 2026. ICSE 2027 runs registration on January 22 and submission on
January 29, 2027, a review/discussion period January 30 – February 19, and
notification on February 26, 2027 (HotCRP `icse2027-artifact.hotcrp.com`, two
Best Artifact Awards) — weeks after final paper decisions (December 18, 2026)
and months before the conference. ICSE 2028 artifact dates are not posted
(checked 2026-12-27; recheck); with ICSE 2028 final decisions on December 20,
2027 and the conference in late April/May 2028, expect a January 2028 window.
Planning consequence: the artifact deadline lands in January, so the package
must be effectively done before the holidays.

## From review package to badge submission

The anonymized review-time package needs five upgrades:

1. **De-anonymize deliberately** — restore names, affiliations, the real
   license holder, and the citation file; re-point links from the anonymizing
   host to the permanent home.
2. **Archive with a DOI** — deposit in a DOI-issuing archive (Zenodo-class,
   institutional repository); record the DOI in the paper's availability
   statement before the camera-ready freezes (`icse-camera-ready`).
3. **License openly** — the ICSE AE guidance encourages open-source licenses
   (MIT, Apache-2.0, GPL) for code and open-data licenses (CC-BY, CC0) for
   data; a package with no license is legally unusable and evaluators notice.
4. **Write for the evaluator's clock** — a stranger, on their own machine,
   with a review load. Provide a container or exact environment recipe, a
   smoke test in minutes, and the full runs' costs stated honestly up front.
5. **Document for reuse, not just replay** — the Reusable bar is repurposing:
   how to run on *new* subjects, extend the benchmark, or swap the model —
   one section each in the README.

## The evaluator-proof README

```markdown
# Artifact for "<paper title>" (ICSE 20XX, paper #NNN)

## Claims supported
Table 3 (RQ1), Fig. 5 (RQ2) fully reproducible below.
Table 6 requires 40 GPU-hours; cached outputs + verification script provided.

## Kick the tires (10 min, laptop)
docker load < artifact.tar && ./smoke_test.sh   # expected output shown below

## Full reproduction
./reproduce_all.sh   # ~6 h CPU; per-table scripts listed in scripts/

## Reusing beyond the paper
- New subject program: docs/add_subject.md
- Different model backend: docs/swap_model.md

## Requirements / License / Citation
```

The claims-supported section is the trust anchor: state plainly which paper
results the artifact does and does not cover, and give a cached-output
verification path for anything expensive. Evaluators reward honesty about
coverage and punish discovering gaps themselves.

## Scoping what the artifact claims

Badge submissions fail more often from over-claiming than under-building.
Declare a claims scope narrower than the paper if that is the truth: "the
artifact reproduces RQ1 and RQ2; RQ3's industrial dataset is excluded under
NDA, and we include the analysis scripts plus synthetic sample data so the
pipeline itself is checkable." Evaluators can only award what they can
verify, and a scoped-honest artifact that fully delivers its scope reads
better than an everything-artifact with two broken paths. Match the scope
statement to the paper's Data Availability section — a mismatch between the
two is the first thing a careful evaluator diffs.

## Failure modes that cost badges

- **Bit-rot between acceptance and January**: dependency drift breaks the
  build; freeze a container image the week of acceptance.
- **Undeclared network/credential needs**: an artifact that must call a paid
  API mid-evaluation stalls; cache responses and make live calls optional.
- **Doc-code mismatch** after camera-ready edits changed table numbers —
  re-run the claims map against the final paper, not the submission.
- **Repository-instead-of-archive**: linking GitHub `main` where the badge
  requires a permanent archival deposit.

## Reverify each cycle

Track list, badge set, deadlines, and submission form are set by each year's
AE chairs; the ACM badging vocabulary is the stable layer. Confirm the 2028
call before promising badge scope to coauthors — and note the badge is opt-in:
absence of one on a published ICSE paper signals nothing about its authors,
only about their January.

## Output format

```text
[Badges targeted] Available / Evaluated (Functional or Reusable) / (Reproduced-Replicated for prior work)
[Archival] DOI minted? license file? citation file?
[Evaluator path] smoke-test minutes; full-run cost; cached-output coverage
[Reuse docs] new-subject and extension guides present?
[Deadline plan] frozen container by <date>; submission by the January window
```
