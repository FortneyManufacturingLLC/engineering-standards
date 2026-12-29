# Model and application operating policies

An operating policy records a complete effective configuration for an exact hardware
subject and application. Use it for configurable fault/recovery, access, service or
actuator behavior governed by requirement IDs. Requirements and equipment choices belong
in the consuming project.

## Controlled data contract

Models optionally declare `operating_policies` as a list of project-relative `path` and
`sha256` references. Each referenced JSON object uses `engineering-operating-policy/v1`
and contains the fields in the [synthetic template](../../templates/srs/family/operating-policy.json).

| Field | Meaning |
|---|---|
| id | Unique policy identity within the selected model |
| subject | Exact model, PCB revision, assembly revision and assembly variant |
| application | Named application/configuration selection |
| status | Proposed or verified configuration/evidence state |
| requirements | Nonempty applicable source-requirement IDs |
| conditions | Scope, assumptions and operating boundaries |
| verification | Procedure or controlled verification-plan reference |
| configuration | Complete effective configuration as a nonempty finite JSON object |
| verification_sources | Optional controlled local procedure/acceptance documents as path/hash references |

The family resolver verifies content locks, exact subject identity, requirement references,
nonblank context and policy identities. A verified policy requires verified evidence for
all of its source requirements in the selected model context. The resolved manifest includes
the selected configuration and its controlled source identity. Conformance reports list
policy status separately. Existing consumers without policies retain their prior output.

The reference hash is part of `board.json` and therefore the evidence context. A policy
content change requires a new lock and makes old context-bound evidence stale. Text hashes
follow the existing normalized-line-ending rule. Consumers validate their domain-specific
configuration semantics and release criteria through normal project entry points.
Use `verification_sources` when local procedure or acceptance documents define the policy's
meaning. Their content locks are checked during resolution. Editing those documents requires
refreshing their policy references, which changes the model's policy/evidence context.

## Configuration ownership and acceptance

Model configuration describes assembled capabilities, electrical/thermal limits, driver
truth tables, shared domains and independent protection. Application configuration binds
equipment, physical process-safe states, sequencing, deadlines, permissions and recovery
within the verified model envelope. Record a complete configuration for each selection.
The shared loader performs no implicit override merge or runtime actuation.

Defaults identify their proposal/evidence status. Derive hardware trip limits and response
deadlines from component ratings, sensing uncertainty, thermal dynamics and time-to-harm
analysis. A disabled output has an electrical state and a separate physical process result.
Qualify motor coast/brake/hold, spring-return equipment and powered transitions for their
fault and total-power-loss conditions. Bind driver mode and polarity explicitly.

Distinguish omitted optional monitoring from failed selected protective feedback. Define
fault containment, latching, cause-clear conditions, recovery dwell, authorized rearm and
fresh-command handling. Changes to these selections require affected-case requalification.

Access policies identify initial interface state, commissioning authority, device identity,
authentication, least privilege, privileged changes, session/recovery behavior and secret
handling. Validate authentication load and session expiry alongside deterministic-control
requirements. Mechanisms and numeric defaults are consumer implementation decisions.

Structural validation establishes traceable configuration. Physical fault injection and
security/behavior tests establish evidence for the selected configuration. Keep their
results and limitations explicit.
