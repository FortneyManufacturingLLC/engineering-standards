---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "10 - Example Safety"
version: 0.1.0
status: draft
owner: "Systems Engineering"
authors:
  - "Example Author"
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "Example SRS section with normative safety requirements."
---

# 10 — Example Safety

*(Section status: Under review)*

**Section ID:** 10  
**Related sections:** Example Outputs (not included in this minimal example)  
**Upstream dependencies:** power input state, operator command source  
**Downstream impacts:** field outputs

## 10.1 Purpose and scope

Define example safety requirements for enabling and disabling the example output. In scope:
hardware inhibit, boot safe state and fault timeout. Out of scope: legal certification.

## 10.2 Context and dependencies

- The output stage has a hardware inhibit path independent of firmware.
- The baseline board disables outputs during reset; this behavior must be preserved.
- Assumption: a valid operator command is available when normal operation is requested.

### Definitions

| Term | Definition |
|---|---|
| Safe state | The output is disabled and cannot source or sink field current. |
| Inhibit | The active signal that forces the output stage into the safe state. |

## 10.3 Requirements

| ID | Priority | Category | Requirement | Source / Rationale | Verification |
|---|---|---|---|---|---|
| `R-10-000` | MUST | Safety | The output enters the safe state within 10 ms after the hardware inhibit signal is asserted. | Baseline safety policy; fail-safe review | `A/T`: timing analysis then fault-injection measurement during reset, boot and run |
| `R-10-001` | MUST | Safety | The output remains in the safe state while the controller is in reset or boot. | Reset-default inhibition policy | `T`: boot/reset injection test with output monitor; no active output pulse observed |
| `R-10-002` | SHOULD | Reliability | Loss of the operator communication link for 250 ms moves the output to the safe state. | Fail-safe timeout policy | `T`: communication-loss injection test; safe state measured within 250 ms |

### 10.3.1 Requirement rationale and sources

| Requirement ID | Source (issue/discussion/standard/evidence) | Rationale |
|---|---|---|
| `R-10-000` | Fail-safe review note | Fast disable limits hazard exposure after a fault. |
| `R-10-001` | Baseline audit | Preserves reset-default inhibition from the existing board. |

## 10.4 Acceptance criteria and verification

- `R-10-000` and `R-10-001` require bench fault-injection measurements.
- `R-10-002` requires a recorded communication-loss test; proposed until measured.
- Status and evidence are tracked in the [Traceability Matrix](../TRACEABILITY_MATRIX.md).

| Requirement ID | Verification type | Artifact / location | Pass/fail threshold or criteria |
|---|---|---|---|
| `R-10-000` | `T` | tests/safety_inhibit | Output inactive within 10 ms; no pulse above 0.5 V into test load |
| `R-10-001` | `T` | tests/boot_safe_state | Output remains inactive through reset and boot |
| `R-10-002` | `T` | tests/link_loss (planned) | Output inactive within 250 ms of link loss |

## 10.5 Constraints, assumptions and risks

| ID | Description | Impact | Mitigation / next action | Owner |
|---|---|---|---|---|
| `ISSUE-10-001` | Fault-injection fixture is not built yet. | Medium | Build fixture before phase-1 verification. | Verification Lead |

## 10.6 Options and decision links

| Option ID | Status | Summary | Document |
|---|---|---|---|
| `10-O1` | Approved | Hardware inhibit with firmware timeout | [Example Option](../options/10-O1-example-option.md) |

- **Selected option / ADR:** [10-ADR-001](../adr/10-ADR-001-example-decision.md)

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial example safety section. | Example Author | |
