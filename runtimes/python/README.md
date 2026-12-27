# Python quickstart

This standalone simulation requires Python 3.10 or newer and uses the standard library. The [Framework v0.2.0 SDK guide](https://github.com/Janus-Governance/janus-framework-stack/blob/janus-framework-v0.2.0/runtimes/python-sdk/README.md) describes the separate upstream example. [Core Lite v0.2 Stable](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md) defines the governance semantics.

## Run

Run the quickstart from the root of the checkout.

```sh
python3 runtimes/python/run.py
```

```text
[CASE 1 - Happy path]
E+: ['step_a']
E-: []

[CASE 2 - Governance gap]
E+: []
E-: ['step_b']
Simulated OMISSION_DETECTED written to demo JSONL.
Simulated HUMAN_DECISION written to demo JSONL.
Demo files: .janus-demo/run-<id>
```

The printed path is relative to the workspace root and contains these files.

| File | Example records |
| --- | --- |
| `case-1.jsonl` | A `step_a` expectation and its trace |
| `case-2.jsonl` | A `step_b` expectation, a simulated omission row and a simulated decision row |

Each invocation creates a new ignored run directory and keeps prior files. The legacy labels `E+` and `E-` report observed and missing names in the simulation. All generated rows carry `"simulated": true`. The simulated `OMISSION_DETECTED` and `HUMAN_DECISION` rows are noncanonical examples. Both omit fields such as `event_id` and `scope_ref`. Use the event-specific rules in [Core §4](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#4-invariants) and [Core §6](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#6-omission-detection) when working with an actual `AUDIT_LOG`.

## Helper storage

The quickstart passes a separate `events_file` for each case. Without that argument, `janus.expect()`, `trace()`, `evaluate()` and `human_decision()` use `runtimes/python/janus/janus_events.jsonl`, an ignored, cumulative demo file. Each call to `evaluate()` appends a simulated omission row for every still-unmatched name. Repeated calls may therefore write multiple rows for the same name. Pass a fresh `events_file` for an independent simulation and keep real governance records in the project's systems of record.
