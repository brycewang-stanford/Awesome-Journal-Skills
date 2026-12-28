---
name: cs-ai-conference-workflow
description: Use when deciding which computer-science or AI conference skill to invoke next, comparing fit and current submission status across the bundle's 155 conference profiles, or routing an AI/ML/CS manuscript before venue-specific re-framing.
---

# CS/AI conference workflow (cs-ai-conference-workflow)

## Purpose

This is the router for the computer-science conference pack. It puts AI conferences first, then routes by contribution type across ML, data mining, vision, NLP, robotics, HCI, systems, security, software engineering, programming languages, databases, and theory. It does not replace a single-conference profile; it selects the right profile and forces an official-cycle check before submission.

## Resources to Load When Needed

- If the target conference family is unclear, read `../../resources/worked-examples/venue-routing.md`.
- If two sibling conferences look plausible, read `../../resources/exemplars/selection-patterns.md`.
  It contrasts the sibling venues that are easiest to confuse
  (robotics, graphics/vision, NLP chapters, systems/networking, security, SE/PL/theory).
- Before submission-ready advice, use `../../resources/conference-roster.md` and
  `../../resources/official-source-map.md` to open the current official CFP,
  author kit, and submission policy for the chosen conference.

## Ask six things first

1. **Contribution type:** algorithm, theory, system, dataset, benchmark, empirical study, user study, security finding, programming-language result, database system, or application.
2. **Evidence shape:** proof, benchmark, ablation, artifact, deployment, user study, field study, exploit/defense, theorem, or system measurement.
3. **Audience:** broad AI, subfield specialists, systems builders, security reviewers, HCI/design researchers, theory community, or domain users.
4. **Review constraints:** double-blind/anonymity, OpenReview visibility, whether there is a rebuttal and its length, artifact policy, ethics, AI-use disclosure, and supplementary-material rules.
5. **Cycle risk:** deadline, page limit, author registration, conflict declarations, dual-submission policy, and camera-ready obligations.
6. **Fallback path:** sibling conference, journal, workshop, findings track, or arXiv-only revision.

## Quick routing

Every profile in the bundle appears here once, in its home row. Pick the row by contribution, then the venue by its fit phrase. Status is from `../../resources/official-source-map.md`, checked 2026-12-27 (SAT: 2026-12-28); reopen the call before relying on it.

- **†** = no full-paper deadline still ahead was listed on that date: the cycle is closed, the edition has met, or the next dates are not posted. Fit still holds; plan for the next edition or take an unmarked sibling.
- **Bold tag** = renamed, merged, ended, journal-submission or unusual entry; see "Status flags" below the table.

