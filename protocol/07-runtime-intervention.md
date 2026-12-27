# Protocol 07 — Runtime Intervention

[Framework v0.2.0 guidance](https://github.com/Janus-Governance/janus-framework-stack/blob/janus-framework-v0.2.0/protocol/runtime-intervention-rules.md)

When intervention is needed, report the finding and preserve the associated evidence. Follow the project's intervention scope and authorization. Framework's cleanup of generated artifacts applies to disposable outputs only.

Exclude canonical `MANAGEMENT_LOG`, `SCHEMA_LOG` and `AUDIT_LOG` history and their retained evidence from cleanup, including records stored under a directory named `logs/`. [Core §4](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#4-invariants) permits compaction when an equivalent, verifiable append-only representation is preserved.
