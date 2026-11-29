# Experimental Protocol V2

**Status:** Work in progress — protocol development and held-out protocol checks. The formal V2 model evaluation is pending.

## Evaluation unit

Each unit is defined as `(s, T, R, C, A)`: scene, target agent, behaviourally relevant agent, matched control agent and intervention configuration. The paired design compares the effect of separately intervening on R and C against the baseline. This is an open-loop model evaluation design, not a closed-loop simulation of real traffic behaviour.

## Dataset governance

The original notebook (Cells 1–4) records the following AV2 scene manifests and deterministic training subsets (seed 42).

| Pool | Scenes | Role |
|---|---:|---|
| Train universe | 199,908 | Protocol development source |
| Design | 8,000 | Rule development |
| Hardening | 4,000 | Held-out protocol checks within Train |
| Reserve | 8,000 | Reserved development data |
| Full validation | 24,988 | Final evaluation source |
| Pilot-exposed validation | 300 | Excluded from clean evaluation |
| Clean validation | 24,688 | Robustness check excluding pilot exposure |

Cell 36 specifies Full-Val as the main final evaluation split and Clean-Val as a robustness check. The 20,000 training development scenes are distinct from the final validation pool. Hardening is a protocol check, not a formal model-performance evaluation.

## Common representation

Cells 5–11 define a 0.1 s sampling interval, 50 observed frames, 60 future frames and current timestep 49; target-centric coordinate helpers, target eligibility, raw scene loading, agent-history evidence and lane-graph representation. Subsequent lane-association audits develop containment-first vehicle-lane association.

## Frozen car-following protocol

Recorded in Cells 23, 28 and 36.

- Relevant selector: `CF-S8-H20-hop2-D60` (recorded heading difference at most 20 degrees, successor hops at most 2, longitudinal distance greater than 0 and at most 60 m; see the original selector for full conditions).
- Matched control: `CF-Control-M3-Q2`, with distance, current-speed and history-speed calipers of 15 m, 3 m/s and 3 m/s respectively.
- Intervention: `CF-Brake-W10-B3-Alpha025050075100`, 10 history frames, peak braking magnitude 3 m/s², alpha grid {0.25, 0.50, 0.75, 1.00}.
- Recorded final intervention-qualified units: 508 Design, 252 Hardening.

## Frozen merging protocol

Recorded in Cells 51, 55 and 63.

- Relevant selector: `Merging-D3-S5-G60-v2` (velocity-to-lane error gate at most 60 degrees; see the original selector for full conditions).
- Matched control: `Merging-Control-M3-Q2-v2`, distance/current speed/W10 median speed matching with the same 15 m / 3 m/s / 3 m/s calipers.
- Intervention: `Merging-OrderAware-B3-W10-A025050075100-v2`. Define g = ETA_R − ETA_T; brake R and C if g ≥ 0, accelerate R and C if g < 0. Peak strength 3 m/s²; alpha grid {0.25, 0.50, 0.75, 1.00}; W10 = frames 40–49. The signed scalar stimulus is identical for R and C; full-strength feasibility is required for both.
- Recorded final intervention-qualified units: 95 Design, 40 Hardening.

## Protocols still in development

- **Lane-change:** P3 relevant-agent rule pre-hardening locked; five final Hardening cases underwent a qualitative visual audit. Final freeze and locked full Design-8000 scan remain pending. Matched control and intervention are not complete.
- **Intersection-yielding:** topology, physical approach-distance and broad crossing-conflict geometry probes completed (Cells 78–80). Relevant-agent definition and threshold freeze remain pending.

## Evidence and limitations

See the [reconstructed protocol specifications](../protocols/README.md) for machine-readable documentation. This document summarises source code and saved historical outputs in the development notebook `experiment_v2.ipynb`. It is not a replacement for the full frozen machine-readable protocol files. No experiments were rerun for this documentation snapshot. Individual AV2 data, model weights, generated manifests and external checkpoint files are not included. The formal cross-model analysis and statistical tests remain future work.
