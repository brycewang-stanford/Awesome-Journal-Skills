# CoRL Exemplar Library

Access date: 2026-07-08; authors, pages and descriptions rechecked on the PMLR volume
pages on 2026-12-28 (SayCan first author, the RT-2 description and the ALOHA note corrected). Every entry below was verified against a PMLR volume
page or an equivalently authoritative record on that date; the verification
recipe at the end shows how to add entries without importing citation errors.

Use these papers to calibrate what "learning is the contribution AND the claim
needs a robot" looks like in accepted form — and to benchmark evaluation scale,
limitations honesty, and artifact practice against work this community has
already endorsed.

## Verified exemplars

### 1. A System for General In-Hand Object Re-Orientation (CoRL 2021 — Best Paper)

- Tao Chen, Jie Xu, Pulkit Agrawal. PMLR 164:297–307 (note: PMLR year 2022,
  conference year 2021 — the year-offset trap in the wild).
- URL: https://proceedings.mlr.press/v164/chen22a.html
- Why it is an exemplar: a model-free RL system reorienting 2,000+ geometrically
  distinct objects, hand facing up **and down**, with zero-shot transfer to new
  objects — evaluation breadth as the headline, not a single lucky task.
- Study for: scaling an evaluation axis (object diversity) until the claim
  becomes statistical rather than anecdotal.

### 2. Do As I Can, Not As I Say: Grounding Language in Robotic Affordances (CoRL 2022)

- Ichter et al. (SayCan; PMLR lists Brian Ichter first, the arXiv version Michael Ahn, so it
  is often cited as "Ahn et al."). PMLR 205:287–318.
- URL: https://proceedings.mlr.press/v205/ichter23a.html
- Why: the canonical "LLM meets robot" routing datapoint — the language model
  was not the contribution; grounding its plans in learned affordance/value
  functions on a mobile manipulator was, which is why it lived at CoRL and not
  at an NLP venue.
- Study for: drawing the learned-vs-pretrained-vs-engineered boundary clearly,
  and evaluating long-horizon tasks on real hardware at scale.

### 3. RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control (CoRL 2023)

- Zitkovich et al. PMLR 229:2165–2183.
- URL: https://proceedings.mlr.press/v229/zitkovich23a.html
- Why: named the vision-language-action (VLA) model category — web-scale
  vision-language pretraining expressed directly as robot actions, with
  emergent-generalization evaluations (novel objects, symbols, reasoning).
- Study for: designing generalization splits that measure what "web knowledge
  transfer" means physically, instead of gesturing at it.

### 4. OpenVLA: An Open-Source Vision-Language-Action Model (CoRL 2024)

- Kim et al. PMLR 270:2679–2713 (Munich cycle).
- URL: https://proceedings.mlr.press/v270/kim25c.html
- Why: the open-weights counterpart to the closed VLA wave — artifact release
  (weights, code, fine-tuning recipes) as a first-class contribution the
  community could actually adopt as a baseline.
- Study for: `corl-artifact-evaluation` in practice; what a release looks like
  when the artifact is meant to become infrastructure.

### 5. Visual Imitation Enables Contextual Humanoid Control (CoRL 2025 — Best Student Paper)

- Arthur Allshire, Hongsuk Choi, Junyi Zhang, David McAllister, et al.
  PMLR 305:794–815.
- URL: https://proceedings.mlr.press/v305/allshire25a.html
- Why: the real-to-sim-to-real pipeline (VideoMimic) — everyday videos of humans
  reconstructed jointly with their environments, distilled into a single
  whole-body humanoid policy handling stairs, chairs, and terrain from
  environment + root commands.
- Study for: pipeline papers — how to evaluate each stage *and* the end-to-end
  claim, and how to present dynamic whole-body results honestly on video.

### 6. AnyPlace: Learning Generalizable Object Placement for Robot Manipulation (CoRL 2025)

- Zhao et al. PMLR 305:4038–4057.
- URL: https://proceedings.mlr.press/v305/zhao25b.html
- Why: a non-award companion datapoint from the same volume — task-family
  breadth (placement across object/receptacle variation) at normal-paper scale;
  useful for calibrating the *typical* accepted bar, not just the award bar.

## Cross-venue confusion guards

- **Diffusion Policy** and the original ALOHA/ACT paper are **RSS** papers, not CoRL —
  frequently misattributed because they are standard CoRL baselines. Two follow-ups *are*
  CoRL 2024 (PMLR v270): Mobile ALOHA (Fu, Zhao & Finn) and ALOHA Unleashed (Zhao et al.).
- RT-**1** (the predecessor of RT-2) was also published at **RSS**; only RT-2 is
  the CoRL entry. Check before citing the pair.
- PMLR hosts many venues; a `proceedings.mlr.press` URL alone does not imply
  CoRL. Volume anchors verified for this pack: v78 = 2017, v87 = 2018,
  v100 = 2019, v155 = 2020, v164 = 2021,
  v205 = 2022, v229 = 2023, v270 = 2024, v305 = 2025.
- CoRL 2025 gave two **Best Paper** awards, distinct from the Best Student Paper:
  Zhi et al., "Learning a Unified Policy for Position and Force Control in Legged
  Loco-Manipulation" (PMLR 305:652–669), and Tian et al., "Fabrica: Dual-Arm Assembly of
  General Multi-Part Objects via Integrated Planning and Learning"
  ([awards page](https://2025.corl.org/program/awards), read 2026-12-28).

## Self-check questions when benchmarking against an exemplar

1. Where does my evaluation breadth (tasks × objects × seeds × episodes) sit
   relative to the exemplar closest to my claim type?
2. Does my paper draw its learned/engineered boundary as legibly as SayCan?
3. If my contribution is an artifact, does my release plan match the OpenVLA
   pattern (weights + recipes + adoption path), or just "code on request"?
4. Would my video survive the comparison with a best-paper video — uncut runs,
   failures shown, speeds labeled?

## Verification recipe for adding entries

1. Locate the paper on its PMLR volume page (`proceedings.mlr.press/vNNN/`);
   record volume, pages, and the exact author list from that page — not from a
   citation manager or a lab website.
2. Confirm the volume ↔ edition mapping against the volume's front matter
   ("Proceedings of the Nth Conference on Robot Learning, <city>, <dates>").
3. Note both years when they differ (conference vs PMLR publication) — see
   `../../skills/corl-related-work/SKILL.md`.
4. For award claims, require an official awards page or organizer statement with
   URL and access date; social-media congratulations alone earn a 待核实 tag.
5. Record the access date next to the entry, as done above.
