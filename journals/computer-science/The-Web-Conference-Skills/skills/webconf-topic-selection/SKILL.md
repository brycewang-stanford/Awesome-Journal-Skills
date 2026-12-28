---
name: webconf-topic-selection
description: Use when deciding whether a project belongs at the Web Conference (WWW) at all, which of the twelve WWW 2027 research tracks should review it, whether the short-paper, industry or resource lane fits better, and when the work should instead route to WSDM, SIGIR, CIKM, KDD, ICWSM, WebSci, or an ML flagship.
---

# Web Conference Topic Selection

Two decisions, in order: **is the work web-native**, and **which track's reviewer
pool should judge it**. Both are made by the authors, both are effectively
irreversible at the deadline, and the second is as consequential as the first
because the venue reviews inside tracks.

## Decision 1: the web-nativeness test

Ask: *if the Web's specific structure disappeared, would this contribution still
make sense?* Web-native work depends on at least one of: open hypertext and link
structure; platform mechanics and incentives; live, adversarial, user-generated
content; web-scale heterogeneity; or the socio-technical coupling of users and
algorithms. A generic model that merely *evaluates* on a web dataset fails the
test — the dataset is swappable, so an ML venue's pool serves it better.

```text
Web-native?                                  -> route
  Contribution needs link/platform/user      -> Web Conference candidate; go to
  structure to exist                            Decision 2
  Contribution is a general method; web      -> NeurIPS/ICML/ICLR or KDD, cite
  data is one evaluation among many             web results as evidence
  Contribution is about people/society,      -> ICWSM or WebSci if measurement/
  computation is instrumental                   interdisciplinarity dominates
  Contribution is retrieval effectiveness    -> SIGIR first; Web Conference if the
  per se                                        open-web setting changes the problem
  Contribution is mining methodology with    -> WSDM (methods-first) or KDD
  modest web specificity                        (mining/deployment-first)
  Contribution is a deployed web system's   -> Web Conference Industry track, not
  practice lessons                              the research tracks
```

## Decision 2: track fit (2027 lineup)

The twelve WWW 2027 research tracks, with the question each pool is primed to ask:

| Track (2027) | The pool's primary question |
|---|---|
| Brave New Ideas for the Future of the Web | Is the idea genuinely new, *and* backed by some evidence or analysis? |
| Web Economics and Digital Society | Are incentives/welfare modeled, not just predicted? |
| Graph Algorithms and Modeling for the Web | Does the graph method respect web-graph properties? |
| Responsible Web | Are harms, fairness, or governance the *contribution*? |
| Search, Recommendation, and Retrieval-Augmented AI | What beats strong current retrieval/recommendation/RAG baselines? |
| Security and Privacy | Is there a real threat model and adversary? |
| Semantics and Knowledge | Does it advance KGs/ontologies/structured data on the web? |
| Social Networks and Social Media | Is the social measurement or model construct-valid? |
| Web Infrastructure and Agentic Systems | Does it hold under realistic load/deployment? |
| User Modeling, Personalization and Agentic Web Users | Is the claim about users (or agents acting for them) valid and leak-free? |
| Web Mining, Multimedia and Multilingual Content Analysis | Is the extracted signal novel and robust at scale? |
| Evaluation, Human Computation, and Resources | Is the method, crowd study or resource useful, documented and available? |

The 2027 re-cut moved recommendation out of the user-modeling track into the search
track, and human computation out of the economics track into the evaluation track. The
question column is this pack's reading of each scope, not official wording.

Tie-breaks: pick the track whose *evidence you actually have*, not whose name
flatters the abstract. A paper on how people delegate to a recommender agent, with a
user study but no ranking-baseline sweep, survives better in "User Modeling ..." than
in "Search, Recommendation, and Retrieval-Augmented AI." Track names are re-cut most editions —
confirm the current list before deciding, and remember the 2027 cap: at most 7
long and 7 short submissions per author.

## Lane selection inside the venue

- **Full research paper** (8+refs+appendix ≤ 12 pages): a complete evidence
  program. The default.
- **Short paper** (4 pages incl. references and appendix; double-blind in 2027): one
  sharp idea with focused evidence; the later deadline (three weeks after the long
  papers in 2027) is a schedule fact, not a quality discount.
- **Resource Track** (2027; 4 pages, named authors, Companion Proceedings): a dataset,
  tool or service with a license, documentation and a working access link.
- **Industry track**: deployment truth over methodological novelty; submitted through
  the same OpenReview long/short forms in 2027 with "Industry Paper" set to Yes.
- Web4Good, a 2026 special track, is **not** part of 2027.
- **Workshops** (companion proceedings): early-stage or community-building work.

## The two chronic misroutes

1. **The dressed-up ML paper**: a general architecture with WWW formatting and one
   web dataset. Track panels detect it with the swappability question, and the
   review that follows ("better suited to a specialized venue") wastes a year.
   Route it to the ML flagship and cite the web experiment as evidence there.
2. **The homeless interdisciplinary paper**: strong social-science finding, thin
   computational novelty, submitted to a methods-leaning track. It needed
   "Social Networks and Social Media" (measurement-tolerant) or ICWSM. The fix is
   pool choice, not more models.

## Boundary cases of the current era

- **LLM/RAG papers.** The 2027 "Search, Recommendation, and Retrieval-Augmented AI"
  track names LLMs, RAG and agentic search, so LLM work is welcome — *when the Web is load-bearing*: retrieval
  over live/adversarial corpora, LLM-generated content polluting web ecosystems,
  agents navigating real sites. An LLM fine-tuning method evaluated on static QA
  benchmarks remains an ML-venue paper wearing a web costume.
- **Dataset and benchmark contributions.** In 2027 there are two homes: the
  "Evaluation, Human Computation, and Resources" research track (full review as a
  long or short paper) and the separate 4-page Resource Track (Companion
  Proceedings). Choose the first when the paper also carries a research claim.
- **Web3/blockchain, WoT, and mobile.** In 2027 these live inside "Web Infrastructure
  and Agentic Systems", "Security and Privacy" and "Web Economics and Digital Society" rather than as
  standalone tracks — evidence expectations follow the host track, not the
  subfield's own conferences.
- **Ethics-centered work.** If harms analysis is the contribution, "Responsible
  Web" is the pool primed for it; if harms are one section of a methods paper,
  stay in the methods track and let the ethics paragraph do its job.

## Commitment checklist

- [ ] One-sentence web-native mechanism written (it becomes page 1 —
      `webconf-writing-style`).
- [ ] Track chosen by evidence held; second-choice track named in case the lineup
      changes at the portal.
- [ ] Lane chosen (long/short/industry/resource/workshop) with the calendar
      (`webconf-workflow`) in view.
- [ ] Per-author submission counts across the team checked against the cap.
- [ ] The nearest sibling-venue alternative named, so the team knows its plan B.

## Output format

```text
[Web-native] yes: <mechanism> / no: <reroute target>
[Track] <primary> (evidence basis); fallback <secondary>
[Lane] long / short / industry / resource / workshop
[Misroute risks] <dressed-up ML / homeless interdisciplinary / track mismatch>
[Plan B] <sibling venue + what reframing it would need>
```
