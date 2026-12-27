# Janus Workspace Template

[![Use this template](https://img.shields.io/badge/Use_this_template-2ea44f?style=for-the-badge)](../../generate)

A minimal starting point for Janus-governed workspaces. The quickstart requires Python 3.10 or newer and uses the standard library.

## Versioned references

| Role | Source |
| --- | --- |
| Normative governance specification | [Core Lite v0.2 Stable](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md) · [`janus-core-lite-v0.2.0`](https://github.com/Janus-Governance/janus-governance-core/releases/tag/janus-core-lite-v0.2.0) |
| Implementation guidance and examples | [Janus Framework v0.2.0](https://github.com/Janus-Governance/janus-framework-stack/releases/tag/janus-framework-v0.2.0) · [Runtime guide](https://github.com/Janus-Governance/janus-framework-stack/blob/janus-framework-v0.2.0/docs/runtime-model.md) |

Core governs semantics. Framework guidance, the Template and its demos have an illustrative or operational scope.

## Quickstart

For a new workspace, use the template on GitHub and clone the generated repository. For a pull request review, set the PR number in the commands below to check out the proposed revision.

```sh
git clone --no-checkout https://github.com/Janus-Governance/janus-workspace-template.git
cd janus-workspace-template
pr_number=1
git fetch origin "refs/pull/$pr_number/head"
git switch --detach FETCH_HEAD
```

Run the quickstart from the root of the generated workspace or the review checkout.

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

The demo prints its run directory relative to the workspace root. Open `case-1.jsonl` and `case-2.jsonl` there to inspect the example rows. Each invocation creates a new directory and keeps earlier runs. The label `<id>` denotes the generated part of the directory name.

## What the demo shows

- Case 1 records an expected trace and displays `step_a` under `E+`.
- Case 2 leaves an expected trace missing and appends simulated omission and decision rows.
- All JSONL rows carry `"simulated": true`. The display labels `E+` and `E-` summarize names in the demo. Verified evidence follows [Core §5](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#5-evidence-model). Actual decisions require accountable human authority and an authorized Audit Writer under [Core §4](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#4-invariants).

See the [Python demo guide](runtimes/python/README.md) for file layout and scope.

## Adapt to your workflow

1. Fill in [CONTEXT_FOR_AI.md](CONTEXT_FOR_AI.md) with your project identity, scope and applicable profile.
2. Put your project logic in [dev/](dev/). Use a separate integration for the project's systems of record and Audit Writer.
3. Use the local [protocol notes](protocol/README.md) alongside the pinned Framework guidance. Run the Python demo to explore the example flow.
