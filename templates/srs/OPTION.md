---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "<NN>-O<n> - <Short Title>"
version: 0.1.0
status: proposed
owner: "<option author / working group>"
authors:
  - "<Author Name>"
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "<one-line summary of this option>"
---
<!-- Option / evaluation template. Copy to docs/development/SRS/options/<NN>-O<n>-<slug>.md. -->

# <NN>-O<n> — <Short Title>

*(Option status: Proposed | Favored | In review | Approved | Retired/Deprecated)*

**Option ID:** `<NN>-O<n>`  
**Section:** `<NN> — <Section Title>`  
**Related requirements:** `R-<NN>-000`, `R-<NN>-001`  
**Related ADRs:** `<NN>-ADR-###` (planned or linked)  
**Authors:** <names>  
**Created / Last updated:** YYYY-MM-DD

## 1. Summary

Briefly describe the option's intent, scope and distinguishing concept.

## 2. Problem, goals and non-goals

- **Problem:** <what need/gap this option addresses>
- **Goals:** satisfies `R-…`; addresses `C-…` (constraints/considerations).
- **Non-goals:** <what this option explicitly does not cover or prioritise>

## 3. Requirements fit

| Requirement ID | How this option satisfies it | Conflict / caveat |
|---|---|---|
| `R-<NN>-000` | <direct satisfaction or partial fit> | <none or detail> |

## 4. Architecture / approach

- Core concept and primary components/boundaries.
- Process/data/power/signal flow summary (diagram optional).
- Integration context and compatibility.

```mermaid
flowchart LR
  A[Input / source] --> B[Processing / mechanism]
  B --> C[Output / result]
```

## 5. Interfaces and contracts

- Public contracts/APIs/schemas/signals and versioning/compatibility rules.
- Discovery/registration/configuration mechanism.
- Link to requirement IDs that define these contracts.

## 6. Dependencies and constraints

- Runtime/libraries/toolchain, OS/hardware, external services, standards.
- Safety, licensing, compliance, sourcing or manufacturing constraints.

## 7. Security, privacy and safety

- Threats/hazards and mitigations; failure modes and fail-safe behaviour.
- Secrets/data handling; privacy/compliance implications (if any).

## 8. Performance, sizing and cost

- Latency/throughput/accuracy/thermal/electrical targets with conditions.
- Resource budgets (CPU/RAM/power/area/current), scalability and cost model.

## 9. Operability and diagnostics

- Logging, metrics/health, configuration, diagnostics, error capture and recovery.

## 10. Packaging, rollout and migration

- Packaging/distribution; rollout/migration from current state; backout plan.
- Supported environments/populations/options.

## 11. Risks and failure modes

| ID | Risk / failure mode | Likelihood | Impact | Mitigation / trigger |
|---|---|---|---|---|
| `RISK-<NN>-O<n>-1` | <risk> | Medium | High | <mitigation> |

## 12. Alternatives considered

| Option | Summary | Why not selected / when preferable |
|---|---|---|
| `<NN>-O?` | <short description> | <trade-off> |

## 13. Validation plan and evidence

- Success criteria mapped to requirements.
- Prototype/test/benchmark/measurement steps, pass thresholds and artifacts.
- Evidence dates and conditions; link results.

## 14. Effort and complexity

| Area | Effort (Low/Medium/High) | Notes |
|---|---|---|
| Interfaces | | |
| Implementation | | |
| Testing/verification | | |
| Packaging/maintenance | | |

## 15. Community/ecosystem impact

- Contributor/developer implications, compatibility with existing tools/workflows,
  third-party/vendor effects.

## 16. References

- SRS section: [<NN> — <Section Title>](../sections/<NN>-<slug>.md)
- ADRs: <links>
- Prior work/benchmarks/issues: <links>

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | YYYY-MM-DD | Initial option draft. | <Author> | |
