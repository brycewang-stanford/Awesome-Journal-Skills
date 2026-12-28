---
name: aamas-topic-selection
description: Use when deciding whether a project is a strong AAMAS fit, comparing AAMAS with AAAI, IJCAI, NeurIPS, ICML, EC, and the JAAMAS journal, identifying whether the agents are truly the research object, telling a multiagent claim from a single-agent one (AAMAS takes both), naming the interaction primitive (solution concept, mechanism, coordination, negotiation), and sharpening the framing before writing begins.
---

# AAMAS Topic Selection

Use this before writing. AAMAS covers autonomous agents as well as multiagent systems, so the test
is whether *agents* are the research object. Most often that means a result that exists because
several agents interact. The 2027 call also opens three areas to single-agent work: learning and
adaptation (LEARN); search, optimization, planning, and scheduling (SOPS); and knowledge
representation and reasoning (RR). State a single-agent claim as one; do not dress it in
multiagent vocabulary.

## Fit test

- Prefer AAMAS when the contribution advances game-theoretic reasoning, multiagent learning,
  mechanism design, auctions, negotiation, argumentation, coordination and teamwork, agent-based
  simulation, or social choice, with the interaction as the object.
- AAMAS is also open to single-agent learning, planning, scheduling, and reasoning when the paper
  advances how an autonomous agent learns, decides, or acts. Pick the area of interest (LEARN,
  SOPS, or RR in 2027) and compare NeurIPS, ICML, ICAPS, KR, AAAI, and IJCAI for the audience.
- Route to NeurIPS or ICML if the core is a general ML method and agents are only a testbed.
- Route to AAAI or IJCAI if the contribution is broad AI with no particular bearing on agents.
- Route to EC (Economics and Computation) if the contribution is primarily equilibrium
  computation, market design, or auction theory with the economics framing dominant.
- Route to the JAAMAS journal (or its AAMAS presentation track) when the work needs
  journal-length exposition and a full-length archival treatment.
- Check early whether the central result can be made convincing in an 8-page body.

## Fit signal table

| Signal in the project | AAMAS reading |
|---|---|
| A solution concept, mechanism, or coordination result paired with multiagent experiments | Core fit - the house genre |
| Emergent behavior that only appears because agents co-adapt | Core fit |
| Learning, planning, or reasoning for one autonomous agent, claimed as such | In scope (LEARN, SOPS, or RR); compare NeurIPS, ICML, ICAPS, KR |
| General ML method that uses an agent environment only as a benchmark | Better served at NeurIPS or ICML |
| Pure market/auction theory with economics as the point | EC or an econ-CS journal |
| Broad AI reasoning with no bearing on agents | AAAI or IJCAI |

## Vignette: where a communication-learning project goes

A project trains agents to communicate and shows higher cooperation in a mixed-motive game.
AAMAS reading: strong fit if the analysis is about the *interaction* - what the emergent protocol
signals, whether it is incentive-compatible, how it changes the equilibrium. Strip the incentive
and coordination analysis and keep only a reward curve, and the same project reads as a general
MARL paper better suited to NeurIPS or ICML; grow it into a full theory of the signaling
equilibrium, and EC or JAAMAS becomes the better home.

## Sharpening moves before committing

- For a multiagent claim, name the interaction primitive: solution concept, mechanism, protocol,
  negotiation strategy, or coordination guarantee. If none exists, do not frame the paper as
  multiagent.
- Apply the frozen-agent test: if the result survives with the other agents replaced by a static
  environment, the claim is single-agent. That does not rule AAMAS out: submit it as a
  single-agent paper in the matching area, or choose another venue for its audience.
- For a multiagent claim, confirm the experiments can probe the interaction (deviation tests, held-out opponents), not
  merely accompany it.
- Topic emphasis and track structure drift between cycles; scan the current CFP and track list
  before final routing.

## Output format

```text
[Fit] strong AAMAS / possible AAMAS / better elsewhere
[Best venue] AAMAS / AAAI / IJCAI / NeurIPS / ICML / EC / JAAMAS / other
[Claim type] multiagent / single-agent (area of interest: LEARN / SOPS / RR / other)
[Interaction primitive] <solution concept / mechanism / coordination / negotiation / none (single-agent)>
[Contribution sentence] <one sentence>
[Top rejection risk] <single-agent-in-disguise / concept-unnamed / thin-evaluation / scope>
[Next action] <theory, experiment, framing, or venue switch>
```
