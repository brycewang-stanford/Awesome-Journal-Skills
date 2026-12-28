---
name: mining-software-repositories
description: Use when targeting Mining Software Repositories (MSR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for software analytics.
---

# Mining Software Repositories (MSR)

## Conference positioning

Mining Software Repositories (MSR) is the annual conference on data science for software engineering, co-located with ICSE in 2027. It covers software repository mining, developer behavior, empirical methods, datasets, and mining tools. It rewards careful dataset construction, explicit validity threats, and a reproducible mining workflow. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names MSR / Mining Software Repositories as the target venue.
- A manuscript in software repository mining needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: software repository mining, developer behavior, empirical methods, datasets, and mining tools.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to MSR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: short work-in-progress papers are read differently. They should raise controversial issues or thought-provoking ideas that are not yet fully developed, and reviewers expect a less extensive evaluation.
- Contribution hook to foreground: a significant contribution in which software data plays a central role, judged on soundness, relevance, novelty, presentation, and replicability. Well-motivated replications are welcome.
- Official anchor domain: www.msrconf.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in software
  analytics and the author can say why MSR reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `ieee-acm-international-conference-on-automated-software-engineering` (ASE), `acm-sigsoft-international-symposium-on-software-testing-and-analysis` (ISSTA), `ieee-international-conference-on-software-analysis-evolution-and-reengineering` (SANER), `international-symposium-on-empirical-software-engineering-and-measurement` (ESEM). Break ties by contribution type, evidence shape,
  reviewer community, and the current official CFP from www.msrconf.org.

## What distinguishes this venue from its closest siblings

- **What MSR is.** The conference on **Mining Software Repositories** — empirical SE from version-control, issue-tracker, and code data.
- **vs ICSE / FSE.** ICSE/FSE cover all of SE; MSR is the data-mining-of-software-artifacts venue (often co-located with ICSE).
- **vs SANER / ICSME.** Those are analysis/maintenance; MSR centers repository-data empirical studies.

## MSR-specific routing detail

- Prefer MSR when the contribution mines software repositories: commits, issues, pull requests, CI logs, dependencies, developer behavior, or repository-derived datasets.
- Route studies whose empirical design, rather than mined data, is the contribution to ESEM, software maintenance/evolution claims to ICSME/SANER when mining is only evidence, and testing/analysis tools to ISSTA.
- MSR evidence should show repository sampling, data cleaning, construct validity, replication package, developer relevance, and limits of observational inference.

## Method & evidence bar

- Use real repository data (code, commits, issues, reviews, builds, or communication) and justify how projects were selected and filtered.
- For tools, report usability, scalability, false positives/negatives, and reproducible artifact details.
- Validate mined labels and heuristics on a checked sample, and foreground validity threats.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the software-engineering or language problem in terms of its consequence for developers, projects, or tools.
- State the research questions early and tie each result to one of them.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://2027.msrconf.org/track/msr-2027-technical-papers (read 2026-12-27). MSR 2027, the 24th edition, is April 26-27, 2027 in Dublin, co-located with ICSE 2027.
- **Submissions for 2027 are closed:** abstract October 20 and paper October 23, 2026; notification January 8, 2027. Use the rules below as a baseline for 2028.
- **Length:** full papers up to 10 pages including figures, tables, and appendices, plus 2 pages of references; short work-in-progress papers up to 4 plus 1. One extra page at camera-ready. IEEE conference format in 2027 (2026 used the ACM format).
- **Review:** double-anonymous on HotCRP, with early rejection and an author-response period; replicability is a scored criterion.
- **Required statements:** a data-availability statement, with the reason if data cannot be shared, and disclosure of generative-AI content in the acknowledgments. Fabricated references may be desk-rejected.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal and template for the target edition; MSR 2026 used the ACM format and MSR 2027 the IEEE format.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at MSR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle software analytics papers and explains the technical delta.
- [ ] The submission meets the current official rules on template, length, and anonymity, and has the data-availability statement and any generative-AI disclosure.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy or convenience samples with no evidence on real repositories.
- Tool paper without artifact clarity or comparison to current systems.
- Empirical claims without validity analysis or reproducible data pipeline.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving MSR reviewers too little technical or empirical substance.

## Re-routing decision

Inside MSR, an idea still in progress fits a short paper, a dataset or tool the Data and Tool Showcase, and a study not yet run the Registered Reports track. Realistic alternatives of similar or broader scope are `ieee-international-conference-on-software-analysis-evolution-and-reengineering` and `ieee-international-conference-on-software-maintenance-and-evolution` for evolution and maintenance, and `international-symposium-on-empirical-software-engineering-and-measurement` for empirical design. `international-conference-on-software-engineering` and `acm-international-conference-on-the-foundations-of-software-engineering` are more selective: choose them when the finding matters to software engineering at large, not as a fallback.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Mining Software Repositories (MSR)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
