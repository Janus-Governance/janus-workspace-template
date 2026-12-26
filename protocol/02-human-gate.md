# Protocol 02 — Human Gate

[Framework v0.2.0 guidance](https://github.com/Janus-Governance/janus-framework-stack/blob/janus-framework-v0.2.0/protocol/human-gate-rules.md)

Certain decisions require explicit human accountability. Obtain the prior act from a human authority whose actor reference and competence resolve under the applicable profile. An authorized Audit Writer incorporates the `HUMAN_DECISION` in `AUDIT_LOG` using resolvable prior object references. See [Core §4](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#4-invariants).

The [second quickstart case](../runtimes/python/README.md) includes a simulated decision row. Use `janus.human_decision()` only for demo data.
