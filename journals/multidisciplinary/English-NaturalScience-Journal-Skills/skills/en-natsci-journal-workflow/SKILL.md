---
name: en-natsci-journal-workflow
description: Use when deciding which English natural-science / clinical / physical / formal-science journal skill to invoke next, comparing fit across the 154 journals of this bundle, or routing a manuscript before venue-specific re-framing.
---

# English natural-science journal workflow (en-natsci-journal-workflow)

## Purpose

This is the routing skill. It does not replace a single-journal profile; it first
classifies the manuscript by **discipline, advance type, evidence shape, and
audience breadth**, then routes into the matching per-journal skill for fit and
re-framing. It is a sibling to `en-journal-workflow`, which covers the
econ / finance / management 100.

## Resources to Load When Needed

- If the target family is unclear, read `../../resources/worked-examples/venue-routing.md`
  before choosing a venue.
- If a manuscript sits between broad and specialist venues, read
  `../../resources/exemplars/selection-patterns.md`.
- Before submission-ready advice, use `../../resources/journal-roster.md` and
  `../../resources/official-source-map.md` to open the current official author
  instructions for the chosen journal.

## Ask four things first

1. **Advance type:** a single broadly-significant discovery, a mechanism, a new
   method/tool, a definitive clinical result, a theoretical/mathematical result,
   or an authoritative review/synthesis?
2. **Evidence shape:** molecular/mechanistic experiment, in vivo / animal model,
   human clinical trial or cohort, observational/field data, simulation/theory,
   structure determination, benchmark/algorithm, or proof?
3. **Audience breadth:** all of science (Nature/Science/PNAS), a whole discipline
   (Nature-subject / society flagship), or a specialty community?
4. **Submission goal:** swing for a general-science or flagship venue, or optimize
   topic–venue fit and review odds at a strong specialty journal?

## Quick routing

### Primary research

