# Original experiment artifacts to recover

The notebook records the following external files written to the original `Experimental_Protocol_v2/` directory. They were not attached with the notebook. Their existence today, checksums and contents have not been independently verified. Do not publish AV2 scene-level data or third-party assets without checking applicable permissions.

## Protocol exports (original filenames)

- `protocol/cf_relevant_selector_frozen.json` (Cell 23)
- `protocol/cf_control_protocol_frozen.json` (Cell 28)
- `protocol/car_following_v2_FROZEN.json` and `.md` (Cell 36)
- `protocol/merging_relevant_selector_v2_FROZEN.json` and `.md` (Cell 51)
- `protocol/merging_control_selector_v2_FROZEN.json` and `.md` (Cell 55)
- `protocol/merging_intervention_v2_FROZEN.json` and `.md` (Cell 63)

## Manifests

- `manifests/v2_pilot_exposure_manifest.parquet`
- `manifests/v2_train_scene_manifest.parquet`
- `manifests/v2_full_val_scene_manifest.parquet`
- `manifests/v2_train_protocol_pool.parquet`

## Final protocol-qualified development units

- `cf_units_design_intervention_frozen.parquet`
- `cf_units_hardening_intervention_frozen.parquet`
- `merging_units_TRCI_design_8000_FROZEN.parquet`
- `merging_units_TRCI_hardening_4000_FROZEN.parquet`

## Resume checkpoints

- `checkpoints/after_intersection_cell80_before_cell81/` — saved checkpoint verification passed in the historical notebook. Recover the full folder before resuming Cell 81.
- Lane-change checkpoint after Cell 76: recover the saved state before running deferred Cell 77A. The P3 selector is not finally frozen.

## Recovery sequence

1. Retrieve the original JSON/Markdown exports and compare against reconstructed specifications. Preserve any differences and record their provenance.
2. Recover manifests, qualified units and checkpoint state locally. Verify expected counts and split membership before any new run.
3. Review dataset and third-party code terms before deciding whether any scene-level files can be made public. Keep restricted/raw data outside Git.
4. Resume the route/motion consistency audit (Cell 81); the 1,003 basic topology survivors are not valid R labels. Do not freeze any new intersection thresholds until that audit is complete.
5. Resume the locked full Design-8000 lane-change run (Cell 77A) when intentionally switching back to that branch.

This inventory is not a live Google Drive listing and does not establish that the external files still exist.
