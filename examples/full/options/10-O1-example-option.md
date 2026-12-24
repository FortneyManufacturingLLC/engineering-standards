---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: "10-O1 - Example Option"
version: 0.1.0
status: approved
owner: "Systems Engineering"
authors:
  - "Example Author"
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: "Example option evaluation."
---

# 10-O1 — Example Option

*(Option status: Approved)*

**Option ID:** `10-O1`  
**Section:** [10 — Example Safety](../sections/10-example-safety.md)  
**Related requirements:** `R-10-000`, `R-10-001`, `R-10-002`  
**Related ADR:** [10-ADR-001](../adr/10-ADR-001-example-decision.md)

## 1. Summary

Use a hardware inhibit path with a firmware-monitored communication timeout so the output
is disabled independently of normal firmware control.

## 2. Problem, goals and non-goals

- **Problem:** output must fail safe on reset, boot and control-link loss.
- **Goals:** satisfies `R-10-000`, `R-10-001` and `R-10-002`.
- **Non-goals:** legal certification, enclosure interlock and analog output regulation.

## 3. Requirements fit

| Requirement ID | How this option satisfies it | Conflict / caveat |
|---|---|---|
| `R-10-000` | Hardware inhibit disables the output without firmware | Timing must be verified on hardware |
| `R-10-001` | Reset/boot pulls inhibit to the safe state | None known |
| `R-10-002` | Firmware watchdog timer drives safe state on link loss | Depends on firmware health; hardware inhibit remains independent |

## 4. Architecture / approach

- Hardware inhibit dominates the output enable path.
- A firmware timeout requests the same safe state after 250 ms without a valid link.

## 5. Interfaces and contracts

- Output enable/inhibit polarity and reset state are fixed by the board interface contract.
- Link-loss detection uses the existing operator communication contract.

## 6. Dependencies and constraints

- Requires a pull-up/pull-down default that disables the output while the controller is in
  reset.
- Firmware cannot be the only protection for `R-10-000` or `R-10-001`.

## 7. Risks and failure modes

| ID | Risk / failure mode | Likelihood | Impact | Mitigation / trigger |
|---|---|---|---|---|
| `RISK-10-O1-1` | Firmware timeout path stalls while hardware inhibit stays inactive | Low | High | Hardware inhibit remains independent; add watchdog test |

## 8. Alternatives considered

| Option | Summary | Why not selected |
|---|---|---|
| `10-O2` (hypothetical) | Firmware-only disable | Cannot guarantee safe state if firmware faults |

## 9. Validation plan

- Bench fault-injection at reset, boot, run and link loss, measuring output state and time.
- Pass thresholds: `R-10-000` ≤ 10 ms; `R-10-002` ≤ 250 ms.

## 10. References

- [SRS section](../sections/10-example-safety.md)
- [Accepted ADR](../adr/10-ADR-001-example-decision.md)

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial example option. | Example Author | |
