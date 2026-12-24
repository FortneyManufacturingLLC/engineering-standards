<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- Example compact SRS (org extension). Uses the same conventions as the AgOpenGPS-Nexus SRS templates. -->

# Example Field Node System Requirements Specification (SRS)

*(Status: Proposed)*

**Version:** 0.1.0
**Authors:** Example Author
**Reviewers:** Systems Engineering
**Created:** 2026-12-24
**Last Updated:** 2026-12-24

> **Compact profile:** org extension for a board, firmware component, library or single
> subsystem. See the [SRS standard](../../standards/srs/README.md). This is a deliberately
> small example used to demonstrate the standard and validator; it is not a product
> commitment.

---

## 1. Purpose & Scope

- **Purpose:** Show how a compact board/firmware SRS captures measurable requirements,
  verification and change history in one document.
- **In Scope:** Field power input, one protected digital output and boot safe state.
- **Out of Scope:** Mechanical enclosure, radio certification, production test fixtures.

## 2. Context & Constraints

- The board is a 12/24 V nominal field controller with one protected output rated for the
  example load.
- The output stage includes hardware inhibit; firmware cannot enable the output during reset.
- **C1:** Upstream harness provides a 2 A fuse and reverse-polarity protection.
- **C2:** The load is a resistive/inductive 12 V actuator requiring at least 1 A.

## 3. Requirements

Requirements follow the RFC-2119 grammar: **MUST / MUST NOT** = mandatory with a test;
**SHOULD / SHOULD NOT** = strong recommendation; **MAY** = optional.

| ID | Priority | Category | Summary | Source / C-IDs | Key Metrics / Verification |
|---|---|---|---|---|---|
| R-EX-001 | MUST | Electrical | Field input operates from 8 V to 36 V continuous with the 24 V nominal load connected. | C1; field systems spec | T: bench sweep at 8, 12, 24 and 36 V; output remains in regulation |
| R-EX-002 | MUST | Electrical | Output sources at least 1 A continuous into a 12 V load at 25 °C ambient with the output enabled. | C2; load review | A/T: thermal analysis then 30-minute 1 A load test with case temperature below the part limit |
| R-EX-003 | MUST | Safety | Output is disabled within 10 ms of the hardware inhibit signal asserting during reset, boot or run. | Fail-safe policy | T: fault-injection test at reset, boot and steady state; measure output state and time |
| R-EX-004 | SHOULD | Interface | Output supports static and PWM control from 10 Hz to 25 kHz with 0 % and 100 % duty. | Application target | T: oscilloscope capture across the frequency range and duty extremes |

### 3.1 Requirement Sources & Rationale

| Req ID | Source (issue/discussion/standard) | Rationale (one line) |
|---|---|---|
| R-EX-001 | Field systems spec; C1 | Matches the harness supply window. |
| R-EX-002 | Load review; C2 | Covers the example actuator's nominal demand. |
| R-EX-003 | Fail-safe policy | Reset/boot must not create an unintended output pulse. |

## 4. Acceptance Criteria & Verification

- R-EX-001 and R-EX-002 are planned until first-article bench measurements are linked.
- R-EX-003 requires a measured fault-injection record; schematic review alone is not
  sufficient.
- R-EX-004 will be captured with an oscilloscope test record.

| Req ID | Verification Type | Artifact / Location | Pass/Fail Threshold |
|---|---|---|---|
| R-EX-001 | Test | tests/input_range | No dropout or damage at 8–36 V with nominal load |
| R-EX-002 | Analysis / Test | tests/load_1A | Case temperature below part limit after 30 minutes at 1 A, 25 °C ambient |
| R-EX-003 | Test | tests/safety_inhibit | Output inactive within 10 ms; no active pulse during reset/boot |
| R-EX-004 | Test | tests/pwm_sweep | Correct duty and frequency across the range; 0 % and 100 % static levels |

## 5. Constraints, Risks & Open Issues

- **Constraints:** 8–36 V field input; hardware inhibit independent of firmware.
- **Design considerations:** Integrated protected half-bridge vs discrete FET stage;
  integrated stage preferred for protection and board area in this example.

| ID | Risk / Open Issue | Impact | Mitigation / Next Action | Owner |
|---|---|---|---|---|
| ISSUE-EX-1 | Output brownout behaviour below 8 V is not yet characterised. | Medium | Add a brownout test in the next test-plan revision. | Systems Engineering |

## 6. Options & Decisions

- **Selected approach:** integrated protected half-bridge with hardware inhibit. A discrete
  FET stage was considered but adds protection parts and board area for this example.
- Significant decisions in real projects belong in ADR files using the upstream template.

## 7. Traceability & Conformance

- Every requirement above has a priority, source/C-ID and verification metric; evidence is
  tracked in the verification table.
- **Conformance:** an implementation conforms when all MUST requirements are verified, all
  SHOULD requirements are met or explicitly waived with justification, and no MUST NOT
  requirement is violated.

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Initial compact SRS example. | Example Author | |
