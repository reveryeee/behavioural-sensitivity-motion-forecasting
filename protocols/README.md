# Experimental protocol specifications (V2)

These JSON records reconstruct the protocol definitions from the original development notebook and its saved execution outputs. They are **not byte-identical copies of the original Google Drive exports**, and are not directly executable configuration files. Unknown runtime fields are `null` or omitted within summary objects, with unresolved fields recorded in `provenance`. Original freeze timestamps and per-unit files were not available. No thresholds were changed and no experiments were rerun.

| Component | Source cell | Status |
|---|---|---|
| [Car-following R](car_following/relevant_selector.json) | 23 | Frozen |
| [Car-following C](car_following/matched_control.json) | 28 | Frozen |
| [Car-following complete protocol](car_following/full_protocol.json) | 36 | Frozen |
| [Merging R](merging/relevant_selector.json) | 51 | Frozen |
| [Merging C](merging/matched_control.json) | 55 | Frozen |
| [Merging I](merging/intervention.json) | 63 | Frozen |
| [Lane-change R](lane_change/relevant_selector_prelock.json) | 74 | Pre-hardening locked, NOT finally frozen |
| [Dataset governance](dataset_governance.json) | 2–4, 36 | Recorded split policy |
| [Research status](research_status.json) | Checkpoint after 80 | Development snapshot |

R = relevant agent; C = matched control; I = counterfactual intervention. The records retain original field names where possible, including historical H5 terminology; these are not claims of successful hypothesis testing. The complete car-following protocol defines A as archetype in the unit tuple, while I denotes intervention.

The main final evaluation split specified in Cell 36 is Full-Val; Clean-Val excludes the 300 V1 pilot-exposed scenes and serves as a robustness check. No validation-based retuning is permitted. Neither final evaluation has yet been run in V2.

See [qualification audit](../results/protocol_stage_counts.csv) for observed counts. These are counts of protocol-development units, not evaluated predictions, unique scenes across archetypes, or measured model response effects.
