<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# 10 - Example Safety

*(Status: Under review)*

**Section ID:** 10
**Version:** 0.1.0
**Editors:** Example Author
**Last Updated:** 2026-12-24
**Related Sections:** Example Outputs (not included in this minimal example)
**Upstream Dependencies:** power input state, operator command source
**Downstream Impacts:** field outputs

---

## 10.1 Purpose & Scope

Define example safety requirements for enabling and disabling the example output. In scope:
hardware inhibit, boot safe state and fault timeout. Out of scope: legal certification.

## 10.2 Context

- The output stage has a hardware inhibit path independent of firmware.
- The baseline board disables outputs during reset; this behavior must be preserved.
- Assumption: a valid operator command is available when normal operation is requested.

## 10.3 Legacy Comparison

| Area / Theme | Legacy Behavior | Identified Limitation | Modernization Opportunity | Reference / Source |
|---|---|---|---|---|
| Output enable | Firmware-only enable | Firmware could fault before disable | Hardware inhibit path | Fail-safe review |
| Boot state | Outputs default off | Not previously measured | Boot/reset injection test | Baseline audit |

> **Informative:** Background only; does not impose requirements.

## 10.4 Definitions

| Term | Definition |
|---|---|
| **Safe state** | The output is disabled and cannot source or sink field current. |
| **Inhibit** | The active signal that forces the output stage into the safe state. |

---

> **Requirement Grammar (RFC-2119):**
> - **MUST / MUST NOT** = mandatory; test must exist.
> - **SHOULD / SHOULD NOT** = strong recommendation; justify exceptions.
> - **MAY** = optional; document enabling conditions.
>
> **Clarity Checklist:** Avoid weak words: *fast, robust, user-friendly, handle, support,
> adequate,* etc. Prefer measurable forms. Each requirement: single behavior, single actor,
> single condition, single metric.

## 10.5 Requirements

| ID | Priority | Category | Summary | Source / C-IDs | Key Metrics / Verification |
|---|---|---|---|---|---|
| R-EX-010 | MUST | Safety | Output enters the safe state within 10 ms after the hardware inhibit signal is asserted. | C1; fail-safe review | A/T: timing analysis then fault-injection measurement at reset, boot and run |
| R-EX-011 | MUST | Safety | Output remains in the safe state while the controller is in reset or boot. | C2; reset-default inhibition policy | T: boot/reset injection with output monitor; no active output pulse observed |
| R-EX-012 | SHOULD | Reliability | Loss of the operator communication link for 250 ms moves the output to the safe state. | Fail-safe timeout policy | T: communication-loss injection; safe state measured within 250 ms |

> **Normative:** Each requirement must be objectively testable and traceable to a verification artifact.

### 10.5.1 Requirement Sources & Rationale

| Req ID | Source (issue/discussion/standard) | Rationale (one line) |
|---|---|---|
| R-EX-010 | Fail-safe review note | Fast disable limits hazard exposure after a fault. |
| R-EX-011 | Baseline audit | Preserves reset-default inhibition from the existing board. |
| R-EX-012 | Fail-safe timeout policy | Link loss must not leave an actuator driven indefinitely. |

---

## 10.6 Acceptance Criteria & Verification

- R-EX-010 and R-EX-011 require bench fault-injection measurements.
- R-EX-012 requires a recorded communication-loss test; proposed until measured.
- Evidence status is tracked in the section traceability table.

### 10.6.1 Requirement-to-Verification Map

| Req ID | Verification Type | Artifact / Location | Pass/Fail Threshold |
|---|---|---|---|
| R-EX-010 | Fault-injection test | `tests/safety_inhibit` (planned) | Output inactive within 10 ms; no pulse above 0.5 V into test load |
| R-EX-011 | Boot/reset test | `tests/boot_safe_state` (planned) | Output remains inactive through reset and boot |
| R-EX-012 | Link-loss test | `tests/link_loss` (planned) | Output inactive within 250 ms of link loss |

---

## 10.7 Constraints

- Hardware inhibit dominates the output enable path and is independent of firmware.
- Output safe state must be the reset default.

## 10.8 Risks & Open Issues

| ID | Description | Impact | Mitigation / Status | Owner |
|---|---|---|---|---|
| ISSUE-10-1 | Fault-injection fixture is not built yet. | Medium | Build fixture before phase-1 verification. | Verification Lead |

