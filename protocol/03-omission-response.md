# Protocol 03 — Omission Response

[Framework v0.2.0 operational guidance](https://github.com/Janus-Governance/janus-framework-stack/blob/janus-framework-v0.2.0/protocol/omission-response.md)

First identify the finding. Verified absence under [Core §5](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#5-evidence-model) requires a prior versioned expectation, a deterministic scope and cutoff, determinable due status, applicable schema context and a reproducible observation. A canonical `OMISSION_DETECTED` must meet [Core §6](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#6-omission-detection) and enter `AUDIT_LOG` through an authorized Audit Writer.

Framework v0.2.0 ties `HUMAN_VERDICT` to the Audit Writer boundary and requires human confirmation for an omission to count as governed truth in its operational flow. Apply Core where those rules diverge. Under [Core §4](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#4-invariants), the accountable human authority makes the decision and the authorized Audit Writer incorporates that prior act as `HUMAN_DECISION`. A profile may represent a verdict within that event. `HUMAN_VERDICT` is outside Core's canonical event inventory.

Core §6 permits recording an `OMISSION_DETECTED` that meets §5 and §6 without a prior human confirmation. The applicable policy determines when human accountability is required. Core §6 governs later evaluation and the preservation of historical omission events.

The [Python demo](../runtimes/python/README.md) compares names and emits a simulated row for an unmatched expectation.
