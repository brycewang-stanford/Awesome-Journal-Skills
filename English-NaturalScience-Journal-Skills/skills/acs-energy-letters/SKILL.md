---
name: acs-energy-letters
description: Use when targeting ACS Energy Letters (ACS Energy Lett.) or deciding whether a short-format energy manuscript fits this high-impact ACS venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# ACS Energy Letters (acs-energy-letters)

## Journal positioning

ACS Energy Letters is an American Chemical Society journal dedicated to short-format, high-impact research across energy science: photovoltaics (especially perovskite, organic, and emerging solar cells), batteries and electrochemical storage, fuel cells, electrocatalysis and photoelectrochemistry, and energy conversion. Its defining character is urgency plus selectivity: papers are concise Letters that report a timely, significant advance of broad interest, and brevity is enforced to keep each paper focused on a single important result. The journal rewards work that is novel, of immediate community relevance, and rigorous enough to be trusted at the frontier — not incremental optimization or comprehensive studies that belong in full-length venues. Readership is the broad energy-research community across chemistry, materials, and devices. This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the ACS Energy Letters site.

## When to trigger

- The author names ACS Energy Letters as the target for a concise, high-impact energy result with immediate community relevance.
- A manuscript reports a timely, significant single advance in photovoltaics, batteries, fuel cells, or electrocatalysis, and the author is choosing between this venue and Joule, Energy & Environmental Science, or Advanced Energy Materials.
- A paper is short and urgent rather than comprehensive, and the author needs to decide between a Letter here and a full-length article elsewhere.
- The author needs the journal's brevity, novelty, and rigor bar plus desk-reject criteria before submission.

## Scope & topic fit

- Photovoltaics: perovskite, organic, quantum-dot, and emerging solar cells where a concise advance raises efficiency, stability, or understanding of a key loss mechanism.
- Batteries and electrochemical storage: electrode, electrolyte, and interface advances for Li-ion, Li-metal, Na-ion, solid-state, and beyond-Li systems, reported as a single significant result.
- Electrocatalysis and photoelectrochemistry: HER, OER, ORR, CO2/N2 reduction, and water splitting where activity, selectivity, or mechanism advances meaningfully.
- Fuel cells and electrolyzers: catalyst, membrane, and electrode advances with frontier-relevant performance or insight.
- Mechanistic and operando studies that resolve an important energy question concisely (degradation, ion transport, interfacial chemistry).
- Emerging energy concepts and timely perspectives where novelty and community relevance are high.

## Method & evidence bar

- The single significant advance and its energy relevance must be stated in one or two sentences; a paper that cannot justify urgency and broad interest is misfit for a Letter.
- Despite brevity, rigor is non-negotiable: key metrics (efficiency, capacity, rate, stability, overpotential, Faradaic efficiency) reported with conditions, uncertainty, and comparison to the best literature.
- Frontier efficiency or capacity claims require certification or independent cross-check and reproducibility statistics across multiple devices/cells.
- Device and electrochemical testing must follow field-appropriate protocols: stated areas, loadings, current densities, cycling windows, and meaningful stability durations.
- Mechanistic or operando evidence is expected when the claim is about why a system behaves as reported, not only that it performs.
- The main-text methods section and Supporting Information together must contain full methods and the additional data needed to trust the concise main-text claims; raw data should be reproducible.

## Structure & house style

- Letters are limited to 2,500 words or the equivalent, with 3–4 figures and 1–2 schemes; the main text runs without "Introduction" or "Results" headers.
- The main text is dense and result-driven from the first paragraph; background is minimal, and the advance and its significance are stated immediately.
- Figures must be efficient: each carries a single key result, with performance plots enabling direct comparison to literature benchmarks.
- An Experimental and/or Computational Methods section, with its own header, closes the main text; extended characterization, analyses, and figures belong in the Supporting Information. The Letter must stand alone scientifically.
- Authors can submit Letters and Energy Express articles (breakthrough preliminary findings) directly. Perspectives, Reviews, Focus Reviews, Viewpoints, and Energy Focus pieces are by invitation only, though Perspective proposals can be emailed to the editorial office.
- Claims of record or "high" performance must be explicitly benchmarked against the state of the art.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://researcher-resources.acs.org/publish/author_guidelines?coden=aelccp (read 2026-12-27; page dated 2026-12-18).
- Verified essentials, as of that date:
  - Letter: 2,500 words or the equivalent; abstract under 150 words. Energy Express: about 1,000 words, at most two graphics and 15 references, a 1–2 sentence abstract, and a cover-letter case for rapid publication.
  - Titles avoid words such as "First", "Novel", "Facile", and "Highly Efficient"; a TOC graphic (2 in. high × 3 in. wide) is required.
  - The cover letter lists every author's full name and position and explains significance; the corresponding author must be a senior author, not a student.
  - Preprints are allowed but must be disclosed in the cover letter, and the journal recommends checking with the editorial office before posting. AI use for text or images disclosed in the Acknowledgments (fuller detail in Methods for substantial use).
- Re-check data-availability, device-testing, and efficiency-certification requirements for the relevant energy area.
- Re-check competing-interests and funding disclosure requirements.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence — the single significant advance, why it is timely, and why it is of broad energy-community interest.
- [ ] The result fits within the Letter word and figure limits without cutting the rigor needed to trust it.
- [ ] Key metrics are reported with conditions, uncertainty, and comparison to the best literature.
- [ ] Frontier claims have certification/independent cross-check and reproducibility statistics across multiple cells/devices.
- [ ] A methods section closes the main text, extended methods and data are in the Supporting Information, and the Letter stands alone scientifically.
- [ ] The paper is positioned against recent ACS Energy Letters / Joule / EES work on this question.

## Common desk-reject triggers

- Incremental optimization or a comprehensive study with no single timely, broadly significant advance — better suited to a full-length venue.
- A performance claim compared only to the authors' baseline, without benchmarking against state-of-the-art literature.
- A frontier efficiency or capacity claim with no certification, cross-check, or reproducibility statistics.
- Device/electrochemical data reported without conditions (areas, loadings, current densities, stability), preventing fair comparison.
- A paper exceeding the Letter limits or whose scope is too broad and procedural for the short format.

## Re-routing decision

- System-level energy science with techno-economic, scale-up, or sustainability framing: `joule`.
- Energy-and-environment scope broader than a single concise advance (analysis, devices, sustainability): `energy-and-environmental-science`.
- Comprehensive, full-length energy-materials study with extensive characterization: `advanced-energy-materials`.
- If the advance is materials-functional but not energy-urgent: `advanced-functional-materials` or another full-length functional-materials venue.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACS Energy Letters
[Topic tags] <2–3 closest topics>
[Method/evidence] <is there a single timely, broadly significant advance, rigorously supported and benchmarked within the Letter format?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <Letter word/figure limits / device-testing & certification / data-availability / disclosure / preprint policy>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
