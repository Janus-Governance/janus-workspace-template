# Workspace context for AI agents

This file provides governance context for AI-assisted work in this workspace. Fill in the project fields and identify the applicable profile before handling actual governance records.

- Normative specification is [Core Lite v0.2 Stable](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md), tag `janus-core-lite-v0.2.0`.
- Operational guidance is [Janus Framework v0.2.0](https://github.com/Janus-Governance/janus-framework-stack/releases/tag/janus-framework-v0.2.0), tag `janus-framework-v0.2.0`. See the [Framework protocols](https://github.com/Janus-Governance/janus-framework-stack/blob/janus-framework-v0.2.0/protocol/README.md).

## 1. Workspace identity

| Field | Value |
| --- | --- |
| Project | [project name] |
| Accountable human authority | [person or role and scope] |
| Purpose | [what this workspace governs] |
| Applicable profile | [versioned policy or profile] |
| Governed since | [date] |

## 2. Protocol notes

Use the [eight local notes](protocol/README.md) as starting guidance. If sources diverge, apply Core precedence, record the divergence and preserve the revision history.

## 3. Operating rules for agents

1. Collect traceable evidence and report the scope and preflight before proposing changes.
2. Act within the explicit authorization for the requested operation.
3. When an outcome requires explicit human accountability, obtain the prior act from the accountable human authority. The applicable profile resolves the actor and competence. An authorized Audit Writer incorporates the decision in `AUDIT_LOG`. If that writer is unavailable, report incorporation as pending.
4. Treat an unmatched expectation as a finding to investigate. Apply [Core §5](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#5-evidence-model) before asserting verified absence and [Core §6](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#6-omission-detection) before recording a canonical `OMISSION_DETECTED`.
5. Treat the Python helpers and their decision rows as simulations. Use separate storage and the applicable governance profile for actual records.

## 4. Workspace activity record

| Date | Session summary | Decision or authorization reference |
| --- | --- | --- |
| [YYYY-MM-DD] | [what happened] | [reference] |

## 5. Default workspace scope

Project logic belongs in `dev/`. Runtime examples live in `runtimes/`. Use `core/` as a read-only reference and `protocol/` as local guidance. Scope for any write comes from the current authorization.

## 6. Demo files and governance records

`.janus-demo/` contains local, ignored example runs. Each run creates separate case files and preserves previous runs. Apply the append-only requirements in [Core §4](https://github.com/Janus-Governance/janus-governance-core/blob/janus-core-lite-v0.2.0/core/lite/JANUS_CORE_LITE_v0.2.md#4-invariants) to the actual systems of record defined by the project profile.
