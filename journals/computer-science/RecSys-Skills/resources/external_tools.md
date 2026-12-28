# External Tools - RecSys

Access date: 2026-07-09; official pages re-checked 2026-12-27 (RecSys 2027 Main Track call live)

Use these tools after reopening the current RecSys cycle pages. RecSys rules can change by
year: 2026 changed the track lineup (no LBR, new R&P Notes) and 2027 changed the AI-disclosure,
preprint and reviewer-nomination rules. Verify before relying on any number.

**Access note:** the RecSys 2026 and 2027 home and call pages loaded directly on 2026-12-27. The
Best Paper, ACM Digital Library and dblp links date from 2026-07-09, when they were confirmed
through search renderings. Open them yourself before a deadline-sensitive decision.

## Official workflow

- RecSys 2027 home (Honolulu): https://recsys.acm.org/recsys27/
- RecSys 2027 Call for Contributions (Main Track only so far): https://recsys.acm.org/recsys27/call/
- RecSys 2026 home (Minneapolis, history): https://recsys.acm.org/recsys26/
- RecSys 2026 Call for Contributions (latest for the non-Main tracks): https://recsys.acm.org/recsys26/call/
- RecSys 2026 committees: https://recsys.acm.org/recsys26/committees/
- RecSys series home and steering committee: https://recsys.acm.org/
- RecSys Best Paper Awards: https://recsys.acm.org/best-papers/
- ACM Digital Library RecSys proceedings: search "ACM Conference on Recommender Systems" at https://dl.acm.org/
- dblp series index: https://dblp.org/db/conf/recsys/

## Author-side checks

- EasyChair account, conflicts, title, abstract, topic areas, and the final ordered author list
  before the abstract deadline (April 1, 2027 AoE for the Main Track); one co-author designated as
  reviewer by the paper deadline (April 8, 2027 AoE).
- Current ACM two-column template, the correct content-page budget for your paper type (long /
  short / Reproducibility / Industry / Resource), and the reference-page
  and appendix-inside-budget rules.
- Anonymous PDF: no names, affiliations, first-person self-citations (cite your own work in the
  third person), acknowledgements, funding lines, or identifying metadata; an anonymized repository link if you provide code or data.
- Reproducibility signals: dataset versions, split protocol, tuned baselines, seeds, and the
  anonymous artifact link that the Reproducibility Track expects.
- AI use in the research described in the methods section (2027 rule); every reference checked to
  exist.
- Clarification text (500 characters), camera-ready ACM rights form, TAPS, recorded video, registration, and presentation
  obligations for accepted papers.

## RecSys-native evaluation and reproduction frameworks

Unlike information-retrieval toolchains, RecSys reproduction work usually runs on recommender
libraries. Naming one and pinning its version removes a whole class of reviewer doubt:

- Elliot, RecBole, LensKit, Cornac, RecPack, and ReChorus for offline top-N pipelines.
- `ir_measures` / standard ranking scorers for nDCG, Recall, MAP, and MRR, with the cutoff and
  whether metrics are full-ranking or sampled recorded.
- Off-policy evaluation utilities (IPS / SNIPS / doubly-robust estimators) when the claim is
  about logged bandit feedback rather than a static test split.

## Do not infer

- Do not infer 2027 dates for the Reproducibility, Industry, Resource, R&P Notes or Demo tracks from
  RecSys 2026 or from the 2027 Main Track.
- Do not assume the LBR track still exists, that R&P Notes or Past-Present-Future papers will recur,
  or that non-Main page budgets carry forward without reopening the current CFP.
- If official pages disagree, treat the newest CFP, committee announcement, or direct chair
  communication as controlling and record the conflict.