| Manuscript signature | Prefer skills (fit) |
|---|---|
| **AI/ML first:** broad ML | `neural-information-processing-systems` (NeurIPS†: broad ML, generative AI, interdisciplinary AI); `international-conference-on-machine-learning` (ICML: core ML methods and theory); `international-conference-on-learning-representations` (ICLR†: representation and deep learning) |
| Broad AI beyond ML | `aaai-conference-on-artificial-intelligence` (AAAI†: reasoning, search, agents, learning); `international-joint-conference-on-artificial-intelligence` (IJCAI: international general AI); `european-conference-on-artificial-intelligence` (ECAI: broad AI, European community) |
| Statistical ML and learning theory | `artificial-intelligence-and-statistics` (AISTATS†: statistical and probabilistic ML); `uncertainty-in-artificial-intelligence` (UAI: graphical models, causal inference, decisions under uncertainty); `conference-on-learning-theory` (COLT: proofs, bounds, bandits) |
| Specialist or regional ML | `conference-on-machine-learning-and-systems` (MLSys†: training/inference infrastructure); `international-conference-on-automated-machine-learning` (AutoML†: NAS, hyperparameter optimization); `conference-on-lifelong-learning-agents` (CoLLAs†: continual learning); `asian-conference-on-machine-learning` (ACML†: general ML, open to all regions) |
| Health ML and medical imaging | `conference-on-health-inference-and-learning` (CHIL: clinical inference, health systems); `machine-learning-for-health` (ML4H†: clinical prediction, biomedical data); `medical-image-computing-and-computer-assisted-intervention` (MICCAI: medical image analysis, image-guided intervention); `ieee-international-symposium-on-biomedical-imaging` (ISBI†: reconstruction, microscopy, quantitative imaging) |
| Responsible AI and human-AI work | `acm-conference-on-fairness-accountability-and-transparency` (FAccT†: audits, fairness, policy); `aaai-acm-conference-on-ai-ethics-and-society` (AIES†: ethics, governance, social impact); `aaai-conference-on-human-computation-and-crowdsourcing` (HCOMP†: human-AI complementarity, crowdsourcing, annotation; **renamed**) |
| Knowledge, reasoning, planning, and agents | `international-conference-on-principles-of-knowledge-representation-and-reasoning` (KR: logic, ontologies, argumentation); `international-conference-on-automated-planning-and-scheduling` (ICAPS†: planning, scheduling); `international-conference-on-autonomous-agents-and-multiagent-systems` (AAMAS†: autonomous agents, multiagent learning, game theory); `international-semantic-web-conference` (ISWC†: knowledge graphs, linked data); `international-conference-on-knowledge-capture` (K-CAP†: knowledge acquisition and engineering) |
| Constraints, satisfiability, and AI/OR | `international-conference-on-principles-and-practice-of-constraint-programming` (CP†: propagation, search, modeling languages); `international-conference-on-theory-and-applications-of-satisfiability-testing` (SAT: solvers, MaxSAT, proof complexity); `integration-of-constraint-programming-artificial-intelligence-and-operations-research` (CPAIOR†: hybrid AI/OR optimization) |
| **Data mining and web AI** | `acm-sigkdd-conference-on-knowledge-discovery-and-data-mining` (KDD: applied, impact-oriented mining); `ieee-international-conference-on-data-mining` (ICDM†: mining algorithms, graphs, anomalies); `siam-international-conference-on-data-mining` (SDM†: mathematical and statistical depth); `european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery` (ECML PKDD: joint ML and mining); `international-conference-on-discovery-science` (Discovery Science†: automated scientific discovery); `the-web-conference` (WWW†: web systems, mining, platforms); `acm-international-conference-on-web-search-and-data-mining` (WSDM†: web search and mining); `acm-conference-on-recommender-systems` (RecSys: recommendation); `acm-international-conference-on-information-and-knowledge-management` (CIKM†: across IR, databases, mining) |
| **Vision:** general | `computer-vision-and-pattern-recognition` (CVPR†) / `international-conference-on-computer-vision` (ICCV) / `european-conference-on-computer-vision` (ECCV†): flagships, choose by cycle; `winter-conference-on-applications-of-computer-vision` (WACV†: applied vision); `british-machine-vision-conference` (BMVC†: general vision, single-track meeting in the UK); `asian-conference-on-computer-vision` (ACCV†: general vision, open to all regions); `international-conference-on-3d-vision` (3DV†: reconstruction, depth, neural rendering); `international-conference-on-pattern-recognition` (ICPR: biometrics, document analysis) |
| Multimodal media | `acm-international-conference-on-multimedia` (ACM MM†: multimodal learning, media systems); `acm-international-conference-on-multimedia-retrieval` (ICMR: cross-modal search, indexing) |
| Graphics and animation | `acm-siggraph` (SIGGRAPH) / `acm-siggraph-asia` (SIGGRAPH Asia†): graphics flagships; `eurographics` (Eurographics†: rendering, geometry, simulation); `pacific-graphics` (Pacific Graphics†: general graphics, journal and conference tracks); `acm-siggraph-eurographics-symposium-on-computer-animation` (SCA†: character motion, physics-based simulation); `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` (I3D: real-time rendering, games) |
| VR, AR, and mixed reality | `ieee-conference-on-virtual-reality-and-3d-user-interfaces` (IEEE VR†: 3D interaction, perception, user studies); `ieee-international-symposium-on-mixed-and-augmented-reality` (ISMAR: AR/MR tracking, displays); `acm-symposium-on-virtual-reality-software-and-technology` (VRST†: VR software and systems) |
| **NLP:** general | `annual-meeting-of-the-association-for-computational-linguistics` (ACL: core NLP); `conference-on-empirical-methods-in-natural-language-processing` (EMNLP: empirical NLP, model evaluation); `north-american-chapter-of-the-association-for-computational-linguistics` (NAACL†: all NLP areas, Americas chapter; **renamed**); `european-chapter-of-the-association-for-computational-linguistics` (EACL†: all NLP areas, European chapter); `international-conference-on-computational-linguistics` (COLING†: multilingual NLP, linguistic analysis) |
| NLP: focused | `conference-on-computational-natural-language-learning` (CoNLL: theoretically, cognitively or scientifically motivated NLP); `starsem-conference-on-computational-semantics` (\*SEM: semantics, inference); `international-natural-language-generation-conference` (INLG†: generation); `sigdial-conference-on-discourse-and-dialogue` (SIGDIAL†: dialogue, discourse); `joint-international-conference-on-computational-linguistics-language-resources-and-evaluation` (LREC-COLING†: corpora, annotation, resources; **no joint edition**) |
| Speech and audio | `interspeech` (INTERSPEECH: full range of speech processing); `ieee-international-conference-on-acoustics-speech-and-signal-processing` (ICASSP†: signal processing across audio, speech, image); `ieee-automatic-speech-recognition-and-understanding-workshop` (ASRU: speech recognition; **merged into ASLI**); `ieee-spoken-language-technology-workshop` (SLT: spoken dialogue, translation, synthesis; **merged into ASLI**) |
| Information retrieval | `acm-sigir-conference-on-research-and-development-in-information-retrieval` (SIGIR: IR flagship); `european-conference-on-information-retrieval` (ECIR†: IR methods and evaluation); `acm-sigir-conference-on-human-information-interaction-and-retrieval` (CHIIR†: search behavior, interactive IR); `acm-ieee-joint-conference-on-digital-libraries` (JCDL†: archives, metadata, scholarly communication); `conference-and-labs-of-the-evaluation-forum` (CLEF: shared tasks, multilingual evaluation); `text-retrieval-conference` (TREC†: test collections, tracks; **runs, not papers**) |
| **Robotics and embodied AI:** general | `ieee-international-conference-on-robotics-and-automation` (ICRA†) / `ieee-rsj-international-conference-on-intelligent-robots-and-systems` (IROS†): broad robotics; `robotics-science-and-systems` (RSS†: concentrated scientific novelty); `conference-on-robot-learning` (CoRL†: robot learning, sim-to-real); `international-symposium-on-robotics-research` (ISRR†: foundational, agenda-setting; **part by invitation**); `international-symposium-on-experimental-robotics` (ISER†: real-world experimental validation) |
| Robotics: focused | `acm-ieee-international-conference-on-human-robot-interaction` (HRI†: human-robot studies, trust); `ieee-international-conference-on-robot-and-human-interactive-communication` (RO-MAN: social and assistive robots); `ieee-ras-international-conference-on-humanoid-robots` (Humanoids†: whole-body control, locomotion); `international-symposium-on-distributed-autonomous-robotic-systems` (DARS†: swarms, multi-robot coordination); `ieee-international-conference-on-automation-science-and-engineering` (CASE: manufacturing, logistics; **rules unconfirmed**); `robocup` (RoboCup Symposium†: competitions, embodied benchmarking) |
| **HCI:** general | `acm-chi-conference-on-human-factors-in-computing-systems` (CHI†: HCI flagship); `acm-symposium-on-user-interface-software-and-technology` (UIST†: interactive techniques, UI systems); `acm-conference-on-computer-supported-cooperative-work-and-social-computing` (CSCW: collaboration, online communities; **rolling journal submission**); `acm-conference-on-designing-interactive-systems` (DIS: interaction design, design methods); `acm-conference-on-intelligent-user-interfaces` (IUI†: AI-infused interaction) |
| HCI: devices, settings, and access | `acm-international-joint-conference-on-pervasive-and-ubiquitous-computing` (UbiComp: sensing, wearables, deployments; **journal submission**); `acm-international-conference-on-mobile-human-computer-interaction` (MobileHCI: mobile and wearable interaction); `acm-international-conference-on-tangible-embedded-and-embodied-interaction` (TEI†: tangible interfaces, materials); `acm-interactive-surfaces-and-spaces` (ISS†: surfaces, spatial interfaces); `acm-sigaccess-conference-on-computers-and-accessibility` (ASSETS†: accessibility, assistive technology) |
| Visualization | `ieee-visualization-conference` (IEEE VIS: visualization flagship); `eurovis` (EuroVis†: information and scientific visualization, visual analytics); `ieee-pacific-visualization-symposium` (PacificVis†: general visualization and visual analytics; **renamed**); `international-conference-on-advanced-visual-interfaces` (AVI†: visual and multimodal interfaces) |
| **Systems:** OS, storage, and cloud | `acm-symposium-on-operating-systems-principles` (SOSP†: systems abstractions); `usenix-symposium-on-operating-systems-design-and-implementation` (OSDI†: practical systems design); `eurosys` (EuroSys†: OS, distributed, cloud); `usenix-annual-technical-conference` (ATC: practical infrastructure; **now ACM SIGOPS ATC**); `usenix-conference-on-file-and-storage-technologies` (FAST: file and storage systems) |
| Networking and mobile systems | `acm-sigcomm` (SIGCOMM: networking flagship); `usenix-symposium-on-networked-systems-design-and-implementation` (NSDI†: networked and distributed systems); `acm-conext` (CoNEXT: emerging networking, measurement); `ieee-infocom` (INFOCOM†: protocols, wireless, network algorithms); `acm-mobicom` (MobiCom†: wireless, mobile computing); `acm-mobisys` (MobiSys†: mobile and embedded systems); `acm-workshop-on-hot-topics-in-networks` (HotNets†: early-stage ideas; **workshop**) |
| Architecture | `international-symposium-on-computer-architecture` (ISCA†: architecture flagship); `ieee-acm-international-symposium-on-microarchitecture` (MICRO†: microarchitecture, accelerators); `ieee-international-symposium-on-high-performance-computer-architecture` (HPCA†: memory, interconnects, datacenter hardware); `architectural-support-for-programming-languages-and-operating-systems` (ASPLOS†: architecture + OS + PL cross-layer) |
| HPC, parallelism, and performance | `international-conference-for-high-performance-computing-networking-storage-and-analysis` (SC: supercomputing, scientific computing); `acm-international-symposium-on-high-performance-parallel-and-distributed-computing` (HPDC: distributed/HPC systems, scheduling); `acm-sigplan-symposium-on-principles-and-practice-of-parallel-programming` (PPoPP†: parallel programming models, runtimes); `acm-sigmetrics` (SIGMETRICS: performance modeling, queueing) |
| **Security and privacy:** general | `ieee-symposium-on-security-and-privacy` (IEEE S&P†) / `usenix-security-symposium` (USENIX Security) / `acm-conference-on-computer-and-communications-security` (CCS) / `network-and-distributed-system-security-symposium` (NDSS†): flagships; `european-symposium-on-research-in-computer-security` (ESORICS: broad security research); `acm-asia-conference-on-computer-and-communications-security` (ASIACCS†: real-world security, SoK); `annual-computer-security-applications-conference` (ACSAC†: applied, operational defenses); `international-symposium-on-research-in-attacks-intrusions-and-defenses` (RAID†: intrusion detection, malware) |
| Security: focused | `privacy-enhancing-technologies-symposium` (PETS: privacy technologies; **journal submission**); `acm-conference-on-security-and-privacy-in-wireless-and-mobile-networks` (WiSec: wireless, mobile, IoT); `iacr-conference-on-cryptographic-hardware-and-embedded-systems` (CHES: side channels, crypto hardware; **journal submission**); `financial-cryptography-and-data-security` (FC†: blockchain, payments) |
| **Software engineering:** general | `international-conference-on-software-engineering` (ICSE) / `acm-international-conference-on-the-foundations-of-software-engineering` (FSE†): flagships; `ieee-acm-international-conference-on-automated-software-engineering` (ASE: automation, repair, synthesis) |
| Software engineering: focused | `acm-sigsoft-international-symposium-on-software-testing-and-analysis` (ISSTA: testing, fuzzing, analysis); `mining-software-repositories` (MSR†: repository mining); `ieee-international-conference-on-software-maintenance-and-evolution` (ICSME: maintenance, refactoring); `ieee-international-conference-on-software-analysis-evolution-and-reengineering` (SANER†: reverse engineering, reengineering); `international-symposium-on-empirical-software-engineering-and-measurement` (ESEM†: empirical methods, measurement); `ieee-international-requirements-engineering-conference` (RE: requirements); `acm-ieee-international-conference-on-model-driven-engineering-languages-and-systems` (MODELS: modeling, DSLs) |
| Programming languages and formal methods | `acm-sigplan-conference-on-programming-language-design-and-implementation` (PLDI†: compilers, implementation); `acm-sigplan-symposium-on-principles-of-programming-languages` (POPL†: semantics, type theory); `acm-sigplan-conference-on-object-oriented-programming-systems-languages-and-applications` (OOPSLA: language design, tools, empirical PL); `acm-sigplan-international-conference-on-functional-programming` (ICFP: functional programming); `international-conference-on-computer-aided-verification` (CAV: verification, model checking, SMT); `acm-ieee-symposium-on-logic-in-computer-science` (LICS: logic, automata, proof theory) |
| **Databases** | `acm-sigmod-international-conference-on-management-of-data` (SIGMOD: database systems, query processing); `international-conference-on-very-large-data-bases` (VLDB: data management at scale; **journal submission**); `ieee-international-conference-on-data-engineering` (ICDE†: data engineering, streams, graph data) |
| **Theory** | `acm-symposium-on-theory-of-computing` (STOC†) / `ieee-symposium-on-foundations-of-computer-science` (FOCS†): algorithms, complexity, foundations |