## 10.9 Design Considerations

| ID | Consideration | Description |
|---|---|---|
| C1 | Disable latency | Fault exposure grows with disable latency; 10 ms chosen for the example. |
| C2 | Reset default | Output enable must be pulled inactive while the controller is in reset. |

### 10.9.1 Assumptions & Preconditions

- A valid operator command is available during normal operation.
- Bench instrumentation can measure output state within 1 ms resolution.

---

## 10.10 Option Overview

| Option ID | Status | Type / Theme | Description | Reference Document |
|---|---|---|---|---|
| 10-O1 | Approved | Hardware inhibit + firmware timeout | Hardware inhibit dominates; firmware requests safe state on link loss. | [10-O1 - Example Option](10-O1%20-%20Example%20Option.md) |

> **Informative:** These are explored alternatives, not binding requirements.

## 10.11 Comparison Matrix

| Attribute / Criteria | 10-O1 | 10-O2 (hypothetical) |
|---|---|---|
| Core Approach | Hardware inhibit + firmware timeout | Firmware-only disable |
| Implementation Effort | Medium | Low |
| Maintainability | High | Medium |
| Risk Level | Low | High |

## 10.12 Decision Matrix

### 10.12.1 Weighting Method

| Criterion | Rationale for Inclusion | Weight |
|---|---|---|
| Safety independence | Hardware path is independent of firmware | 0.50 |
| Verification effort | Bench tests and fixture cost | 0.25 |
| Maintainability | Complexity and testability | 0.25 |
| **Total** |  | **1.0** |

### 10.12.2 Scoring Scale

| Score | Meaning | Qualitative Description |
|---|---|---|
| **1** | Very Poor | Fundamentally unsuited; major blockers. |
| **3** | Adequate | Meets minimal expectations with caveats. |
| **5** | Excellent | Ideal fit; strong performance and maintainability. |

### 10.12.4 Weighted Scoring Table

| Criterion | Weight | 10-O1 | 10-O2 |
|---|---|---|---|
| Safety independence | 0.50 | 5 | 1 |
| Verification effort | 0.25 | 3 | 5 |
| Maintainability | 0.25 | 4 | 3 |
| **Weighted Total** | **1.0** | **4.25** | **2.5** |

### 10.12.5 Decision Summary

**Selected Option:** 10-O1 - Example Option  
**Rationale:** Only the hardware inhibit path satisfies reset/boot independence without relying on firmware.  
**Formal Record:** [10-ADR-001 - Example Decision](10-ADR-001%20-%20Example%20Decision.md)

---

## 10.13 Evaluation & Verification

- Bench fault-injection at reset, boot, run and link loss, measuring output state and time.
- Acceptance thresholds: R-EX-010 ≤ 10 ms; R-EX-012 ≤ 250 ms.

## 10.14 Implementation Policy

- Keep the hardware inhibit independent of firmware; firmware may only request the same safe
  state through the documented timeout path.
- Any change to the inhibit path requires updating this section and its ADR.

## 10.15 Community Sentiment

- Example only: no community discussion has been held for this illustrative section.

---

## 10.16 Traceability

| Requirement ID | Related Option(s) | ADR(s) | Verification Artifact | Implementation Reference |
|---|---|---|---|---|
| R-EX-010 | 10-O1 | 10-ADR-001 | `tests/safety_inhibit` (planned; not run) | TBD |
| R-EX-011 | 10-O1 | 10-ADR-001 | `tests/boot_safe_state` (planned; not run) | TBD |
| R-EX-012 | 10-O1 | 10-ADR-001 | `tests/link_loss` (planned; fixture pending ISSUE-10-1) | TBD |

---

## 10.17 Conformance

An implementation **conforms** to this section when:
1) All **MUST** requirements are satisfied and verified by mapped artifacts;
2) All **SHOULD** requirements are either satisfied or explicitly waived with justification;
3) No **MUST NOT** requirement is violated.

---

## Standards Context

This template aligns with **ISO/IEC/IEEE 29148:2018** (*Systems and Software Requirements
Specification*) and **IEEE 1016:2017** (*Software Design Description*).

> **Normative content**: measurable, testable requirements (**MUST/SHOULD/MAY**).
> **Informative content**: context, rationale, and design exploration.
> **Traceability**: every requirement links to a verification method and code artifact.

---

## Section Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Initial example safety section. | Example Author | |
