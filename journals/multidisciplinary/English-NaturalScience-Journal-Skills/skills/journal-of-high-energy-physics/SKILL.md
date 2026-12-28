---
name: journal-of-high-energy-physics
description: Use when targeting Journal of High Energy Physics (JHEP) or deciding whether a high-energy physics manuscript fits this open-access, SCOAP3-funded SISSA/Springer venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of High Energy Physics (journal-of-high-energy-physics)

## Journal positioning

JHEP is owned by SISSA (Scuola Internazionale Superiore di Studi Avanzati), which runs peer review and production, and is published by Springer. It is fully open access, funded by SCOAP3 since 2014, and is a primary venue for the high-energy physics community. Its defining character is fast publication of technically complete work across the full HEP spectrum: formal/string theory, quantum field theory, particle phenomenology, collider and experimental HEP, and gravitation and astroparticle physics, both of which its scope page lists. JHEP rewards correctness, completeness, and technical depth over headline novelty — it is the working journal where a community deposits the full derivation, not a glamour venue that demands broad impact. The author pages set no page limit, so long papers with full appendices are normal, but length must be appropriate to the content and editors may recommend shortening. Readership is specialist theorists and phenomenologists who read on arXiv and value reproducible calculations. This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the JHEP/SISSA site.

## When to trigger

- The author names JHEP as the target venue for a complete HEP theory, phenomenology, or experimental-interpretation paper.
- A manuscript is a full, technically detailed calculation (amplitudes, effective field theory, holography, SUSY/string constructions, BSM phenomenology) and the author is choosing between JHEP, Physical Review D, and Physical Review Letters.
- A paper is too long and detailed for a Letter and is aimed at the specialist HEP community rather than a broad-physics audience.
- The author needs JHEP's LaTeX (`jheppub` package), open-access, and arXiv-first conventions, plus desk-reject criteria, before submission.

## Scope & topic fit

- Formal theory: string theory, M-theory, supergravity, conformal field theory, integrability, the swampland program, and mathematical structures of QFT.
- Quantum field theory: scattering amplitudes, effective field theories, lattice gauge theory, resurgence, anomalies, and non-perturbative methods.
- Particle phenomenology: physics beyond the Standard Model, flavor and CP, neutrino physics, dark matter model-building, electroweak and Higgs phenomenology, precision predictions for colliders.
- Collider and experimental HEP: LHC and other collider analyses, interpretation papers, Monte Carlo and reconstruction methods feeding HEP measurements.
- Holography and gravity: AdS/CFT, black-hole microstructure, entanglement and quantum information in gravity, early-universe and inflationary cosmology tied to fundamental fields.
- Heavy-ion and QCD matter when the question is fundamentally field-theoretic or thermodynamic in nature.

## Method & evidence bar

- The calculation or analysis must be complete and self-contained: derivations carried through, conventions fixed, and key steps reproducible from the paper plus appendices.
- The stated acceptance criteria are scientific quality, originality, and relevance. Technical correctness comes first: expect checks of derivations, limiting cases, and consistency with known results rather than a demand for significance outside HEP.
- Phenomenology must use current data and realistic constraints (e.g., latest LHC limits, relic-density and direct-detection bounds), with explicit treatment of uncertainties and assumptions.
- Numerical and Monte Carlo results must specify tools, versions, settings, and statistical treatment so they can be reproduced.
- New formal results should be checked against established limits, dualities, or independent methods where possible.
- An arXiv identifier is required to submit; the submitted version should match the arXiv version. Data files and code should sit in a suitable repository, ideally with a DOI, and be cited in the article.

## Structure & house style

- JHEP prefers LaTeX prepared with its Overleaf template or the `jheppub` package; other styles are accepted but slow production. Accepted papers are typeset in JHEP style by the journal and returned to the author as proofs.
- No page limit is stated; long technical appendices are normal, but the journal strongly encourages conciseness and weighs scientific interest against length.
- Standard structure is flexible (Introduction, technical sections, Conclusions, Appendices); section organization follows the logic of the calculation rather than a fixed template.
- Equations, conventions, and notation must be defined explicitly and used consistently; this is a major referee focus.
- References are numbered in order of citation, in square brackets, with one work per item and complete data (title, journal, arXiv number); INSPIRE-HEP exports are a convenient source.
- Abstracts are unstructured, must fit on the first page, should avoid formulae and references, and should state the setup, the technical result, and its consequence for the field concisely.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://jhep.sissa.it/jhep/help/JHEP/JHEP_author.jsp and https://jhep.sissa.it/jhep/help/helpLoader.jsp?pgType=about (read 2026-12-27); the Springer page https://link.springer.com/journal/13130 was seen only as a search rendering.
- Verified essentials, as of that date:
  - Submit through the SISSA site with an arXiv identifier and keywords from the JHEP keyword list, which are used to assign the editor and cannot be changed later (one keyword for experimental papers, two to four for theory and phenomenology). You also select a data- and code-availability statement in the submission form. Springer describes the review as single-blind.
  - No numeric page or abstract word limit is stated (see house style above).
  - AI-assisted technology used in preparing the manuscript must be declared in detail, in the methods or acknowledgments.
  - Open access is funded by SCOAP3; the pages read mention no author charge. Revisions are due within 90 days (major) or 30 days (minor), and a reply to the referee report is mandatory.
- Machine-learning papers must centre on a physics problem; code papers must make a clear physics point.
- Have an ORCID iD ready: it is required at the proof stage of accepted papers.
- Re-check competing-interests wording on the Springer page, which could not be read.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence — the technical result of this paper and where it sits in the HEP literature.
- [ ] The calculation/analysis is complete and reproducible from the main text plus appendices; conventions are fixed.
- [ ] Phenomenology uses current experimental constraints with explicit uncertainty treatment, or formal results are checked against known limits.
- [ ] The manuscript uses the JHEP template or `jheppub` package, with numbered, complete references.
- [ ] The arXiv version matches the submission; underlying numerical data/code is available.
- [ ] The paper is positioned against recent JHEP / Phys. Rev. D work on the same problem.

## Common desk-reject triggers

- A speculative idea or model with no complete calculation, no derivation, and no testable consequence.
- A phenomenology paper using outdated constraints or ignoring obvious existing experimental bounds.
- A result that duplicates or trivially extends known work without new technical content.
- A manuscript with undefined conventions, inconsistent notation, or unverifiable numerical claims.
- A broad-audience or interdisciplinary framing that belongs in a general-physics venue rather than a specialist HEP journal.

## Re-routing decision

- Cosmology or astrophysics-leaning gravitation work that no JHEP keyword covers (the JHEP scope does list General Relativity and Gravitation and Astroparticles), or HEP better matched to the APS readership: `physical-review-d`.
- Short, high-impact result needing rapid broad visibility and a strict length limit: `physical-review-letters`.
- Condensed-matter or non-HEP field-theory application: `physical-review-b`.
- Broad-physics or interdisciplinary high-impact framing: `physical-review-x` or a Nature-family physics venue (`nature-physics`).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of High Energy Physics (JHEP)
[Topic tags] <2–3 closest topics>
[Method/evidence] <is the calculation/analysis complete, technically correct, and reproducible, with current constraints or limit checks?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <arXiv identifier / JHEP keywords / template / data-code citation / AI-use declaration>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