### Status flags (2026-12-27)

No venue in the bundle is recorded as invitation-only; ISRR comes closest.

| Flag | Venues and what to do |
|---|---|
| Renamed | HCOMP is now the ACM Conference on Human-AI Complementarity and Alignment (moved from AAAI in 2026). NAACL is the Nations of the Americas Chapter since 2024. PacificVis is now styled a Conference, not a Symposium. ACSAC is now styled IEEE ACSAC. |
| Merged | ASRU and SLT become IEEE ASLI from 2027; both profiles lead to the one ASLI 2027 call (papers due April 21, 2027). |
| Series ended, continued elsewhere | USENIX ATC ended after July 2025; submit to the ACM SIGOPS ATC. |
| No joint edition | LREC-COLING met jointly in 2024 only. Check LREC and COLING separately; no LREC 2028 call was found, and COLING 2027 is closed to new papers. |
| Not a paper venue | TREC: teams register and submit runs, so send a paper to a reviewed venue instead. |
| Journal submission | CSCW (rolling, PACM HCI), UbiComp (PACM IMWUT), VLDB (monthly, PVLDB), CHES (TCHES), PETS (PoPETs): follow the journal's dates and rules. |
| Invitation in part | ISRR presents some papers by personal invitation; its last call also took open submissions. |
| Entry or rules not confirmed | CASE: sites could not be opened; page limit, review mode and fees unknown. RO-MAN: key rules seen only in search renderings. ASLI: call states no anonymity rule or portal. INTERSPEECH and ICSME: call is live, submission link was not. K-CAP 2027 and the MobiCom 2027 winter round: dates not posted. |
| † but a smaller track is open | 3DV Nectar Track (February 15), ISBI 1-page abstracts (February 1), CPAIOR extended abstracts (March 25), EuroVis short papers (February 17), PacificVis VisNotes (January 4), WWW PhD symposium (January 6), INFOCOM demos and posters (January 8), CHI Posters (January 21), Eurographics short papers (January 22). All 2027. |
| Not held every year | ICCV (odd years), ECCV (even years), ACCV, K-CAP (odd years), DARS, ISRR, ISER, AVI, NAACL; COLING is irregular. |

