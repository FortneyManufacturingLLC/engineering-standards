---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Hardware and Embedded SRS Addendum
version: 0.2.1
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-26
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Org extension to the AgOpenGPS-Nexus-based SRS standard for boards, electronics, firmware and manufacturing.
---

# Hardware and Embedded SRS Addendum

This addendum supplements the [SRS Standard](standard.md) for hardware, electronics,
embedded firmware, mechanical integration and manufacturing requirements. It is an **org
extension**: AgOpenGPS-Nexus is a software/platform SRS, while projects such as CM5-AIO-V1
also need physical requirements. The upstream templates, inline metadata, IDs, requirement
table columns, verification, traceability and change-log conventions still apply.

## 1. Validation vocabulary

Hardware requirements often start as targets. Keep words precise and never promote a
provisional value into a verified limit without evidence:

| Term | Meaning |
|---|---|
| **Proposed / candidate** | Under consideration; not approved for design or build commitments |
| **Target** | Desired value for the design to meet; verification is still required |
| **Preliminary** | Derived from datasheets/early analysis or a sourcing snapshot; revalidate |
| **Validated** | Supported by linked evidence (analysis, bench measurement, inspection or test) |
| **Continuous rating** | Long-term operating condition with thermal/derating limits stated |
| **Transient survival** | Short-duration withstand condition with waveform/source impedance defined; not a continuous rating |
| **Absolute maximum** | Stress limit that must not be exceeded; not an operating condition |
| **Baseline** | What the existing hardware/firmware actually implements, recorded for comparison |
| **TBD** | Not yet known; requires an open question and owner, not a guessed number |

Rules:

- A target SHALL NOT be written as if it were validated. Use conditional wording and link
  the validation gate or test plan in the requirement's verification/evidence.
- Every rating claim SHOULD cite the datasheet/system source (part, revision/date) and the
  conditions (temperature, current, voltage, duty cycle, airflow/heatsinking).
- Operating range, absolute maximum and transient survival SHALL be distinct requirements.
- Do not claim "feature parity" with another part or product until the specific features have
  been tested and listed.

## 2. Requirement categories to cover

Use the upstream section template categories/subsections and make sure the section explicitly
addresses the categories that apply:

| Category | Typical requirements |
|---|---|
| Electrical | Input voltage window, rail tolerances, current per channel, protection thresholds, isolation/reverse-blocking limits, quiescent/standby current |
| Interface / pin contract | Connector contact assignment, reserved contacts, pin class capability, signal levels, protocol physical layers, alternate-function coexistence |
| Thermal / power | Per-channel and aggregate dissipation, ambient and case limits, derating, simultaneous-channel stress case, heatsinking |
| Mechanical | Outline, mounting, connector orientation, mating/sealing, stack height, assembly access |
| Environmental / EMC | Temperature range, ingress protection, ESD, surge/load dump, vibration, emissions/immunity assumptions |
| Safety | Hardware inhibit/shutdown, fail-safe reset behaviour, independent protection, safe state/timeouts/recovery, fault containment |
| Firmware / diagnostics | Boot/update path, watchdog, rail/channel monitoring, fault readback, calibration storage, capability discovery |
| Manufacturing / sourcing | Package, assembly constraints (BGA escape, stackup), stocked components, fallback parts, test points/programming, design-for-test |
| Compliance | Applicable standards/directives; mark physical compatibility vs formal compliance (for example ISOBUS physical layer vs full protocol compliance) |

Requirements that depend on population options SHALL state which build/population they
apply to and whether the option is default, DNP or future.

For family/model projects, use the [family workflow](family-workflow.md) to separate shared
capability criteria from each model's selected parameters, populations and evidence.

## 3. Physical requirements and verifiable limits

- State the conditions with the number: ambient temperature, supply voltage, load, duty
  cycle, cooling and mounting assumptions. "1 A" without conditions is incomplete.
- Distinguish per-channel, per-group and aggregate ratings. Do not derive an aggregate
  connector or return-path rating from a per-channel number without documenting contact
  derating, harness limits and simultaneous-use assumptions.
- Define how "individual channel" capabilities interact with mutually exclusive modes. If a
  pin can be an output, input, analog measurement or field bus, make resource conflicts and
  mode exclusivity explicit.
- Protected low-voltage paths that do not carry high current SHALL NOT be described as if
  they carry the high-current rating. State voltage/current limits per path.
- Hardware interlocks, break-before-make, backfeed prevention, reverse isolation and
  unpowered-injection behaviour are requirements, not implementation details, when a fault
  could damage circuitry or defeat safety.

### Transport and operating profiles

For each equipment variant and selected profile, record supply, signal and return paths
with their own limits. Permanent actuator power, logic drive and current-loop burden have
separate budgets. A published minimum drive current leaves maximum demand open.

For UART, I2C, SPI, CAN and network alternatives, record physical-layer limits, framing and
overhead, configured message contents, update frequency, throughput, latency/jitter and
device response time where available. Preserve the source's conditions and unknowns.
Check simultaneous traffic and shared peripheral resources under the selected profile.
Record exclusivity when switching transports or output modes on one device changes the
available data, rate or physical pin function.

