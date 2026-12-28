---
name: neuron
description: Use when targeting Neuron or deciding whether a neuroscience manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Neuron (neuron)

## Journal positioning

Neuron is Cell Press's flagship neuroscience journal, spanning the full breadth of the field — from synaptic molecules and ion channels through circuit computation and systems dynamics to cognition and behavior — with the expectation that every paper delivers a conceptual advance that matters across multiple levels of neuroscience. The journal is distinctively integrative: the strongest papers link molecular or cellular mechanism to circuit function or behavior, rather than residing at only one scale. The readership is the entire neuroscience community, so papers must be both technically rigorous and broadly significant; a study with impact only in a narrow model-system subfield faces heavy triage.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Cell Press site or submission system.

## When to trigger

- The author names Neuron as the target venue.
- A neuroscience study spanning cellular/circuit/systems levels is choosing between Neuron, Nature Neuroscience, or Cell.
- A computational or systems-neuroscience paper needs to assess whether its biological insight meets the bar beyond methodological novelty.
- The author needs Neuron's desk-reject triggers and alternative venue options.

## Scope & topic fit

- Synaptic transmission, plasticity, and circuit-level computation: mechanism from molecules to neural circuit dynamics.
- Neural circuit dissection — optogenetics, chemogenetics, in vivo electrophysiology, calcium imaging — where the circuit-to-behavior link is established, not merely implied.
- Sensory, motor, and cognitive systems studies when the computational or mechanistic principle is the advance, not a description of anatomy or response properties.
- Molecular neuroscience: neurodevelopment, glia biology, axon guidance, neuronal identity specification — when linked to circuit function or disease mechanism.
- Neurological and psychiatric disease mechanisms at the circuit or cellular level: synaptic pathology, network dysfunction, neurodegeneration mechanism. Clinical data can be submitted as a Case study (under 4,000 words, at most 4 figures and/or tables), which should give insight into the cause of a neurological or psychiatric disease or show that an innovative therapeutic strategy works; work that shows a brain region's function through a subject with a well-defined lesion may also qualify (search rendering of the article-types page, 2026-12-28).
- Computational and theoretical neuroscience when the model makes testable predictions validated in biological data.

## Method & evidence bar

- Neuron says it embraces work that integrates biophysical, cellular, developmental, and molecular approaches with a systems approach. So anchor a molecular/cellular study to circuit or behavioral relevance, and tie a behavioral study to a circuit or cellular substrate.
- For circuit and mechanism claims, plan a causal intervention: optogenetic or chemogenetic manipulation, genetic perturbation, or pharmacological intervention combined with behavioral or physiological readout; correlation-only circuits studies face skepticism.
- Large-scale recordings (Neuropixels, two-photon population imaging) must deliver a conceptual insight about neural computation, not only a data catalogue.
- Reproducibility across animals/subjects and across experimental conditions; sample sizes sufficient for the statistical inference claimed.
- STAR Methods required; data and code availability (analysis pipelines, custom MATLAB/Python code, raw electrophysiology data to public repositories).
- Human neuroscience (fMRI, EEG, lesion) must be carefully powered and mechanistically interpreted; large N alone is not a Neuron advance.

## Structure & house style

