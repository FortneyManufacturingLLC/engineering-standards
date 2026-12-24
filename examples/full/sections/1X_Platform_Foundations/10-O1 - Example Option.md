<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# 10-O1 - Example Option

*(Status: Approved)*

**Option ID:** 10-O1
**Section ID:** 10 - Example Safety
**Version:** 0.1.0
**Authors:** Example Author
**Reviewers:** Systems Engineering
**Created:** 2026-12-24
**Last Updated:** 2026-12-24
**Related SRS:** [10_Example_Safety.md](10_Example_Safety.md)
**Related ADRs:** [10-ADR-001 - Example Decision](10-ADR-001%20-%20Example%20Decision.md)

---

## 1) Summary

Use a hardware inhibit path with a firmware-monitored communication timeout so the output
is disabled independently of normal firmware control.

## 2) Problem, Goals, and Non-Goals

**Problem:** Output must fail safe on reset, boot and control-link loss.

**Goals:**
- Satisfies **R-EX-010**, **R-EX-011**, **R-EX-012**
- Addresses **C1** (disable latency) and **C2** (reset default) from SRS §10.9

**Non-Goals:** Legal certification, enclosure interlock and analog output regulation.

## 3) Architecture Overview

* **Core concept:** Hardware inhibit dominates the output enable path; a firmware timeout
  requests the same safe state after 250 ms without a valid link.
* **Primary components / boundaries:** inhibit input, output enable gate, firmware watchdog.

## 4) Interfaces & Contracts

* Output enable/inhibit polarity and reset state are fixed by the board interface contract.
* Link-loss detection uses the existing operator communication contract.

## 5) Dependencies & Constraints

* Requires a pull-up/pull-down default that disables the output while the controller is in reset.
* Firmware cannot be the only protection for R-EX-010 or R-EX-011.

## 6) Security, Privacy, and Compliance

* No secrets or personal data are involved in this example.
* Safety behavior must be verified by bench fault injection before field use.

## 7) Performance & Sizing Targets

* Hardware disable latency ≤ 10 ms; communication-loss timeout ≤ 250 ms.

## 8) Operability

* Fault state is readable by diagnostics; recovery occurs only after the fault clears and
  the operator re-enables the output.

## 9) Packaging & Distribution

* No packaging impact; behavior is implemented in the example controller firmware/hardware.

## 10) Migration, Rollout, and Backout

* Replace firmware-only enable with the hardware inhibit path; keep the old path only for
  bench comparison and remove it before release.

## 11) Risks & Failure Modes

| ID | Risk / Failure Mode | Likelihood | Impact | Mitigation / Trigger |
|---|---|---|---|---|
| RISK-10-O1-1 | Firmware timeout path stalls while hardware inhibit stays inactive | Low | High | Hardware inhibit remains independent; add watchdog test |

## 12) Alternatives Considered

| Option | Summary | Reason Not Selected |
|---|---|---|
| 10-O2 (hypothetical) | Firmware-only disable | Cannot guarantee safe state if firmware faults |

## 13) Validation Plan

- Bench fault-injection at reset, boot, run and link loss, measuring output state and time.
- Pass thresholds: R-EX-010 ≤ 10 ms; R-EX-012 ≤ 250 ms.

## 14) Effort and Complexity

| Area | Effort | Notes |
|---|---|---|
| Interfaces | Medium | Add hardware inhibit signal |
| Implementation | Low | Existing output stage plus inhibit gate |
| Testing | Medium | Fault-injection fixture needed |
| Packaging | Low | No packaging change |

## 15) Community and Ecosystem Impact

No external compatibility impact in this example.

## 16) References

* **SRS:** [10_Example_Safety.md](10_Example_Safety.md)
* **ADRs:** [10-ADR-001 - Example Decision](10-ADR-001%20-%20Example%20Decision.md)

## 17) Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Initial example option. | Example Author | |

## 18) Review Checklist

* [x] Requirements traced and complete.
* [x] Interfaces and contracts defined.
* [x] Security and performance covered.
* [x] Validation plan with metrics.
* [x] Risks and mitigations documented.
* [x] References linked.

---

> **Lifecycle:** Proposed → Favored → In Review → Approved → Deprecated
> **Cross-link:** Supports Decision Matrix §10.12 in parent SRS.