## 4. Verification evidence for hardware

In the upstream requirement table, put the method and pass criteria in **Key Metrics /
Verification**; in the verification map/traceability put the artifact location. Recommended
method codes:

| Code | Method | Acceptable evidence |
|---|---|---|
| `I` Inspection | Schematic/PCB review record, pin-map conflict check, connector/footprint inspection, BOM population check, datasheet citation review |
| `A` Analysis | Power/thermal/tolerance/worst-case calculation or simulation with assumptions, part numbers and margins recorded; note what is not modelled |
| `T` Test | Named board/build and sample count, bench setup, instrument limits, test conditions, measured values, pass/fail threshold and raw data/report location |
| `D` Demonstration | Field/bench demonstration of required behaviour under recorded conditions; note deviations observed |
| `E` Evaluation | Trade-off study, sourcing snapshot, measurement campaign plan or decision record closing an open question |

The traceability table's **Verification Artifact** and **Implementation Reference** SHOULD
link to a repository artifact path, test report ID, issue, or controlled document. A datasheet
alone is usually inspection or analysis input, not proof that the assembled board meets the
requirement. A SPICE result is analysis, not a bench pass unless the requirement explicitly
allows analysis-only verification.

For connector/pin requirements, include a **pin allocation or interface contract** that maps
each contact to its requirement/group and lists reserved or DNP functions. Verify the
package pin map (timer/PWM channels, DMA, ADC triggers, alternate-function coexistence,
interrupts, options) rather than assuming GPIO count proves feasibility.

## 5. Safety requirements

- Hardware protection SHALL be independent of firmware where a firmware fault could make
  the protection ineffective (overcurrent, overvoltage, inhibit/shutdown, watchdogs).
- Outputs SHALL have a defined safe state during reset, boot, brownout and communication
  loss. Reset-default inhibit and hardware shutdown paths SHALL be explicit requirements
  with test evidence.
- Define per-output safe states, timeouts, recovery policy and fault reporting. Validate
  common-cause failures and fault containment; do not claim redundant safety from two cores
  or two firmware tasks sharing power/clock/package unless the architecture actually
  provides independence.
- If a dual-core MCU or multi-processor architecture is proposed, list the shared resources
  (clock, power, memory, package, pins, watchdog) and do not describe the cores as
  independent safety processors.
- Safety requirements SHOULD cite the hazard or failure mode they mitigate and the
  verification that shows the mitigation works after a fault.

## 6. Sourcing, cost and snapshots

- Inventory, lead time and price claims SHALL be dated snapshots with the distributor or
  assembly-house source named. Do not mix assembly-house inventory with retail/LCSC stock as
  if they were the same pool.
- Distinguish component price from complete assembly cost; include assembly fees, package
  escape/stackup, external clocks/regulators/ADCs, programming and test where relevant.
- BOM cost targets are requirements or benchmarks? State which. A target is analysis/evaluation
  until a dated priced BOM exists.
- Fallback components/options SHALL be documented where a preferred part is a single source
  or has thin stock; do not assume drop-in equivalence from pin/package compatibility.

## 7. Baseline audit and change control

Before removing or changing an existing hardware/firmware function:

1. Record the baseline implementation and the source documents/revisions it comes from.
2. Classify each existing function as **Preserve**, **Replace**, **Remove** or **Evaluate**
   with a requirement ID or link to the target requirement.
3. Identify conflicts between the baseline and the target SRS explicitly. Do not imply
   compliance where the baseline differs.
4. Preserve required functions (programming/debug, reset/straps, status LEDs, GNSS/IMU
   links, rail monitors, inhibit chain, etc.) until the audit and replacement gate are
   complete.

Use Git revisions for research, documentation and tooling changes. Reserve PCB revision
advancement for a controlled fabrication release or produced board. Record assembly
population and variant identities separately, and bind hardware evidence to the exact
PCB and assembly under test.

## 8. Design gates and deliverables before scaling

For repeated channel/group hardware (for example a four-channel power stage replicated
across a board):

- Produce a reference schematic/cell, protection and tolerance calculations, thermal and
  aggregate power analysis, a dated LCSC/JLCPCB-priced BOM, a capability compliance matrix
  and a test plan **before** replicating the group across the full channel count.
- Validate firmware resource allocation, independent hardware shutdown, startup/brownout,
  fault handling, communication loss, analog accuracy, PWM timing, thermal performance and
  every optional interface mode.
- Explicitly report unsupported requirements, compromises, cost overruns and unresolved
  risks. Do not silently omit requirements or represent proposed capabilities as verified.

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-26 | Added family/model ownership, transport-profile review, quantity semantics and fabrication/assembly revision guidance. | Codex for Fortney Manufacturing | |
| 2026-12-24 | Rebased addendum on the AgOpenGPS-Nexus requirements/verification/traceability conventions (Summary, Key Metrics / Verification, Verification Artifact, inline change log). | Jon Fortney | |
