# Research Roadmap

This roadmap records the last documented V2 experimental checkpoint and proposed next milestones. The repository is a development snapshot, not a fully validated benchmark release.

## Current baseline — V0.1

- V1: preliminary pilot experiments with QCNet and RealMotion-I (historical research record).
- V2: dataset governance and protocol development workflow established.
- Car-following and merging: relevant-agent (R), matched-control (C), and intervention (I) protocols frozen in the historical notebook.
- 895 intervention-qualified units across Design and Hardening subsets; not formal cross-model evaluation results.
- Lane-change: P3 relevant selector pre-hardening locked; 5/5 held-out visual QA accepted; full Design-8000 run not executed.
- Intersection-yielding: exploratory Cells 78–80 complete; no final R selector or thresholds frozen.

## V0.2 — Complete Experimental Protocols

### Priority 1: Recover the original artifacts
- [ ] Locate the original Google Drive protocol exports and checkpoint files.
- [ ] Verify manifests, protocol identities, and checkpoint integrity against the historical notebook.
- [ ] Record any missing artifacts or environment dependencies; do not claim independent reproduction until verified.

### Priority 2: Resume intersection-yielding
- [ ] Resume after Cell 80 / before Cell 81.
- [ ] Consolidate the 546 unique T–R candidate pairs and 1,805 lane-pair hypotheses; audit route/motion consistency.
- [ ] Examine topology survivors and possible merging contamination before selecting conflict-distance, ETA or crossing-angle thresholds.
- [ ] Develop, validate and freeze R, C and I protocols using the prescribed development subsets.

### Priority 3: Complete lane-change
- [ ] Resume deferred Cell 77A with unchanged locked P3 selector on full Design-8000.
- [ ] Review qualification counts and qualitative evidence; document the final R freeze decision.
- [ ] Develop and validate matched-control and intervention protocols.

### Exit criteria
- [ ] All four archetypes have documented R/C/I specifications and qualification evidence.
- [ ] Protocol versions, dataset manifests and known limitations are recorded.

## V0.3 — Systematic Model Evaluation (planned)

- [ ] Restore and validate model adapters and evaluation dependencies.
- [ ] Generate qualified evaluation units using frozen protocols and document the experimental configuration.
- [ ] Run paired baseline, relevant-agent intervention and matched-control intervention predictions across selected models.
- [ ] Use Full-Val for the main formal evaluation and Clean-Val for a pilot-exposure robustness check, consistent with the V2 protocol.
- [ ] Assess directionality, contrast, monotonicity and ranking; document cross-model and cross-scenario generalisation.
- [ ] Report uncertainty, failures and limitations; plan robustness extensions where appropriate.

## V1.0 — Research Report and Reproducible Benchmark (planned)

- [ ] Complete statistical analysis and report results, including null or negative findings.
- [ ] Document environment, inputs, execution order, and reproducibility checks.
- [ ] Audit third-party licenses and data redistribution constraints before release.
- [ ] Prepare a research manuscript or technical report and archive an appropriate versioned release.

## Maintenance

Track concrete tasks in [GitHub Issues](https://github.com/reveryeee/behavioural-sensitivity-motion-forecasting/issues) and group them under [Milestones](https://github.com/reveryeee/behavioural-sensitivity-motion-forecasting/milestones). Update this file only when the documented research state changes. Close tasks after recording supporting evidence, not merely after uploading documentation.

## Provenance

Historical status: `experiment_v2.ipynb`, checkpoint after Cell 76 and checkpoint after Cell 80. The milestones and priorities above are proposed planning decisions, not newly executed experiments. See [protocol summary](protocol_v2.md), [artifact inventory](recovery_artifact_inventory.md) and [research status](../protocols/research_status.json).
