---
name: webconf-camera-ready
description: Use when preparing a Web Conference (WWW) camera-ready after acceptance, covering the uniform 12-page/8-content proceedings budget, de-anonymization and restored acknowledgements, ACM e-rights and TAPS production, ACM Open cost exposure, author registration, and the artifact-badging submission that rides along with the final files.
---

# Web Conference Camera-Ready

The 2027 schedule runs from notification on January 4 to the final version on
January 31, 2027 (27 days); the 2026 gap was only twelve days. Either way,
de-anonymization, rights forms, registration, and artifact deposit should be prepared
*before* the decision arrives. The ACM pipeline steps are the publisher's standard flow and
the WWW-specific instructions arrive by email after acceptance, so treat the
sequence as fixed and take the details from that email: the 2027 site had published no
camera-ready instructions on 2026-12-28.

## The proceedings budget is a different shape

Accepted papers all receive the same maximum length: **12 pages, of which 8 are
content pages**, in the ACM Digital Library. Note what did *not* change from
submission: the content allowance. Unlike venues that grant an extra page for
addressing reviews, the Web Conference holds content at 8 pages (2026 and 2027), so every
rebuttal promise ("we will add baseline B to Table 2") must be paid for by cutting
something. Budget the cuts when writing the rebuttal, not after acceptance.

| Task | Depends on | Can be done before notification? |
|---|---|---|
| De-anonymized source with author block | acmart, no `anonymous` option | Yes — keep a parallel branch |
| Acknowledgements + funding numbers restored | grant records | Yes |
| Rebuttal-promised edits drafted | review packet | Yes |
| ACM e-rights form | acceptance email | No — but decide licensing stance now |
| TAPS source upload and HTML/PDF proof check | e-rights completion | No |
| Author registration | fee schedule | Decide payer now |
| Artifact deposit + badge application | camera-ready deadline | Yes — deposit early |

## De-anonymization sweep

Reverse every anonymity edit deliberately; half-reversed papers are the classic
failure. Check: author block and ORCIDs (ACM requires ORCIDs for the publishing
workflow — have every co-author's ready), acknowledgements, grant numbers,
third-person self-citations back to first person where natural, dataset names that
were masked ("a large e-commerce platform" → the real name, *if* the data agreement
permits naming it), and repository links now pointing at the real, non-anonymous
archive.

```bash
# Sanity greps on the de-anonymized LaTeX before TAPS upload
grep -rn "anonymous\|Anonymized\|redacted\|our institution" *.tex   # leftovers
grep -rn "\\\\documentclass" main.tex   # 'anonymous' and 'review' options removed?
grep -c "orcid" main.tex                # one per author expected in acmart
pdfinfo main.pdf | grep -i "author\|title"  # metadata restored, not "anonymous"
```

## ACM production pipeline (e-rights → TAPS → DL)

1. **e-rights**: the corresponding author receives the ACM rights form. The choice
   set (copyright transfer, licence, or open access under ACM Open) determines what
   appears in the copyright block — the `\setcopyright{...}` and conference metadata
   commands in the final source must match the form, or TAPS bounces the paper.
2. **TAPS** (The ACM Publishing System) compiles your *source*, not your PDF, and
   emits both PDF and responsive HTML for the Digital Library. Non-standard
   packages, hand-positioned floats, and bitmap-only figures are the usual
   casualties; run the source through TAPS early in the window and read the HTML
   rendering, which is what many readers will actually see.
3. **ACM Open exposure**: ACM has been fully open access since January 1, 2026. No APC
   applies when the corresponding author's institution is in ACM Open. Otherwise the
   2027 subsidised rate is **$500 for ACM/SIG members or $750 for non-members** (2026:
   $250 / $350); the WWW 2027 call says 2027 is the subsidy's last year. The 2026 call
   notes that hardship waivers are rare.

## Registration and presentation

The 2026 and 2027 calls state the rule explicitly: **every accepted paper needs its own
registration**. Two papers need two registrations even with overlapping authors. It
must be a Full (5-day) or Main (3-day) Conference registration at the standard,
*non-student*, in-person rate, paid by the camera-ready deadline, whatever the
presentation mode. A student author's registration does not cover a paper. All accepted
papers prepare a poster; a subset also gets an oral slot, generally in person. Check
the current edition's site for later changes: the 2026 postponement moved the author
registration deadline.

## The artifact rider

Artifact badging submissions were due **with the camera-ready** in 2026 (that page
listed February 18, 2026 for the main proceedings), and the paper itself had to carry
the artifact DOI in a "Resource Availability" statement. For 2027 the badge is again
optional; no separate 2027 badging page was found on 2026-12-28. If the paper has a dataset, model, or code artifact, run `webconf-artifact-evaluation`
in parallel with this checklist — the archival deposit (DOI-bearing repository, not
a bare GitHub URL) takes longer than the badge form. The final paper should cite
the deposited artifact's persistent identifier, which means the deposit must exist
*before* the final PDF freezes.

## Edge cases a short window does not forgive

- **Author corrections after the freeze.** The submission-time freeze allowed only
  spelling and affiliation fixes; a co-author who changed institutions between
  submission and acceptance updates their affiliation now, but a missing contributor
  cannot be added at camera-ready either — that door closed at the abstract
  deadline, and pleading at production time fails.
- **The masked platform that must stay masked.** If the data agreement never
  permitted naming the platform, the camera-ready keeps the anonymized
  description permanently. Decide this with the data owner *before* acceptance;
  legal review does not fit in the camera-ready window.
- **Postponement fallout.** The 2026 edition moved its dates after camera-ready
  closed. Published papers were unaffected, but visa letters, talk scheduling,
  and registration transfers all reopened. Keep the team's travel plans decoupled
  from the publication pipeline — the paper is done when TAPS accepts it.
- **The rebuttal promise that no longer fits.** If a promised addition cannot be
  honored within 8 content pages, honor its *substance* in condensed form and
  note the full version in the artifact. Silently dropping a commitment that
  reviewers conditioned acceptance on is the one camera-ready sin with reputation
  cost.

## Twelve-day sequence (fits both the 2026 and 2027 windows)

1. Days 1-2: e-rights form; lock licensing; start registration.
2. Days 3-6: apply rebuttal-promised edits inside the 8-content-page budget;
   de-anonymization sweep; artifact deposit finalized, DOI cited in the paper.
3. Days 7-9: TAPS upload; fix compile and HTML-rendering issues.
4. Days 10-12: proof-read TAPS output (PDF *and* HTML), submit badge application,
   confirm registration receipt.

## Output format

```text
[Camera-ready status] on track / blocked
[Budget] content=<n>/8, total=<n>/12; rebuttal promises paid for: yes/no
[De-anonymization] author block / acks / self-citations / data names / metadata
[ACM pipeline] e-rights done? TAPS compiled? HTML proof read?
[Money] one standard-rate registration per paper? ACM Open institution or APC due?
[Artifact rider] deposit DOI in paper: yes / no / N-A
```
