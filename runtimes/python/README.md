# Python quickstart

This standalone simulation uses the Python standard library. The [Framework v0.2.0 SDK guide](https://github.com/Janus-Governance/janus-framework-stack/blob/janus-framework-v0.2.0/runtimes/python-sdk/README.md) describes the separate upstream example. [Core Lite v0.2 Stable](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md) defines the governance semantics.

## Run

From the root of a checkout:

```sh
python3 runtimes/python/run.py
```

```text
[CASE 1 — Happy path]
E+: ['step_a']
E-: []

[CASE 2 — Governance gap]
E+: []
E-: ['step_b']
Simulated OMISSION_DETECTED written to demo JSONL.
Simulated HUMAN_DECISION written to demo JSONL.
Demo files: .janus-demo/run-<id>
```

The printed directory contains these files.

| File | Example records |
| --- | --- |
| `case-1.jsonl` | A `step_a` expectation and its trace |
| `case-2.jsonl` | A `step_b` expectation, a simulated omission row and a simulated decision row |

Each invocation creates a new ignored run directory and keeps prior files. The legacy labels `E+` and `E-` report observed and missing names in the simulation. All generated rows carry `"simulated": true`. Actual evidence and canonical governance events require the conditions and authority defined by [Core §§4–7](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#4-invariants). The quickstart validates an illustrative flow.
