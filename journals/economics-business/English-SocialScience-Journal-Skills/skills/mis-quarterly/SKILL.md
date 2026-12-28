---
name: mis-quarterly
description: Use when targeting MIS Quarterly (MISQ) or deciding whether an information-systems behavioral / design-science / economics-of-IS manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# MIS Quarterly (mis-quarterly)

## Journal positioning

MIS Quarterly is the premier journal of the information-systems discipline and one of the eleven journals on the AIS Senior Scholars' List of Premier Journals (the former "Basket of eight", expanded in 2023; https://aisnet.org/research/seniorscholarsbasket/, read 2026-12-27). It publishes research that contributes to knowledge and theory about the development, use, management, and impact of information systems, across the field's main research traditions — behavioral, design-science, economics-of-IS, and organizational. The defining test is an *IS contribution*: a paper must advance IS theory or knowledge, not merely apply a method. A pure machine-learning benchmark with no IS-theoretic contribution does not fit. The readership is the global IS research community.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the MISQ / AIS site and the editorial submission system.

## When to trigger

- The author names MISQ (or the AIS Senior Scholars' List) as the target venue.
- A behavioral, design-science, or economics-of-IS paper needs the field's flagship home.
- An analytics or ML paper using IS data needs re-framing around an IS theoretical contribution — or re-routing if there is none.
- The author needs MISQ's desk-reject risks and a credible AIS-list / INFORMS alternative list before submitting.

## Scope & topic fit

- Behavioral IS: technology adoption and use, IS and individuals/teams/organizations, IT and work, digital behavior.
- Design science: novel IT artifacts, design theories, and evaluated systems with prescriptive knowledge contributions.
- Economics of IS: IT business value, platforms, digital markets, network effects, and the economics of digital goods.
- IS management and strategy; the societal and organizational impacts of information technology.

## Method & evidence bar

- An explicit IS contribution to theory or knowledge is mandatory; the method (survey/SEM, experiment, econometrics, design-science, qualitative, computational/ML) serves that contribution.
- Behavioral work needs validated constructs, sound measurement, attention to common-method bias, and adequate power.
- Design-science work needs a clearly articulated artifact, design principles/theory, and rigorous evaluation per established DSR guidelines.
- Econometric/analytics work needs credible identification or a defensible model and must yield IS insight, not just predictive accuracy.

## Structure & house style

- The front end frames an IS problem and an explicit theoretical or design contribution; the "so what for IS" is answered early.
- Theory development is substantial; methods are transparent; appendices carry instruments, proofs, or design details but count toward the page cap, and supplementary material outside it is discouraged and not reviewed.
- MISQ values writing quality and a clear arc from theory to evidence to contribution.
- The discussion states contributions to IS theory and to practice, with boundary conditions.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://misq.umn.edu/pages/submission_guidelines (the live page refuses automated reads; checked 2026-11-24 as recorded in the depth pack's source map, and again 2026-12-27 against an archive snapshot of 2026-12-16; fee and transparency rules from https://misq.umn.edu/pages/publication_policies).
- Verified essentials, as of that date:
  - Page caps count everything (text, tables, figures, references, appendices), and over-length papers are returned: Research Article 55, Research Note 30, Methods Article 55, Theory Development 55, Theory-Generative Research Synthesis 65, Issues and Opinions 30; Research Commentary 30, by invitation.
  - Double-anonymous review; first page carries title, abstract and 5-10 keywords; APA 7th edition; Times New Roman 12-point, double-spaced.
  - A Transparency Commitment is uploaded at submission; final acceptance depends on review of the transparency materials.
  - Submit through ScholarOne; no submission fee.
- For the full workflow install `misq-skills`.
- Not found on the pages read: an abstract word limit and a MISQ-specific generative-AI policy.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the IS contribution — what the field now knows or can now design that it could not before.
- [ ] The contribution is stated as IS theory / design knowledge / mechanism, not as predictive accuracy or significance.
- [ ] Method matches the genre (behavioral / DSR / econometric) and meets that genre's rigor standards.
- [ ] Constructs/artifacts are validated/evaluated; identification or measurement concerns are addressed.
- [ ] Length, abstract, anonymization, references, and the Transparency Commitment match the current MISQ guide.

## Common desk-reject triggers

- A machine-learning benchmark or analytics application with no IS theoretical contribution.
- A behavioral paper with weak constructs, common-method bias, or a borrowed model with no IS advance.
- A design-science paper with an artifact but no design theory or rigorous evaluation.
- A paper that is really a CS, marketing, or economics paper wearing IS clothing.

## Re-routing decision

- Rigorous IS with a quantitative/economic emphasis and an INFORMS audience → `information-systems-research`.
- Management-of-IS, IT business value, IS strategy → `journal-of-management-information-systems`.
- Theory-rich, methodologically broad IS for the AIS flagship → `journal-of-the-association-for-information-systems`.
- Computational/algorithmic or ML-for-OR contribution with no IS theory → `informs-journal-on-computing`; broad quantitative management → `management-science` (IS department).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] MIS Quarterly
[Topic tags] <2–3 closest topics + genre: behavioral/DSR/econ-of-IS>
[Method/evidence] <is there a genuine IS contribution at MISQ's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission category and page cap / blinding / Transparency Commitment / data-code>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
