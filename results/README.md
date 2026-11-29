# Protocol-development results

[`protocol_qualification.csv`](protocol_qualification.csv) records aggregate counts transcribed from the saved outputs of Cells 36 and 63 of `experiment_v2.ipynb`.

| Archetype | Design-8000 | Hardening-4000 | Total |
|---|---:|---:|---:|
| Car-following | 508 | 252 | 760 |
| Merging | 95 | 40 | 135 |
| Total | 603 | 292 | 895 |

These are **intervention-qualified experimental units**, not unique scenes, model predictions, or completed formal cross-model evaluations. Counts across archetypes are summed as units, not deduplicated scene counts. No effect sizes, model comparisons, confidence intervals or hypothesis-test results are reported here.

The source outputs record completed protocol freezes; the underlying per-unit Parquet files and checkpoint artifacts are not included in this repository snapshot. Experiments have not been rerun to reproduce the counts.
