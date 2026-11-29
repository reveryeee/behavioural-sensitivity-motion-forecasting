# Experimental notebook index

The original `experiment_v2.ipynb` is a Colab development notebook containing 202 notebook cells (106 code cells, including one empty cell, and 96 Markdown cells). It records exploratory diagnostics, rule development, protocol freezes and runtime checkpoints. It is being reviewed before publication; this index does not claim that cleaned notebooks are available yet.

The labels below are the researcher's **logical Cell numbers**, not the physical notebook indices or Jupyter execution counters.

| Logical cells | Research stage | Status |
|---|---|---|
| 1–4 | Scope, pilot exposure manifest, scene manifests and frozen development pools | Recorded complete |
| 5–11 | Common temporal/coordinate definitions, target eligibility, loaders, history evidence and map topology | Recorded complete |
| 12A–17 | Vehicle-lane matching and containment-first association audits | Recorded development |
| 18–23 | Car-following relevant-agent evidence and selector | Frozen |
| 24–28 | Car-following matched control | Frozen |
| 29–36 | Car-following intervention design and qualification | Frozen |
| 37–51 | Merging topology, arrival timing and relevant-agent selection | Frozen |
| 52–55 | Merging matched control | Frozen |
| 56–63 | Merging order-aware intervention | Frozen |
| 64A–76 | Lane-change candidate discovery, rule development and held-out visual audit | Preliminary; not finally frozen |
| 78–80 | Intersection-yielding topology, physical distance and crossing-conflict probes | Exploratory |
| Checkpoint after Cell 80 | Saved state and checkpoint verification | Recorded PASS |

## Resume points

- Lane-change: Cell 77A — locked P3 Full Design-8000 scan; paused after Cell 76.
- Intersection-yielding: Cell 81 — unique-pair consolidation and route/motion consistency audit; paused after Cell 80.

The original notebook depends on external artifacts stored in Google Drive, Colab runtime setup, and AV2 data access. Checkpoint contents have not yet been independently recovered or verified. The notebook should not be treated as a standalone reproducible pipeline.

## Planned code organisation

After source and dependency review, publish the common utilities, archetype-specific protocol development code and execution instructions. Preserve the original logical cell labels for traceability. Keep experimental and frozen code distinct. Do not execute legacy cleanup/resume cells blindly.