- STAR Methods mandatory; key resources table covering antibodies, mouse lines, viral constructs, software/analysis code.
- Declarative title stating the circuit, cell type, mechanism, or computation discovered; avoid descriptive or question titles.
- Summary: one unstructured paragraph of 150 words or fewer; Highlights and an eTOC blurb are supplied with the final files.
- Main figures should be organized as a conceptual progression: establish the behavioral or physiological phenomenon, identify the circuit/cellular basis, perturb causally, explain mechanistically.
- A graphical abstract is optional.
- The introduction grounds the study in the neuroscience conceptual question — not a disease burden statistic — and closes with an explicit statement of what the paper establishes.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.cell.com/neuron/information-for-authors (cell.com refuses automated reads of this page; read 2026-12-27 as an archive snapshot of 2025-08-05, plus a search rendering of https://www.cell.com/neuron/information-for-authors/article-types).
- Verified essentials (from the Final File Requirements PDF, URL time stamp 2026-09-22, https://www.cell.com/pb-assets/journals/EM/MasterFFCs/NEURONFFC-1790092541750.pdf, read directly 2026-12-27):
  - Article: no more than 7,000 words and 8 figures and/or tables. Report: 4,000 words and 4. STAR Methods, references, and supplemental video and Excel table legends are excluded from the count.
  - Required sections: Resource Availability (Lead Contact, Materials Availability, Data and Code Availability), Author Contributions, Declaration of Interests, STAR Methods with a Key Resources Table; a generative-AI declaration if AI was used in writing.
  - Final files add 3-4 Highlights (85 characters each) and an eTOC blurb (50 words or fewer). Do not use "new" or "novel" as priority claims.
  - Search renderings of official pages: NeuroResource follows the 7,000-word / 8-item limit; the open-access charge was listed at USD 10,400. Review is single-anonymous, the Cell Press standard; only One Earth and Immunity are named as offering a double-anonymous option (https://www.cell.com/information-for-authors/after-you-submit, archive snapshot of 2025-08-05).
- Re-check article types (Article, Report, NeuroResource, and Case study for primary work; Review, Perspective, Primer, NeuroView, and others), length and figure limits, and supplemental policy.
- Confirm STAR Methods and key resources table requirements.
- Re-check animal ethics (IACUC/equivalent) and human-subjects (IRB/equivalent) approval and consent documentation.
- Verify electrophysiology and imaging raw-data deposition requirements (e.g., DANDI Archive, Zenodo, institutional repositories).
- Re-check competing-interests, funding, author-contribution, and AI-use disclosure requirements.
- Confirm preprint policy and open-access/license options.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the neural circuit, cellular, or molecular mechanism established and its significance for neuroscience.
- [ ] The advance integrates at least two levels of analysis (molecular-cellular, cellular-circuit, circuit-behavior).
- [ ] Causal intervention (optogenetics, genetics, pharmacology) supports any mechanistic claim; in theoretical or human work, tested predictions or converging evidence do that job.
- [ ] STAR Methods, key resources table, and data/code repositories are prepared.
- [ ] The framing positions the advance against the mechanistic neuroscience literature, not disease incidence or clinical need.
- [ ] Statistical power and reproducibility across animals are explicitly justified.

## Common desk-reject triggers

- A purely descriptive anatomy or transcriptomics study that maps cell types or connectivity without establishing a functional principle.
- Circuit study that identifies a correlation between neural activity and behavior but lacks causal intervention.
- Exclusively molecular/cellular study in a neuronal context with no connection to circuit function, animal behavior, or disease mechanism.
- Clinical neuroscience or neuroimaging study without a mechanistic neural circuit or cellular anchor, unless it fits the Case study format.
- Methods or tool paper submitted as a regular Article when the advance is the technology rather than the neuroscience insight — use Neuron's NeuroResource format (technology, methods, and resources) or consider `nature-methods`.

## Re-routing decision

- Equally strong conceptual advance that sits at one level of analysis → `nature-neuroscience` (covers all scales of neuroscience, with the same need to matter beyond one subfield).
- Paradigm-shifting advance spanning neuroscience and a broader biological question → `cell` or `science`.
- Technically excellent circuits or imaging method as the primary advance → Neuron's own NeuroResource format, or `nature-methods`.
- Solid mechanistic study that Neuron does not take → `elife`, `plos-biology` (which also asks for a substantial advance), Journal of Neuroscience, or Current Biology (`current-biology`).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Neuron
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the multi-level mechanism + causal intervention clear Neuron's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type/length / STAR Methods / animal & human ethics / data-code deposition>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
