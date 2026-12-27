# Protocol 05 — Duplicate Prompt Guard

[Framework v0.2.0 guidance](https://github.com/Janus-Governance/janus-framework-stack/blob/janus-framework-v0.2.0/protocol/duplicate-prompt-guard.md)

Check the prompt ID against recorded instructions and execution evidence before repeating an operation. Apply the original return contract when the prior execution is complete. For a partial prior execution, document the observed state and confirm the scope of any continuation.
