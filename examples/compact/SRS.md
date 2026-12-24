---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "Example Field Node System Requirements Specification"
version: 0.1.0
status: draft
owner: "Systems Engineering"
authors:
  - "Example Author"
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "Minimal compact SRS example; not a real product specification."
---
<!-- Example compact SRS that passes scripts/validate_srs.py --profile compact -->

# Example Field Node System Requirements Specification (SRS)

> This is a deliberately small example used to demonstrate the
> [SRS standard](../../standards/srs/README.md) and validate tooling. It is not a product
> commitment.

## 1. Purpose and scope

- **Purpose:** Show how a compact board/firmware SRS captures measurable requirements,
  verification and change history in one document.
- **In scope:** Field power input, one protected digital output and boot safe state.
- **Out of scope:** Mechanical enclosure, radio certification, production test fixtures.

## 2. Context, constraints and assumptions

- The board is a 12/24 V nominal field controller with one protected output rated for the
  example load.
- The output stage includes hardware inhibit; firmware cannot enable the output during reset.
- Assumption: the upstream harness provides a 2 A fuse and reverse-polarity protection.

## 3. Requirements

| ID | Priority | Category | Requirement | Source / Rationale | Verification |
|---|---|---|---|---|---|
| `R-EX-001` | MUST | Electrical | The field input operates from 8 V to 36 V continuous with the 24 V nominal load connected. | Field systems spec; bench supply range | `A/T`: input-range analysis then bench sweep at 8, 12, 24 and 36 V |
| `R-EX-002` | MUST | Electrical | The output sources at least 1 A continuous into a 12 V load at 25 °C ambient with the output enabled. | Load review; channel class | `A/T`: thermal analysis then 30-minute load test at 1 A with measured case temperature below the part limit |
| `R-EX-003` | MUST | Safety | The output is disabled within 10 ms of the hardware inhibit signal asserting during reset, boot or run. | Fail-safe policy | `T`: fault-injection test at reset, boot and steady state; measure output state and time |
| `R-EX-004` | SHOULD | Interface | The output supports both static and PWM control from 10 Hz to 25 kHz with 0 % and 100 % duty. | Application target | `T`: oscilloscope capture across the frequency range and duty extremes |

## 4. Options and decisions

- Option summary: use a protected integrated half-bridge (selected for the example) or a
  discrete FET stage; the integrated stage is preferred for protection and board area.
- No ADR file is required for this example; real projects record significant decisions in
  ADRs per the full profile.

## 5. Risks, assumptions and open questions

| ID | Description | Impact | Mitigation / next action | Owner |
|---|---|---|---|---|
| `ISSUE-EX-001` | Output brownout behaviour below 8 V is not yet characterised. | Medium | Add a brownout test in the next test plan revision. | Systems Engineering |

## 6. Verification and evidence

- `R-EX-001` and `R-EX-002` are planned; evidence will be linked from the project test
  report when the first article is measured.
- `R-EX-003` requires a measured fault-injection record; a schematic review alone is not
  sufficient.
- `R-EX-004` will be captured with an oscilloscope test record.

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial compact SRS example. | Example Author | |
