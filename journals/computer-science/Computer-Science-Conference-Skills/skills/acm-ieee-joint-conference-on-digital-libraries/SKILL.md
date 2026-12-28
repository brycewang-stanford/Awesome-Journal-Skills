---
name: acm-ieee-joint-conference-on-digital-libraries
description: Use when targeting ACM/IEEE Joint Conference on Digital Libraries (JCDL) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for digital libraries.
---

# ACM/IEEE Joint Conference on Digital Libraries (JCDL)

## Conference positioning

JCDL is the annual digital-libraries conference sponsored by ACM and the IEEE Computer Society, covering digital libraries, archives, scholarly communication, metadata, preservation, and information access. It rewards a digital-library paper with collection, metadata, access, or preservation contribution. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names JCDL / ACM/IEEE Joint Conference on Digital Libraries as the target venue.
- A manuscript in digital libraries needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, reproducibility, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: digital libraries, archives, scholarly communication, metadata, preservation, and information access.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to JCDL's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the 2026 call welcomes computer science, information science, library science, social science, and cultural heritage together, so explain both the technical method and the library or archive problem to readers from the other side.
- Contribution hook to foreground: show how the work advances "managing, accessing, analyzing, and curating digital collections". The 2026 call wants appropriate evaluation in empirical papers and clear reasoning or formal analysis in theoretical ones.
- Scope vocabulary to use naturally in the abstract and introduction: digital libraries, archives, scholarly communication, metadata, preservation, and information access.
- Official anchor domain: www.jcdl.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to JCDL when the contribution is digital libraries, scholarly information systems,
  metadata, curation, preservation, search, or user behavior in digital collections.
- Compare SIGIR/ECIR for retrieval algorithms, CIKM for broader information/knowledge
  management, and CSCW/CHI when social or user-study contribution dominates.

## What distinguishes this venue from its closest siblings

- **What JCDL is.** The **ACM/IEEE Joint Conference on Digital Libraries** — digital libraries, archiving, metadata, scholarly infrastructure.
- **vs SIGIR / ECIR.** Those are core IR; JCDL is library/curation/infrastructure-centered (retrieval is one part).
- **vs ISWC / K-CAP.** ISWC is semantic web/knowledge graphs; route preservation/collection work to JCDL.

## Method & evidence bar

- Evaluate on real collections, repositories, or user communities, and use more than one when the claim is broad; compare with the current practice of the library or archive as well as with recent methods.
- For metadata extraction, linking, or enrichment, report precision and recall against expert-made records and analyze errors by document type, period, or language.
- For LLM or generative-AI components, check invented or altered metadata, test-data leakage, and the effect on provenance; the JCDL 2026 call wants AI used in the research described in the methods section.
- For released collections, document selection, digitization quality, rights and licensing, and the preservation plan.
- For JCDL, the evidence must support the venue-specific signature: a digital-library paper with collection, metadata, access, or preservation contribution.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the collection, user need, or digital-library task before the model or system name.
- Show sample records or searches next to the measured error they illustrate.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers, JCDL 2026 (Dallas, October 13-16, 2026; latest published call): https://2026.jcdl.org/call-for-papers/ (read 2026-12-27; series page https://www.jcdl.org/).
- Edition status: JCDL 2026 has met, and no JCDL 2027 call, host or date was announced; on 2026-12-27 the series page was still soliciting proposals to host 2027 and later. Timing moves a lot (December in 2024 and 2025, October in 2026), so do not project deadlines.
- Verified essentials, JCDL 2026, as of that date:
  - Full research papers up to 10 pages and short papers up to 4 pages, both excluding references, in the ACM two-column `sigconf` format.
  - Double-blind review; reproducibility is considered, and a brief reproducibility statement is encouraged. Share code and data through anonymous hosting. Work with human participants needs a statement on ethics approval.
  - AI used in the research must be described in the methods section; the author list is frozen at the submission deadline.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, whether authors may respond to reviews (the 2026 call describes no response phase), and camera-ready requirements.
- Portal: EasyChair for JCDL 2026; confirm it again when the next call opens.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at JCDL, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle digital libraries papers and explains the technical delta.
- [ ] The paper satisfies the current template and anonymity rules and carries the AI-use description and any ethics-approval statement.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A generic model paper that uses a document collection only as test data, with no collection, metadata, access, or preservation contribution.
- A collection or tool described without rights, licensing, or sustainability information.
- General claims about digital libraries drawn from a single narrow collection.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving JCDL reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `acm-sigir-conference-on-research-and-development-in-information-retrieval` or `european-conference-on-information-retrieval` for retrieval methods, `acm-sigir-conference-on-human-information-interaction-and-retrieval` for search behavior, `international-semantic-web-conference` for knowledge graphs, and `acm-international-conference-on-information-and-knowledge-management` for general information management.

In scope but too small for a full paper: a JCDL short paper, poster, or demo. In scope but off-cycle: TPDL (Theory and Practice of Digital Libraries), the closest sibling conference, which is not in this bundle.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM/IEEE Joint Conference on Digital Libraries (JCDL)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / reproducibility / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
