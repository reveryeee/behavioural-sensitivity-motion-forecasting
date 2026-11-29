# Code release v0.1 — development snapshot

## Scope and status

This release preserves the protocol-development logic from the historical `experiment_v2.ipynb` (202 cells; SHA-256 `1fb393bc9431a045e42fb655bb9b475a1282e57e62fe08a5471a99d4b2167111`). The source notebook is the V2 protocol-development notebook, not a model inference or final hypothesis-testing notebook. Car-following and merging protocols were frozen in Cells 36 and 63 respectively; lane-change and intersection-yielding remain in development. The last saved checkpoint was after Cell 80 / before Cell 81.

## Repository contents

- `src/behavioural_sensitivity/geometry.py`: target-centric geometry, lane graph, polygon and containment-first association functions (Cells 5, 11, 15, 17).
- `src/behavioural_sensitivity/history.py`: common target eligibility and agent-history evidence (Cells 6, 9).
- `src/behavioural_sensitivity/interventions.py`: extracted car-following held-out intervention functions and merging W10 profile/trajectory helpers (Cells 35, 59). These functions alone do not implement full feasibility, matching, or paired evaluation.
- `notebooks/01_common_foundations.ipynb` through `05_intersection_yielding_wip.ipynb`: **historical development source snapshots**, not standalone reproductions. Original order and labels preserved; see [source index](notebook_source_index.csv).
- `tests/test_utilities.py`: synthetic component-level smoke tests, not empirical verification.

## Test the extracted helpers

From the repository root, install the minimal dependencies and run:

```bash
python -m pip install -r requirements.txt
PYTHONPATH=src python -m unittest discover -s tests -v
```

Windows PowerShell equivalent:

```powershell
python -m pip install -r requirements.txt
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

## Limitations and changes

- 83 research code cells were retained in the five source snapshots. All saved outputs, metadata, embedded screenshots, checkpoint/resume routines, duplicate draft Cell 70F and the initial Drive cleanup cell were omitted. Historical cache-deletion calls were disabled in the exported notebooks. Source snapshots retain dependencies on prior variables, intermediate files, the Colab runtime and the V1 pilot exclusion manifest. Do not run all cells or assume reproducibility.
- Extracted Python helpers preserve original function bodies; imports and required constants are consolidated. Names are retained to support provenance. They have not been integrated into the historical notebooks or refactored into a complete benchmark pipeline.
- Minimal dependencies are unpinned; a fully pinned AV2/Colab environment remains to be reconstructed. Full notebook dependencies include boto3, pyarrow, shapely, matplotlib and tqdm, among others.
- Raw AV2 scenes, checkpoints, private files, third-party model weights, original output artifacts and V1 model inference code are not included. Dataset and third-party code terms must be respected. The frozen protocol JSON/Markdown and parquet artifacts need separate verification from the original Drive workspace.
- No AV2 experiments have been rerun for this release. Historical qualification counts in the results directory must not be interpreted as completed model evaluations.

## Next steps

Recover frozen protocol artifacts and pilot manifests, review dependency and license requirements, rebuild a portable entry point, verify source against real data, then implement the cross-model evaluation stage.
