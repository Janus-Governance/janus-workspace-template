# Protocol 03 — Omission Response

[Framework v0.2.0 operational guidance](https://github.com/Janus-Governance/janus-framework-stack/blob/janus-framework-v0.2.0/protocol/omission-response.md)

First identify the finding. Verified absence under [Core §5](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#5-evidence-model) requires a prior versioned expectation, a deterministic scope and cutoff, determinable due status, applicable schema context and a reproducible observation. A canonical `OMISSION_DETECTED` must meet [Core §6](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#6-omission-detection) and enter `AUDIT_LOG` through an authorized Audit Writer.

Core governs omission validity. When human judgment is required, apply `HUMAN_DECISION` under Core and the applicable profile. The Framework protocol's `HUMAN_VERDICT` wording describes operational review. Core §6 governs later evaluation and the preservation of historical omission events.

The [Python demo](../runtimes/python/README.md) compares names and emits a simulated row for an unmatched expectation.
