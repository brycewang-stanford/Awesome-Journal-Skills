---
name: ijcai-topic-selection
description: Use when deciding whether an AI project is a strong IJCAI or IJCAI-ECAI fit, comparing main track versus special tracks, survey papers, AIJ/JAIR expedited-publication potential, or alternative AI venues such as NeurIPS, ICML, ICLR, AAAI, AISTATS, UAI, COLT, KDD, CVPR, ACL, or ICRA.
---

# IJCAI Topic Selection

Use this before writing. IJCAI main-track submissions should report significant, original,
previously unpublished AI results with broad relevance to the AI community.

## Fit test

- Ask whether the paper advances an AI problem, AI technique, AI application domain, or
  cross-disciplinary AI boundary rather than only reporting an application result.
- Prefer IJCAI when the contribution is broadly AI-facing, technically complete in a compact
  format, and can survive a two-phase review process with limited response leverage.
- Consider the four IJCAI 2027 special tracks (AI4Science; AI and Health; AI, the Arts and
  Creativity; AI for Social Good) when the venue-specific framing is stronger than a general main-track
  frame. They have no author response and need no reciprocal reviewer; AI4Science and AI and
  Health state that out-of-scope papers cannot be transferred to the main track. AI for Social
  Good requires documented collaboration with stakeholders and domain experts in the main text and
  rejects papers without it.
- The IJCAI 2027 CFP lists no Survey Track (earlier editions had one). Route a survey elsewhere
  unless a separate call appears.
- Route elsewhere if the contribution is primarily ML theory, representation learning,
  computer vision, NLP, robotics, HCI, systems, or data mining and a specialist venue has a
  clearer audience.
- Check policy fit early: anonymity, recent rejection disclosures, dual-submission limits,
  data ethics, LLM-use constraints, and in-person presentation feasibility.

## Venue routing matrix

IJCAI's edge is breadth and a compact format, but a sharply specialist contribution often finds
a clearer audience elsewhere. Route by where the strongest reviewers and framing sit.

| Contribution profile | Strong IJCAI fit | Consider instead |
| --- | --- | --- |
| Cross-cutting AI idea (search, KR, planning, multi-agent) readable across subfields | Yes, main track | — |
| Deep ML theory or representation learning | Sometimes | NeurIPS, ICML, COLT |
| Heavy CV or NLP system | Rarely the best home | CVPR, ACL |
| Mature area survey by established authors | No Survey Track listed for 2027 | Journal survey |
| Polished, complete result wanting fast journal route | Main track (expedited AIJ/JAIR review is by invitation, for selected distinguished papers only) | Submit to AIJ or JAIR directly |
| Social-good, health, science or arts framing | Matching 2027 special track | Domain venue |

## Worked vignette: a game-theory mechanism

A mechanism-design result for multi-agent resource allocation could go to an economics-and-
computation venue or to IJCAI. If the contribution is an AI technique broadly relevant across
agents, search, and learning audiences and fits a compact 7-page body, IJCAI's main track is a
strong home; the game-theory/economic-paradigms scope is squarely in-bounds. If the core
advance is a fine-grained economic-theory proof aimed at a specialist EC audience, route there
instead. Decide by which reviewer pool best judges the central claim.

## Reviewer/fit pushback and the venue-specific fix

- "This is an application, not an AI advance." Reframe the AI technique or problem contribution,
  or route to a domain venue.
- "Too specialized for a broad PC." Either broaden the framing for IJCAI breadth or choose the
  specialist venue with a clearer audience.
- "This is a survey." The main track wants original results, and the 2027 call lists no Survey
  Track; choose a journal or another venue.

## Output format

```text
[Fit] strong IJCAI / possible IJCAI / better elsewhere
[Best track] main / special / other venue
[Contribution sentence] <one sentence>
[Top rejection risk] <novelty/clarity/evidence/policy/scope>
[Next action] <experiment, framing, related work, or venue switch>
```
