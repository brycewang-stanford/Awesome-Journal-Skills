---
name: ecai-topic-selection
description: Use before writing to decide whether a project belongs at ECAI versus IJCAI, AAAI, AAMAS, KR, or a pure-ML venue, and whether it should go to the ECAI main track or the co-located PAIS applications track — using contribution shape, the model-swap test, the European/general-AI fit, and the ECAI 2027 calendar and submission limit.
---

# ECAI Topic Selection

Routing is the highest-leverage decision, made **before** writing. ECAI is EurAI's **general-AI**
flagship — broad by design, spanning symbolic reasoning, KR, planning, search, multi-agent systems,
ML, and applications. That breadth is a feature and a trap: many projects *could* go to ECAI, so the
real question is whether ECAI is the **best-matched** home for your contribution and calendar, and
whether it belongs in the **main track** or the co-located **PAIS** applications track.

## Is it ECAI-shaped?

ECAI wants a contribution a **general AI audience** recognizes as advancing how systems reason,
plan, learn, or decide — with evidence proportional to the claim (a proof, or a fair comparison).
Apply two tests:

- **Model-swap test.** If you replaced the underlying model/solver with another, would a lasting AI
  lesson remain? If yes → a genuine AI contribution (ECAI-shaped). If no → likely a pure-ML paper
  wearing an AI title (route to an ML venue).
- **General-audience test.** Could a reviewer from a *different* AI subfield see why the
  contribution matters? ECAI's broad pool rewards work that travels beyond one niche.

## ECAI vs the sibling flagships

| If your contribution is... | Prefer | Because |
|---|---|---|
| Broad AI (symbolic + learning), European flagship, general audience | **ECAI** | EurAI's general-AI venue; breadth is the point |
| The same, but you want the international flagship / its calendar | **IJCAI** | Separate events in 2027 with different calendars/organizers (they were one joint event in 2026) |
| The same, but on the AAAI calendar / North-American flagship | **AAAI** | General AI too; different body, dates, template |
| Fundamentally about multi-agent interaction, mechanisms, negotiation | **AAMAS** | Dedicated MAS pool and reviewers |
| Pure knowledge representation / reasoning theory | **KR** | Specialist KR audience and depth |
| A benchmark-driven ML advance with no symbolic/decision lesson | **NeurIPS/ICML** | Pure-ML venues reward the leaderboard framing ECAI does not |
| A deployed, real-world AI application | **ECAI → PAIS** | PAIS is ECAI's prestigious-applications track |

Because these venues overlap, decide by **best-matched reviewer pool + calendar + community pull**,
not by prestige alone. A paper matched to a specialist pool (AAMAS/KR) can fare better there than in
ECAI's broad pool.

## 2027: ECAI stands alone again

**ECAI 2027** (Athens, 2-7 October 2027) is separate from IJCAI, with its own call: abstract 26 April,
paper 30 April, notification 16 July 2027 (all AoE). Three of its rules affect routing:

- **Submission limit:** 5 papers per person as co-author, 3 as lead author. Spend the slots on the
  papers that fit best.
- **Concurrent submission is barred** from 30 April to 16 July 2027. A paper still under review at
  another archival venue on 30 April cannot go to ECAI, so check the other venue's decision date.
- **A paper rejected elsewhere in the previous 12 months** (double-blind, archival) is welcome after
  substantial revision, but reviewers get the old reviews and your cover letter.

In 2026 the two were one event (IJCAI-ECAI 2026, Bremen) on IJCAI's rules; do not reuse them.

## Main track vs PAIS

Route to **PAIS** (Prestigious Applications of Intelligent Systems; the 15th runs with ECAI 2027) when the contribution is a **credible real-world deployment** whose value is the application,
not a new general mechanism:

- **Main track:** the contribution is a new technique, guarantee, or understanding that generalizes.
- **PAIS:** the contribution is a *system that works in the real world* — the lesson is the
  deployment, the constraints handled, the impact demonstrated.

PAIS 2027 has its own call: the same dates (abstract 26 April, paper 30 April 2027 AoE), the same 7+2
pages and submission limit, but **single-blind** review, so an identifiable deployment does not have
to be disguised. It accepts deployed and emerging applications and rewards impact and real
conditions over benchmark abstractions (`ecai-experiments`).

The main track also has a special **Responsible AI track** for trustworthy, safe and socially
beneficial AI, including policy and interdisciplinary work.

## Calendar-driven routing

- ECAI/IJCAI/AAAI run on **different calendars** in 2027. Route partly by which
  deadline your work will actually be ready for — a rushed ECAI submission with a gap has **no
  revision round** to save it (`ecai-review-process`).
- The two-deadline front means you commit the abstract and the **final author list** on 26 April, four
  days before the PDF; do not register an ECAI abstract you are not confident you can deliver.

## Red flags that you are at the wrong venue

- The lesson evaporates under the **model-swap test** → ML venue.
- Only a specialist could care → AAMAS/KR.
- The value is a deployment, not a mechanism → PAIS.
- The same work is under review elsewhere on 30 April 2027 → it cannot be submitted to ECAI.

## Output format

```text
[Contribution shape] technique/guarantee / empirical understanding / multi-agent / KR theory / deployed system
[Model-swap test] AI lesson survives model swap? yes/no
[Venue] ECAI (main) / ECAI-PAIS / IJCAI / AAAI / AAMAS / KR / ML venue — with the deciding reason
[Limits] slots left under 5 co-author / 3 lead-author; no concurrent submission
[Calendar fit] ready for this deadline given no revision round? yes/no
```
