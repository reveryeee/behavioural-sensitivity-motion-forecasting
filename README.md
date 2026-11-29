# behavioural-sensitivity-motion-forecasting
**An ongoing research project developing a model-agnostic benchmark for behavioural sensitivity evaluation in autonomous driving motion forecasting.**

## Quick Navigation

- [Experimental Protocol](docs/protocol_v2.md)
- [Protocol Specifications](protocols/)
- [Experimental Notebooks](notebooks/)
- [Source Code](src/)
- [Preliminary Results](results/)
- [Research Roadmap](docs/roadmap.md)
- [Research Issues](../../issues)
- [Development Milestones](../../milestones)

# Behavioural Sensitivity in Motion Forecasting

**A model-agnostic benchmark for evaluating behavioural relevance in autonomous driving motion forecasting.**

![Status](https://img.shields.io/badge/Status-Ongoing_Research-blue)
![Dataset](https://img.shields.io/badge/Dataset-Argoverse_2-orange)
![Language](https://img.shields.io/badge/Language-Python-blue)
![Stage](https://img.shields.io/badge/Stage-Experimental_Protocol_V2-green)

> This repository documents an ongoing independent research project initiated in June 2026.

## 1. Research Motivation

Conventional motion forecasting metrics, such as minADE and minFDE, primarily quantify the spatial accuracy of predicted trajectories. However, prediction accuracy alone does not establish whether a model captures behaviourally meaningful interactions between traffic participants.

A model may achieve competitive forecasting accuracy while exhibiting limited or inappropriate sensitivity to changes in the behaviour of surrounding agents.

This research investigates the gap between predictive accuracy and behavioural validity through controlled, open-loop counterfactual input perturbations.

**Central Research Question:**

Do motion forecasting models respond differently and behaviourally appropriately to relevant interacting agents compared with structurally non-relevant but observationally similar agents?

## 2. Research Objectives

- Develop a model-agnostic framework for evaluating behavioural sensitivity in motion forecasting.
- Construct standardised experimental protocols for representative traffic interaction scenarios.
- Examine model responses through controlled counterfactual interventions and matched-agent comparisons.
- Investigate behavioural consistency and generalisation across different forecasting architectures and interaction scenarios.

## 3. Methodology


The framework adopts a paired, open-loop counterfactual evaluation approach using the Argoverse 2 Motion Forecasting Dataset.

Each experimental unit is defined as:

$$
u_i = (s_i, T_i, R_i, C_i, A_i)
$$

| Symbol | Description |
|---|---|
| S | Original traffic scenario |
| T | Target agent whose future trajectory is predicted |
| R | Behaviourally relevant interacting agent |
| C | Structurally non-relevant matched control agent |
| A | Traffic interaction archetype |
| I | Controlled counterfactual intervention |
| α | Intervention intensity |

For each experimental unit, the model is evaluated under three conditions:

- **Baseline:** Original, unmodified scenario.
- **Relevant intervention:** Apply a controlled perturbation to agent R.
- **Control intervention:** Apply an equivalent perturbation to agent C.

The resulting changes in the target agent's predicted trajectories are compared against the baseline to evaluate model sensitivity and behavioural selectivity.

The target agent's observed history and the surrounding scene context are otherwise preserved.


### Experimental Framework

```mermaid
flowchart TD
    A[Argoverse 2 Dataset] --> B[Scenario Screening]
    B --> C[Relevant Agent Selection]
    C --> D[Matched Control Selection]
    D --> E[Counterfactual Intervention Design]
    E --> F[Original Scenario]
    E --> G[Relevant Agent Intervention]
    E --> H[Control Agent Intervention]
    F --> I[Motion Forecasting Models]
    G --> I
    H --> I
    I --> J[Paired Behavioural Evaluation]
    J --> K[Cross-model and Cross-scenario Analysis]
```

## 4. Traffic Interaction Scenarios

The benchmark focuses on four representative traffic interaction archetypes:


| Archetype | Operational Description |
|---|---|
| Car-following | The target vehicle follows a relevant leading vehicle along the same longitudinal traffic stream. |
| Merging | The target and relevant vehicles approach a shared downstream lane from distinct converging branches. |
| Lane-change | A relevant vehicle changes into a lane associated with the target vehicle's traffic stream. |
| Intersection-yielding | The target and relevant vehicles approach an intersection along potentially conflicting paths. |

<img width="1448" height="1086" alt="image" src="https://github.com/user-attachments/assets/564628ed-42b2-4f43-86af-45b229f65307" />


*Figure 1. Conceptual illustration of the four traffic interaction archetypes, highlighting target (T), relevant (R), and matched control (C) agents. These illustrations are schematic and do not represent actual Argoverse 2 samples or protocol-qualified matched controls.*

Each archetype requires a dedicated relevant-agent selector, matched-control selector and physically feasible intervention protocol.


## 5. Research Hypotheses

The planned V2 evaluation focuses on five core research hypotheses:

| Hypothesis | Research Focus |
|---|---|
| H1 - Directionality | Whether predicted responses follow behaviourally expected directions under controlled interventions. |
| H2 - Selectivity | Whether models respond more strongly or appropriately to relevant agents than to matched controls. |
| H3 - Monotonicity | Whether model responses vary consistently with intervention intensity. |
| H4 - Model Ranking | Whether different forecasting architectures exhibit systematic differences in behavioural sensitivity and how these relate to conventional accuracy rankings. |
| H5 - Robustness | Whether the observed findings remain stable under alternative selection thresholds, matching criteria and intervention settings. |

Cross-scenario generalisation and additional sensitivity analyses are planned as extensions of the core evaluation framework.

These hypotheses remain subject to empirical validation. Formal V2 hypothesis testing has not yet been completed.


## 6. Dataset and Experimental Design

The V2 experimental framework establishes separate protocol-development and final-evaluation datasets to reduce selection bias and evaluation leakage.

### Protocol Development Pool

| Subset | Number of Scenes | Purpose |
|---|---:|---|
| Design | 8,000 | Experimental protocol development |
| Hardening | 4,000 | Held-out protocol checks |
| Reserve | 8,000 | Reserved development data |
| Total | 20,000 | Protocol development |

### Final Evaluation Pool

| Subset | Number of Scenes |
|---|---:|
| Original validation set | 24,988 |
| Pilot-exposed scenes | 300 |
| Clean validation set | 24,688 |

The protocol development pool is sampled exclusively from the Argoverse 2 training split using a fixed random seed.

The Design subset is used for protocol development, while the Hardening subset provides held-out protocol checks. The Reserve subset is retained for potential future development.

Full-Val is reserved for the main formal model evaluation. Clean-Val excludes the 300 pilot-exposed scenes and serves as a robustness check.

The final evaluation data must not be used to retune the frozen experimental protocols.

## 7. Current Research Progress


### V1 — Preliminary Pilot Study

- Established an initial scenario-screening and paired intervention evaluation pipeline.
- Screened 300 diagnostic scenes and conducted preliminary experiments using QCNet and RealMotion-I.
- Explored behavioural response metrics alongside conventional displacement-based forecasting metrics.
- Used the pilot findings to inform the design of the standardised V2 experimental framework.

The original V1 inference code and detailed evaluation artifacts are pending recovery.


### V2 — Experimental Protocol Development

| Interaction Scenario | Relevant Agent | Matched Control | Intervention |
|---|---|---|---|
| Car-following | Frozen | Frozen | Frozen |
| Merging | Frozen | Frozen | Frozen |
| Lane-change | Pre-hardening locked; final freeze pending | Pending | Pending |
| Intersection-yielding | Exploratory development | Pending | Pending |

### Protocol Development Results

| Scenario | Design Subset | Hardening Subset | Total |
|---|---:|---:|---:|
| Car-following | 508 | 252 | 760 |
| Merging | 95 | 40 | 135 |
| Total | 603 | 292 | 895 |

A total of 895 intervention-qualified experimental units have been established across the car-following and merging scenarios.

These figures represent protocol-qualified units, not completed formal cross-model evaluations.

## 8. Research Roadmap

- [x] Research question formulation
- [x] Preliminary V1 pilot experiments
- [x] V2 dataset governance and experimental design
- [x] Car-following protocol development
- [x] Merging protocol development
- [ ] Lane-change protocol completion
- [ ] Intersection-yielding protocol completion
- [ ] Large-scale cross-model evaluation
- [ ] Statistical hypothesis testing
- [ ] Generalisation and robustness analysis
- [ ] Manuscript preparation


## 9. Expected Research Contribution

This research aims to contribute:

- A scenario-specific, model-agnostic protocol for evaluating behavioural sensitivity in motion forecasting.
- A paired intervention methodology that compares model responses to relevant agents and matched controls.
- A complementary set of behavioural evaluation criteria beyond conventional displacement-based accuracy metrics.
- Empirical insights into the relationship between forecasting accuracy, behavioural sensitivity and interaction modelling across different model architectures.

The project focuses on evaluating existing forecasting models rather than developing a new prediction architecture.

These contributions represent intended research outcomes and remain subject to further experimental validation.


## 10. Repository Status

**Current stage: V2 experimental protocol development.**

The repository contains reconstructed protocol specifications, historical development notebooks, reusable Python utilities, preliminary qualification statistics and a research roadmap.

Full end-to-end benchmark reproduction and formal cross-model evaluation are not yet supported.

Original experimental artifacts and complete runtime dependencies remain subject to recovery and verification.



## 11. Related Work and Research Resources

### Dataset and Forecasting Models

- [Argoverse 2](https://www.argoverse.org/)
- [QCNet: Query-Centric Trajectory Prediction](https://github.com/ZikangZhou/QCNet)

### Related Research

- [CausalAgents: A Robustness Benchmark for Motion Forecasting](https://openreview.net/forum?id=9WdB5yVICCA)
- [What-If Motion Prediction for Autonomous Driving](https://arxiv.org/abs/2008.10587)
- [Robustness Benchmark of Road User Trajectory Prediction Models for Automated Driving](https://www.sciencedirect.com/science/article/pii/S2405896323016609)

These studies provide relevant context for interaction-aware forecasting, counterfactual evaluation and model robustness.

A systematic comparison with existing evaluation frameworks will be developed as part of the ongoing research.


## 12. Scope and Limitations

- The framework evaluates model responses to controlled input perturbations in an open-loop setting.
- Behavioural relevance is operationally defined through scenario-specific protocols rather than established causal ground truth.
- Matched controls reduce selected observable differences but cannot eliminate all potential confounding factors.
- The framework does not directly establish real-world causal effects or closed-loop driving safety.
- Formal V2 cross-model evaluation and statistical hypothesis testing remain pending.
- Generalisation beyond the selected interaction archetypes and dataset requires further empirical investigation.


## Author

**Dingan Yan**

- [LinkedIn](https://www.linkedin.com/in/dingan-yan-9240b119b/)
- [GitHub](https://github.com/reveryeee)
