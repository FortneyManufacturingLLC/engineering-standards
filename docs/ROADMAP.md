---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Engineering Standards Roadmap
version: 0.2.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Working checklist for maturing the standards, SRS/ADR practice and tooling.
---

# Engineering Standards Roadmap

This is the working checklist for the standards repo and its adoption. Decisions made so far
are recorded in [`decisions/`](../decisions/README.md); every rule/template change must be
classified in [`ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](ALIGNMENT-WITH-AGOPENGPS-NEXUS.md).

## v0.2 — Aligned and published

- [x] Adopt AgOpenGPS-Nexus as canonical SRS baseline (ADR-001)
- [x] Codify SRS syntax/template policy (ADR-002)
- [x] Validator strictness/legacy-drift policy (ADR-003)
- [x] Org extensions list (ADR-004)
- [x] Versioning, template-sync manifest and alignment rule (ADR-005)
- [x] Verbatim upstream templates + manifest hash check in CI
- [x] Passing compact/full examples and reusable validation workflow
- [x] Contributor facts, profiles, AGENTS/doc templates

## In progress — first pilots

- [ ] **Compact pilot — CM5-AIO-V1**: convert `docs/srs.md` to compact profile; add SRS CI;
      keep legacy/open items visible; no semantic loss.
- [ ] **Full pilot — AgOpenGPS-Nexus**: cleanup branch/PR via fork or maintainer access;
      start with mechanical drift:
  - [ ] broken relative links / stale catalog entries
  - [ ] canonical requirement-table headers
  - [ ] `[X.16] Traceability` coverage for requirement sections
  - [ ] missing change logs/status lines
  - [ ] map legacy IDs (`R-31000`, `R-BLOCK-01`, etc.) without renumbering
  - [ ] replace `COULD` priority values with RFC-2119 terms or record exceptions

## Next — tooling and process

- [ ] Validator hardening after pilots: ADR supersession/cross-link checks, index/catalog
      consistency, optional job summary/report artifact.
- [ ] Decide if compact profile should gain inline traceability table requirement.
- [ ] Org `.github`: link standards from profile/contributing guidance; issue templates for
      requirement change / ADR proposal / drift cleanup; org PR template pointers.
- [ ] Per-repo branch protection/CODEOWNERS for SRS/ADR paths; require SRS validation.
- [ ] Release notes/release gate link to requirement IDs, open MUST failures/waivers and
      ADRs.
- [ ] Decide canonical vs archived status for older AgOpenNexus/AgOpenNext SRS copies.

## Review cadence

- Quarterly: review accepted ADRs (still valid/superseded?), stale TBDs, planned evidence,
  template sync against upstream, and adoption feedback.
- Each pilot retro feeds changes back into templates/validator/alignment document.
