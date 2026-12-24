---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "10-ADR-001 - Example Decision"
version: 0.1.0
status: accepted
owner: "Systems Engineering"
authors:
  - "Example Author"
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "Example accepted architecture decision."
---

# 10-ADR-001 — Example Decision

*(ADR status: Accepted)*

**ADR ID:** `10-ADR-001`  
**Section:** [10 — Example Safety](../sections/10-example-safety.md)  
**Related option:** [10-O1 — Example Option](../options/10-O1-example-option.md)  
**Affected requirements:** `R-10-000`, `R-10-001`, `R-10-002`

## 1. Context

The example output must enter a safe state on reset, boot and communication loss. The
requirements are defined in section 10; the option evaluation compared a hardware inhibit
path with firmware-only disable.

## 2. Decision

Adopt the hardware inhibit path with a firmware-monitored communication timeout (option
`10-O1`). Hardware inhibit dominates the output enable path; firmware must not be the sole
protection for reset/boot safe state.

## 3. Consequences

### Positive

- Safe state is independent of firmware during reset and boot.
- One mechanism handles both hardware inhibit and link-loss timeout.

### Negative / trade-offs

- Requires an additional board signal and bench fault-injection tests.
- Firmware timeout still needs verification for link-loss timing.

### Follow-up actions

- Build the fault-injection fixture (`ISSUE-10-001`).
- Update the traceability matrix with measured evidence after bench testing.

## 4. Rationale

The hardware path is the only option that satisfies the reset/boot safe-state requirement
without relying on firmware. The option evaluation is linked above.

## 5. Alternatives considered

| Option | Summary | Reason not selected |
|---|---|---|
| `10-O2` (hypothetical) | Firmware-only disable | Fails if firmware stalls or has not booted |

## 6. Implementation and governance

- Owner: Systems Engineering; revalidate on safety concept or output-stage changes.
- Keep section 10 and the traceability matrix synchronized with this decision.

## 7. Risks and mitigations

| ID | Risk | Likelihood | Impact | Mitigation / monitoring |
|---|---|---|---|---|
| `RISK-10-ADR-001-1` | Inhibit path not verified before field use | Medium | High | Gate prototype on fault-injection test evidence |

## 8. References

- [SRS section 10](../sections/10-example-safety.md)
- [Option 10-O1](../options/10-O1-example-option.md)

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial example accepted ADR. | Example Author | |
