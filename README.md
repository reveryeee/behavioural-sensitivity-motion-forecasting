# behavioural-sensitivity-motion-forecasting
A model-agnostic benchmark for evaluating behavioural sensitivity in autonomous driving motion forecasting through controlled counterfactual interventions and matched-agent comparisons.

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

Conventional motion forecasting metrics, such as minADE and minFDE, primarily measure the spatial accuracy of predicted trajectories. However, accurate predictions do not necessarily imply that a model captures behaviourally meaningful interactions between traffic participants.

This research aims to investigate whether motion forecasting models respond appropriately and selectively to controlled changes in the behaviour of surrounding traffic agents.

The central research question is:

**Do motion forecasting models distinguish behaviourally relevant traffic agents from behaviourally irrelevant but observationally similar agents?**

## 2. Research Objectives

- Develop a model-agnostic framework for evaluating behavioural sensitivity in motion forecasting.
- Construct standardised experimental protocols for representative traffic interaction scenarios.
- Examine model responses through controlled counterfactual interventions and matched-agent comparisons.
- Investigate behavioural consistency and generalisation across different forecasting architectures and interaction scenarios.

## 3. Methodology

The proposed framework is based on paired, open-loop counterfactual evaluation using the Argoverse 2 Motion Forecasting Dataset.

Each experimental unit consists of:

| Component | Description |
|---|---|
| S | Original traffic scenario |
| T | Target agent whose future trajectory is predicted |
| R | Behaviourally relevant interacting agent |
| C | Observationally similar but structurally non-relevant control agent |
| I | Controlled counterfactual intervention |

The same intervention is applied separately to the relevant agent and the matched control agent. Changes in the predicted trajectory of the target agent are then compared against the original prediction.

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

| Archetype | Definition |
|---|---|
| Car-following | A longitudinal interaction in which a following vehicle adjusts its motion in response to a leading vehicle travelling along the same lane. |
| Merging | An interaction in which vehicles travelling along converging lanes adjust their motion to accommodate entry into a shared traffic stream. |
| Lane-change | A lateral interaction in which a vehicle transitions into an adjacent lane, potentially influencing or responding to surrounding vehicles. |
| Intersection-yielding | An interaction in which vehicles with potentially conflicting paths adjust their motion to negotiate crossing order at an intersection. |

<img width="1448" height="1086" alt="image" src="https://github.com/user-attachments/assets/564628ed-42b2-4f43-86af-45b229f65307" />

*Figure 1. Conceptual illustration of the four traffic interaction archetypes, highlighting target (T), relevant (R), and matched control (C) agents.*

Each archetype requires a dedicated relevant-agent selector, matched-control selector and physically feasible intervention protocol.

## 5. Research Hypotheses

The proposed evaluation framework investigates the following behavioural properties:

| Hypothesis | Research Focus |
|---|---|
| H1 - Directionality | Whether predicted responses follow behaviourally expected directions |
| H2 - Contrast | Whether models distinguish relevant agents from matched controls |
| H3 - Monotonicity | Whether model responses vary consistently with intervention intensity |
| H4 - Ranking | Whether relative behavioural relevance is reflected in model responses |
| H5 - Generalisation | Whether behavioural findings generalise across models and scenarios |
| H6 - Robustness | Whether findings remain stable under alternative experimental settings |

These hypotheses constitute research objectives rather than established conclusions.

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

The clean validation set is reserved for subsequent formal model evaluation.

## 7. Current Research Progress

### V1 — Preliminary Pilot Study

- Initial scenario-screening and evaluation pipeline.
- Preliminary experiments using QCNet and RealMotion-I.
- Initial investigation of paired behavioural response metrics.

### V2 — Experimental Protocol Development

| Interaction Scenario | Relevant Agent | Matched Control | Intervention |
|---|---|---|---|
| Car-following | Frozen | Frozen | Frozen |
| Merging | Frozen | Frozen | Frozen |
| Lane-change | Preliminary | Pending | Pending |
| Intersection-yielding | In development | Pending | Pending |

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

The expected outcome is a reproducible behavioural sensitivity evaluation framework that complements conventional trajectory forecasting accuracy metrics.

Rather than proposing another forecasting architecture, this research focuses on examining the behavioural validity of existing motion forecasting models and identifying potential limitations in their interaction modelling capabilities.

## 10. Repository Status

This repository is currently under active development.

Experimental notebooks, protocol specifications, evaluation scripts and preliminary results will be progressively organised and documented as the research advances.

The current repository does not yet constitute a fully validated or reproducible benchmark release.

## 11. Research Resources

- [Argoverse 2](https://www.argoverse.org/)
- [QCNet](https://github.com/ZikangZhou/QCNet)

## Author

**Dingan Yan**

- [LinkedIn](https://www.linkedin.com/in/dingan-yan-9240b119b/)
- [GitHub](https://github.com/reveryeee)
