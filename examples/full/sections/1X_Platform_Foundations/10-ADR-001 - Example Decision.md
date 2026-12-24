<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

# 10-ADR-001 - Example Decision

*(Status: Accepted)*

**Authors:** Example Author
**Reviewers:** Systems Engineering
**Created:** 2026-12-24
**Last Updated:** 2026-12-24
**Supersedes:** (none)
**Superseded by:** (none)
**Related SRS:** [10_Example_Safety.md](10_Example_Safety.md)
**Related Options:** [10-O1 - Example Option](10-O1%20-%20Example%20Option.md)

---

## 1) Context

The example output must enter a safe state on reset, boot and communication loss. The
requirements are defined in section 10; the option evaluation compared a hardware inhibit
path with firmware-only disable.

## 2) Decision

Adopt the hardware inhibit path with a firmware-monitored communication timeout (option
10-O1). Hardware inhibit dominates the output enable path; firmware must not be the sole
protection for reset/boot safe state.

### Decision Summary

* **Scope:** Output enable/inhibit path and firmware link-loss timeout.
* **Boundary:** Output load stage and enclosure remain outside this decision.
* **Implementation Level:** Design / hardware + firmware interface.

## 3) Consequences

**Positive Impacts:**
* Safe state is independent of firmware during reset and boot.
* One mechanism handles both hardware inhibit and link-loss timeout.

**Negative / Mitigated Impacts:**
* Requires an additional board signal and bench fault-injection tests.
* Firmware timeout still needs verification for link-loss timing.

**Follow-up Actions:**
* Build the fault-injection fixture (`ISSUE-10-1`).
* Record measured evidence in section 10 traceability after bench testing.

## 4) Rationale

The hardware path is the only option that satisfies the reset/boot safe-state requirement
without relying on firmware. The option evaluation is linked above.

## 5) Alternatives Considered

| Option | Summary | Reason Not Selected |
|---|---|---|
| 10-O2 (hypothetical) | Firmware-only disable | Fails if firmware stalls or has not booted |

## 6) Implementation & Governance

* **Governance ownership:** Systems Engineering; revalidate on safety concept or output-stage changes.
* **Update cadence:** Review when the inhibit path, output stage or safety policy changes.
* **Documentation:** Keep section 10 and its traceability table synchronized with this decision.

## 7) Risks & Mitigations

| ID | Risk | Impact | Mitigation / Monitoring |
|---|---|---|---|
| RISK-10-ADR-001-1 | Inhibit path not verified before field use | High | Gate prototype on fault-injection test evidence |

## 8) Legacy Implementation Notes

The baseline board relied on reset-default disable without a characterized timing
measurement; this decision preserves that behavior and adds measured verification.

## 9) Governance Updates

* **Review frequency:** Per release cycle or when safety requirements change.
* **Decision owner:** Systems Engineering.
* **Compliance metrics:** All safety requirements verified in section 10 traceability.

## 10) References

* **SRS Sections:** [10_Example_Safety.md](10_Example_Safety.md) — §10.5, §10.12, §10.16
* **Option Documents:** [10-O1 - Example Option](10-O1%20-%20Example%20Option.md)
* **Prior ADRs:** none

---

## 11) Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Initial example accepted ADR. | Example Author | |

---

> **Lifecycle:** Proposed → Accepted → Superseded → Deprecated → Rejected
> **Traceability:** Links to SRS Decision Matrix (§10.12) and corresponding Option files.