| Manuscript signature | Prefer skill |
|---|---|
| Single advance significant to *all* science | `nature` / `science` / `pnas` |
| Solid complete advance, broad but not flagship | `nature-communications` / `science-advances` / `national-science-review` / `the-innovation` |
| Complete mechanistic molecular story | `cell` / `molecular-cell` / `nature-cell-biology` / `the-embo-journal` |
| Structure–function mechanism | `nature-structural-and-molecular-biology` / `molecular-cell` |
| Cell signaling mechanism, receptor to network | `science-signaling` / `molecular-cell` |
| Genetics / genomics / functional genomics | `nature-genetics` / `genome-biology` / `nucleic-acids-research` |
| New method / tool / platform | `nature-methods` / `nature-biotechnology` |
| Stem cell / cancer biology / metabolism | `cell-stem-cell` / `cancer-cell` / `cell-metabolism` / `developmental-cell` |
| Immunology mechanism | `immunity` / `nature-immunology` / `science-immunology` / `journal-of-experimental-medicine` |
| Microbiology / host–microbe / microbial ecology | `nature-microbiology` / `cell-host-and-microbe` / `the-isme-journal` |
| Neuroscience / human behaviour | `neuron` / `nature-neuroscience` / `nature-human-behaviour` / `molecular-psychiatry` |
| Ecology / evolution, conceptual advance | `nature-ecology-and-evolution` / `ecology-letters` |
| Molecular evolution / molecular data on an ecological question | `molecular-biology-and-evolution` / `molecular-ecology` |
| Organism function and traits / plant ecology / macroecology | `functional-ecology` / `journal-of-ecology` / `global-ecology-and-biogeography` |
| Plant cell and molecular biology | `the-plant-cell` |
| Open-access or broad general biology | `elife` / `plos-biology` / `current-biology` |
| Practice-changing clinical trial, general medicine | `nejm` / `the-lancet` / `jama` / `the-bmj` / `annals-of-internal-medicine` |
| Translational mechanism-to-bedside | `nature-medicine` / `science-translational-medicine` / `journal-of-clinical-investigation` / `cell-reports-medicine` |
| Oncology (clinical / translational) | `journal-of-clinical-oncology` / `the-lancet-oncology` / `cancer-discovery` |
| Cardiology | `circulation` / `journal-of-the-american-college-of-cardiology` / `european-heart-journal` |
| GI / hematology / ID / neurology / diabetes | `gastroenterology` / `gut` / `blood` / `the-lancet-infectious-diseases` / `the-lancet-neurology` / `diabetes-care` |
| Clinical AI / digital health | `the-lancet-digital-health` |
| Public-health / OA medicine | `plos-medicine` / `the-bmj` |
| Physics, broad importance: short Letter / full-length article | `physical-review-letters` / `physical-review-x` |
| Physics conceptual advance / photonics / quantum | `nature-physics` / `nature-photonics` / `prx-quantum` |
| Broad-scope physics, open access | `new-journal-of-physics` |
| Condensed matter | `physical-review-b` |
| Particles and fields / gravitation | `physical-review-d` / `journal-of-high-energy-physics` / `classical-and-quantum-gravity` |
| Statistical, nonlinear, soft-matter physics / applied physics and devices | `physical-review-e` / `physical-review-applied` |
| Physics progress, original research | `reports-on-progress-in-physics` |
| Astronomy, conceptual advance / urgent short result | `nature-astronomy` / `astrophysical-journal-letters` |
| Astronomy, full-length archival | `the-astrophysical-journal` / `monthly-notices-of-the-royal-astronomical-society` / `astronomy-and-astrophysics` |
| Astronomical surveys, catalogs, instruments, exoplanet characterization | `the-astronomical-journal` / `astronomy-and-astrophysics` |
| Broad chemistry, significant + general | `journal-of-the-american-chemical-society` / `angewandte-chemie-international-edition` / `nature-chemistry` / `chem` |
| Broad chemistry, fully open access | `acs-central-science` / `jacs-au` |
| Catalysis / synthesis as the advance | `nature-catalysis` / `acs-catalysis` / `nature-synthesis` |
| Nanoscience | `nature-nanotechnology` / `acs-nano` |
| Materials, conceptual or functional advance | `nature-materials` / `advanced-materials` / `matter` / `advanced-functional-materials` |
| Computational / data-driven materials | `npj-computational-materials` |
| Energy | `nature-energy` / `joule` / `energy-and-environmental-science` / `advanced-energy-materials` / `acs-energy-letters` |
| Geoscience, broad advance / short high-impact result | `nature-geoscience` / `geophysical-research-letters` |
| Atmosphere / cryosphere | `atmospheric-chemistry-and-physics` / `journal-of-geophysical-research-atmospheres` / `the-cryosphere` |
| Climate / sustainability / Earth-system futures | `nature-climate-change` / `nature-sustainability` / `one-earth` / `earths-future` |
| Environmental science / water | `environmental-science-and-technology` / `nature-water` / `water-research` |
| AI/ML / robotics / CV methods | `nature-machine-intelligence` / `science-robotics` / `ieee-transactions-on-pattern-analysis-and-machine-intelligence` / `journal-of-machine-learning-research` |
| Theoretical computer science | `journal-of-the-acm` / `siam-journal-on-computing` |
| Pure mathematics, top result | `annals-of-mathematics` / `inventiones-mathematicae` / `journal-of-the-american-mathematical-society` / `acta-mathematica` |
| Pure mathematics, strong general or geometry/topology result | `duke-mathematical-journal` / `advances-in-mathematics` / `geometry-and-topology` |
| Theorems on computation: numerics, optimization, approximation | `foundations-of-computational-mathematics` (published by EMS Press from January 2027, previously Springer; submit through EMS Press) |
| Analysis / PDE / applied mathematics with deep theory | `communications-on-pure-and-applied-mathematics` (**the Wiley journal ceases at the end of 2026**; send new manuscripts to its successor, the Courant Journal of Pure and Applied Mathematics, also CPAM, published by MSP from early 2027) |

### Reviews and syntheses

Check the entry route before writing. **Invitation only** means that a finished
unsolicited manuscript is not considered; an author without an invitation sends a
proposal. **Proposal first** means that content is mostly commissioned, or that the
editors want a proposal, outline, or inquiry before a full draft.