## Sibling-Conference Disambiguation

| Confusable targets | Decision rule |
|---|---|
| NeurIPS vs ICML vs ICLR | Use NeurIPS for broad ML/AI reach, ICML for machine-learning method/theory discipline, and ICLR for representation/deep-learning/open-review fit. |
| KDD vs ICDM vs SDM | KDD leans data-mining impact and applied discovery, ICDM broad IEEE data-mining methods, SDM mathematical/statistical data-mining rigor. |
| CVPR vs ICCV vs ECCV | All require a vision contribution; current cycle, scope, and reviewer community decide, not acronym prestige alone. |
| ACL/EMNLP vs NAACL/EACL | Separate core NLP method, empirical analysis, resource construction, and chapter-cycle fit before choosing. |
| CHI vs UIST vs CSCW vs IUI vs VIS | User study, UI systems, social computing, intelligent-interface, and visualization claims need different evidence. |
| S&P vs USENIX Security vs CCS vs NDSS | Pick by threat model, attack/defense evidence, ethics posture, systems/security community, and current CFP scope. |
| ICSE/FSE vs ASE vs ISSTA vs SANER/ICSME | Broad SE, automation, testing/analysis, reengineering, and maintenance-history papers are not interchangeable. |
| SIGMOD vs VLDB vs ICDE | Data-management systems, PVLDB-style database research, and IEEE data-engineering work have different submission mechanics; verify the current cycle. |

