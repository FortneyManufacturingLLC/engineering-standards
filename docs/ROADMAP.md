---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Engineering Standards Roadmap
version: 0.2.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-26
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Working checklist for maturing the standards, SRS/ADR practice and tooling.
---

# Engineering Standards Roadmap

This is the working checklist for the standards repo and its adoption. Decisions made so far
are recorded in [`decisions/`](../decisions/README.md); every rule/template change must be
classified in [`ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](ALIGNMENT-WITH-AGOPENGPS-NEXUS.md).

The current work matures the shared family/model, evidence and coverage workflow through
the private AgOpenNexus UFC consumer and a public synthetic consumer. `v0.2.0` remains the
latest tagged baseline. Upstream AgOpenGPS-Nexus cleanup remains parked by request.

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

- [x] **Compact pilot — CM5-AIO-V1**: `docs/srs.md` converted to the compact profile
      (159 requirements; starter capability IDs retained in Summary; `R-<AREA>-<NNN>` IDs),
      canonical tables/inline metadata/change log added, validator clean, and
      `.github/workflows/srs.yml` pinned to `engineering-standards@v0.2.0` — CI green
      (commit `dfb79fa`).
- [ ] **Full pilot — AgOpenGPS-Nexus**: **parked by request — leave
      `FortneyMFG/AgOpenGPS-Nexus` untouched** (developer account has pull-only access
      anyway). The audit snapshot is in `ALIGNMENT-WITH-AGOPENGPS-NEXUS.md` §4–5; cleanup
      can start later via a fork or maintainer branch:
  - [ ] broken relative links / stale catalog entries
  - [ ] canonical requirement-table headers
  - [ ] `[X.16] Traceability` coverage for requirement sections
  - [ ] missing change logs/status lines
  - [ ] map legacy IDs (`R-31000`, `R-BLOCK-01`, etc.) without renumbering
  - [ ] replace `COULD` priority values with RFC-2119 terms or record exceptions

## Next — tooling and process

- [x] Reports & manifest tooling (`scripts/srs_report.py`): health, evidence/waiver register,
      index, manifest, change-impact report, `--check` mode.
- [x] Requirement quality warnings (weak words, mixed modal levels) + good/weak examples.
- [x] New templates: evidence register, hazard trace, interfaces, ADR decision card, agent
      playbook, Markdown style guide.
- [x] Capability registry + pinout manifest + SVG/HTML renderer scaffold with synthetic demo
      (`standards/pinout/README.md`, `scripts/render_pinout.py`, `examples/pinout/`).
- [x] CM5-AIO-V1 built with generated reports + companion docs (health, manifest, evidence,
      index, impact, interfaces, hazards).
- [x] Shared family/model resolver, subject-scoped evidence, parameter contracts and
      source-locked coverage engine extracted upstream with a separate synthetic consumer.
- [x] UFC adoption uses an exact shared commit and preserves project-owned requirements,
      datasets and evidence. Regression checks cover malformed evidence, numeric bounds,
      parameter provenance, duplicate sources and unrelated coverage evidence.
- [ ] Validator hardening after pilots: ADR supersession/cross-link checks, index/catalog
      consistency, optional job summary/report artifact.
- [ ] Decide if compact profile should gain inline traceability table requirement.
- [ ] Org `.github`: link standards from profile/contributing guidance; issue templates for
      requirement change / ADR proposal / drift cleanup; org PR template pointers.
- [ ] Per-repo branch protection/CODEOWNERS for SRS/ADR paths; require SRS validation.
- [ ] Release notes/release gate link to requirement IDs, open MUST failures/waivers and
      ADRs.
- [ ] Extend machine coverage for transport throughput/latency, device-instance mode
      exclusivity and aggregate electrical/resource budgets using reviewed contracts.
- [ ] Decide canonical vs archived status for older AgOpenNexus/AgOpenNext SRS copies.

## Review cadence

- Quarterly: review accepted ADRs (still valid/superseded?), stale TBDs, planned evidence,
  template sync against upstream, and adoption feedback.
- Each pilot retro feeds changes back into templates/validator/alignment document.