| Field | Prefer skill | Entry route |
|---|---|---|
| Physics | `physics-reports` | Invitation only |
| Physics | `reviews-of-modern-physics` / `nature-reviews-physics` | Proposal first |
| Physics | `reports-on-progress-in-physics` | Proposal first for reviews; also takes original research |
| Relativity and gravitation | `living-reviews-in-relativity` | Proposal first; authors keep the article up to date |
| Astronomy | `annual-review-of-astronomy-and-astrophysics` | Invitation only |
| Chemistry | `accounts-of-chemical-research` | Invitation only; an account of the author's own program |
| Chemistry | `chemical-reviews` / `chemical-society-reviews` / `nature-reviews-chemistry` | Proposal first |
| Coordination, inorganic, organometallic chemistry | `coordination-chemistry-reviews` | Invited or unsolicited |
| Materials | `nature-reviews-materials` | Proposal first |
| Earth and space science | `reviews-of-geophysics` | Invitation only |
| Earth and environment | `nature-reviews-earth-and-environment` | Proposal first |
| Ecology and evolution | `annual-review-of-ecology-evolution-and-systematics` | Invitation only |
| Ecology and evolution | `trends-in-ecology-and-evolution` | Proposal first (presubmission inquiry) |
| Cognitive science | `trends-in-cognitive-sciences` | Proposal first (presubmission inquiry) |
| Drug discovery | `nature-reviews-drug-discovery` | Proposal first |
| Oncology for clinicians | `ca-a-cancer-journal-for-clinicians` | Proposal first (editors must approve an outline and abstract) |
| Methods, any discipline | `nature-reviews-methods-primers` | Proposal first |
| Applied and computational mathematics | `siam-review` | Open; informal proposal strongly encouraged for Survey and Review |

## Sibling-Journal Disambiguation

| Confusable targets | Decision rule |
|---|---|
| Nature/Science/Cell/PNAS vs specialist venues | Use broad venues only when the advance changes a field-wide model or practice; completeness alone is not enough. |
| NEJM/Lancet/JAMA/BMJ vs specialty clinical venues | General medicine needs practice-changing clinical evidence; disease-area nuance often belongs in specialty journals. |
| JACS/Angewandte/Nature Chemistry vs ACS Catalysis/materials venues | Decide whether the central advance is molecular chemistry, catalysis mechanism, or materials/device performance. |
| PRL/Nature Physics/Physical Review family | Route by immediacy and conceptual physics breadth, then by subfield and article format. |
| Mathematics vs physics vs CS | Theorem, physical insight, and algorithmic benchmark are different products; pick the reviewer community that evaluates the main claim. |

## Decision rules

- **Significance before submission.** Editors at Nature, Science, Cell, and PNAS screen
  papers for "broad significance" before review; Science and PNAS decline most at that stage. If the advance is solid but incremental,
  route to the strong specialty or open-access multidisciplinary venue rather than
  burning a flagship desk-reject.
- **"First to report X" is not a contribution** at flagship venues — name the
  conceptual advance, the mechanism, or the definitive evidence.
- **Descriptive ≠ mechanistic.** A correlation, an omics catalogue, or a structure
  with no functional insight routes below Cell/Nature-subject; add mechanism or
  route to a data-resource venue.
- **Clinical evidence hierarchy.** A practice-changing randomized trial belongs at
  NEJM/Lancet/JAMA; an observational cohort or secondary analysis usually routes to
  a society specialty journal. Trial registration + the right reporting checklist
  (CONSORT/PRISMA/STROBE) are prerequisites, not nice-to-haves.
- **Review vs. primary.** Do not route a primary-data paper to the journals in the
  review table; the exceptions are Reports on Progress in Physics, which also
  publishes original research, and SIAM Review's Research Spotlights. For the rest,
  name the entry route (invitation only / proposal first) in the recommendation.
- **Journal status.** Recommend CPAM only together with its end-of-2026 closure and
  its successor. Check the status notes in `../../resources/official-source-map.md`.
- **Format gates.** A PRL must fit the Letter length limit; a Nature/Cell paper
  must survive editorial triage; an eLife paper enters the Reviewed-Preprint model.
- Always enter the single-journal skill's official-submission checklist before
  submitting; never rely on a stale template.

## Output format

```text
[Top journal skill] <skill-name>
[Alt 1] <skill-name> (reason)
[Alt 2] <skill-name> (reason)
[Do not submit to] <journal> (one-line mismatch reason)
[Biggest current gap] significance / mechanism / evidence / reporting-checklist / formatting / official requirements
[Next step] invoke <skill-name> for single-venue fit and re-framing
```
