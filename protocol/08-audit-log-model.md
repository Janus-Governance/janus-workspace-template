# Protocol 08 — Audit Log Model

[Framework v0.2.0 glossary](https://github.com/Janus-Governance/janus-framework-stack/blob/janus-framework-v0.2.0/docs/glossary.md)

[Core §3](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#3-ontology) defines the logical `AUDIT_LOG` for canonical `HUMAN_DECISION` and `OMISSION_DETECTED` events. Apply [Core §4](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#4-invariants) for append-only history, event identity and authorized incorporation. Profile records may share physical storage when the logical boundary is preserved.

The [Python demo](../runtimes/python/README.md) writes simulated `expect`, `trace` and `governance` rows to separate, local JSONL files. Each row carries `"simulated": true`. The example files are for inspecting the demo.