## Decision rules

- **AI first:** if the manuscript is fundamentally about machine learning, language, vision, data mining, agents, or responsible AI, start in the AI/ML rows before considering general CS venues.
- **Contribution type beats prestige:** a theorem paper belongs in COLT/STOC/FOCS/LICS-style venues; a built system belongs in SOSP/OSDI/NSDI/SIGCOMM/ASPLOS-style venues; a user-facing AI interface belongs in CHI/IUI/CSCW rather than only NeurIPS.
- **Evidence must match venue culture:** top AI wants strong baselines and ablations; systems wants artifacts and workloads; security wants threat models and ethics; HCI wants study design and participant context; theory wants complete proofs.
- **Official-cycle requirements are volatile:** always invoke the single-conference skill and re-check the current CFP/author kit before advising submission.
- **Conferences, but often with a journal behind them (corrected 2026-12-27):** a conference is led by per-edition Program/General Chairs who rotate, so look them up on the current committee page rather than assuming a name. Many venues publish in a journal or journal-style series, which has its own editors and policies.
- **Fees differ by venue:** many ACM venues charge authors an article-processing charge (APC) that can depend on the corresponding author's institution, ICML 2027 charges a submission fee, and some venues charge for extra pages; PETS, LICS, and FAST state no author publication charge. Registration is separate. Check the current call.
- **Check whether there is a rebuttal:** many venues have none, so the submission itself must answer the likely objections. Where there is one, prepare concise, evidence-based responses and never reveal identity or add new off-policy material during author response.

## Output format

```text
[Top conference skill] <skill-name>
[Alt 1] <skill-name> (reason)
[Alt 2] <skill-name> (reason)
[Do not submit to] <venue> (one-line mismatch reason)
[Biggest current gap] novelty / evidence / proof / artifact / user study / ethics / format / official requirements
[Next step] invoke <skill-name> for single-venue fit and current-cycle checks
```
