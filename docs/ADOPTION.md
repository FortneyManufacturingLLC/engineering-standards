---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Adopting the Engineering Standards
version: 0.2.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: How a project repository adopts the AgOpenGPS-Nexus-based SRS standard, templates and validation workflow.
---

# Adopting the Engineering Standards

Hardware families can adopt the [family/model and coverage workflow](../standards/srs/family-workflow.md).
Keep the reusable implementation upstream and pin its exact tested commit in each consumer.
Requirements, model data, evidence and project-specific presentation stay in the consumer.

This guide is for rolling the AgOpenGPS-Nexus-based SRS standard and contributor facts into
a project repository. Adopt deliberately: a project may start compact and graduate later,
and an existing SRS does not need to pass the validator on day one.

The upstream reference for the full standard is
[`FortneyMFG/AgOpenGPS-Nexus`](https://github.com/FortneyMFG/AgOpenGPS-Nexus)
(`docs/development/SRS/`). See
[`ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](ALIGNMENT-WITH-AGOPENGPS-NEXUS.md) for what is copied,
adapted or added by this repo.

> **Two-minute adoption path**
> 1. **Pick a profile** — full workspace for platform/multi-domain work, compact for a
>    board/module/library.
> 2. **Copy the templates** from `templates/srs/` into the repo.
> 3. **Fill the inline headers and requirement tables** (no YAML; canonical columns/IDs).
> 4. **Link requirements to verification/traceability and keep the change log current.**
> 5. **Add the CI caller workflow**, then run the validator locally before each PR.
>    Existing SRS material: run the validator as an audit and clean up mechanically first.

## 1. Choose a profile

| If the repo is… | Use |
|---|---|
| A platform or multi-domain product with several owners/decisions, or safety-relevant | **Full workspace** — AgOpenGPS-Nexus standard under `docs/development/SRS/` |
| A PCB/board, mechanical assembly, firmware module, library, plugin or single subsystem | **Compact** (org extension) — one `docs/SRS.md` using the same conventions |
| An existing AgOpenGPS-Nexus or AgOpenNexus/AgOpenNext SRS workspace | **Full** — keep its shape; migrate to the template incrementally |

You can start compact and graduate to full later without renumbering requirement IDs. See
the graduation steps in [`standards/srs/standard.md`](../standards/srs/standard.md#9-compact-profile-and-graduation).

## 2. New full SRS workspace (AgOpenGPS-Nexus standard)

1. Create `docs/development/SRS/` and copy the upstream-mirrored templates:
   - `templates/srs/00_ReadMe.md` → `docs/development/SRS/00_ReadMe.md`
   - `templates/srs/01_Project_Charter.md` → `.../01_Project_Charter.md`
   - `templates/srs/02_System_Slices.md` → `.../02_System_Slices.md`
   - `templates/srs/03_SRS_Section_Template.md` → `.../03_SRS_Section_Template.md`
   - `templates/srs/04_Option_Template.md` → `.../04_Option_Template.md`
   - `templates/srs/05_ADR_Template.md` → `.../05_ADR_Template.md`
2. Create `sections/<NX_Domain>/` folders (e.g. `1X_Platform_Foundations`,
   `5X_Hardware_IO_Device_Layer`) and section files using the upstream naming:
   `NN_Title.md`, options `NN-O# - Title.md`, ADRs `NN-ADR-### - Title.md` — all alongside
   each other as upstream does. Use `%20` in Markdown links to filenames with spaces.
3. Fill out the inline headers (no YAML front matter), requirement tables with the canonical
   columns (`ID | Priority | Category | Summary | Source / C-IDs | Key Metrics /
   Verification`), requirement sources/rationale, verification map, `[X.16] Traceability`,
   conformance block and `Section Change Log` (`Date | Summary | Author | PR / Issue`).
4. Fill `00_ReadMe.md`, `01_Project_Charter.md`, `02_System_Slices.md` indexes and link the
   sections, references, appendices and ADRs.
5. Add a project `AGENTS.md` from `templates/contributor/AGENTS.md` if the repo uses task
   tickets, ownership bands and freeze windows. Link to the org contributor facts.
6. Run the validator and add CI (§5):

   ```bash
   python scripts/validate_srs.py --profile full docs/development/SRS
   ```

## 3. New compact SRS (org extension)

1. Copy `templates/srs/compact/SRS.md` to `docs/SRS.md` (rename as appropriate).
2. Use the same inline metadata style, requirement table columns, IDs
   (`R-<DOMAIN>-<NNN>`), requirement sources/rationale, verification map and
   `Date | Summary | Author | PR / Issue` change log.
3. Keep verification/evidence honest: planned/TBD until measured.
4. Run:

   ```bash
   python scripts/validate_srs.py --profile compact docs/SRS.md
   ```

5. Add the reusable workflow with `profile: compact`.

## 4. Contributor facts and profiles in a project

At minimum, a project `CONTRIBUTING.md` should state (or link to):

- how to build/test and what evidence a PR should include;
- the local branch/PR conventions, ticket mapping (`AGENTS.md`) and non-author review rule;
- that normal contributions are licensed under the repo/area license and contributors keep
  copyright; link the project `LICENSE`/`THIRD_PARTY_NOTICES.md`;
- how to report security/safety issues privately;
- the pointer to the org [contributor facts](../contributors/README.md) and this repo's
  SRS/ADR rules;
- project-specific AI/agent disclosure expectations, plus the local `AGENTS.md`.

The org profile format is in [`contributors/profiles/`](../contributors/profiles/README.md)
(imported from the AgOpenNexus/AgOpenNext `docs/team/` convention). Project repos can keep
their own `docs/team/` roster using `templates/contributor/PROFILE.md` or link to shared
profiles. Use the minimal upstream four-field front matter (`owner`, `status`,
`last_reviewed`, `related_tickets`) for general docs when front matter is used; SRS docs use
inline headers.

## 5. Configure CI

Create a caller workflow (e.g. `.github/workflows/srs.yml`) in the project repo:

```yaml
name: SRS validation

on:
  pull_request:
  push:
    branches: [main]

jobs:
  srs:
    uses: FortneyManufacturingLLC/engineering-standards/.github/workflows/srs-validate.yml@main
    with:
      srs-path: docs/development/SRS
      profile: full
```

For a compact SRS use `srs-path: docs/SRS.md` and `profile: compact`.

Notes:

- The reusable workflow checks out the caller repo, then this public standards repo for
  `scripts/validate_srs.py`, and runs it with Python 3.12. It needs only `contents: read`.
- Pin `@main` for now while the standard is v0.2; use a release tag/commit once tags exist.
- Recommended branch protection: require the SRS validation check on PRs to the default
  branch plus at least one non-author approval; do not allow direct pushes for `L3`/`L4`
  SRS/ADR paths if your plan supports it.
- Local runs need any Python 3.9+ installation and no `pip install`.
- **Generated reports:** `scripts/srs_report.py` produces the health report, manifest,
  evidence/waiver register, index and change-impact report. Commit them with the SRS and
  check they are current in CI with the reusable report workflow:

  ```yaml
  jobs:
    srs-reports:
      uses: FortneyManufacturingLLC/engineering-standards/.github/workflows/srs-report.yml@v0.3.0
      with:
        srs-path: docs/srs.md
        extra-srs-paths: docs/srs-wake-power.md
        profile: compact
        manifest-path: docs/srs-manifest.json
        health-path: docs/srs-health.md
        evidence-path: docs/srs-evidence.md
        index-path: docs/srs-index.md
  ```

  Do not hand-edit generated files; edit the SRS/evidence register and regenerate.

## 6. Migrating an existing SRS (including AgOpenGPS-Nexus)

Existing workspaces keep their content and IDs; fix mechanics incrementally:

1. **Snapshot and freeze scope.** Record the source repo/branch/commit in `PROVENANCE` or the
   PR. Do not renumber or delete IDs in the first pass.
2. **Keep the upstream layout and templates.** If the repo is AgOpenGPS-Nexus-derived, keep
   `00`–`05`, `sections/<NX_Domain>/...`, ADRs/options alongside sections. Refresh the
   copied templates from this repo only when ready to align.
3. **Run the validator as an audit** and group findings:
   - broken relative links (stale catalog/template links);
   - non-canonical requirement table headers (map `Summary`/`Requirement`, `Source`/
     `Source / C-IDs`, `Verification`/`Key Metrics / Verification` to the canonical set);
   - legacy requirement IDs (`R-31000`, `R-BLOCK-01`) — preserve, map in a migration table,
     do not mass-rename without review;
   - missing traceability tables for sections with requirements;
   - missing change logs/status lines; priorities such as `COULD` (change to SHOULD/MAY or
     document a justified exception).
4. **Fix mechanical drift first**, one focused PR per category where practical. Do not mix
   semantic rewrites with formatting.
5. **Traceability:** add `[X.16] Traceability` rows for every requirement in the section;
   link real verification artifacts or mark `TBD`/planned with an issue. Update the
   `00_ReadMe` traceability roll-up as needed. A global `TRACEABILITY_MATRIX.md` is optional
   (AgOpenNexus/Next lineage), not required by the standard or validator.
6. **Decisions:** make sure ADRs live alongside sections with the upstream header + change
   log; link affected requirements/options.
7. **Archive legacy copies** clearly and leave one active SRS path; update repo README and
   contributor links.

For old workspaces with spaces/spelling inconsistencies, prefer one mechanical formatting PR
plus one semantic PR over a mixed rewrite. Keep attribution/license headers.

## 7. Adoption checklist

- [ ] Profile chosen (full/compact) and documented in the repo README or SRS overview.
- [ ] Templates copied for full profile (00–05) or compact template copied to `docs/SRS.md`.
- [ ] SRS docs use inline metadata headers (no YAML front matter) and upstream layout.
- [ ] Requirement tables use canonical columns; IDs follow `R-<SECTION/DOMAIN>-<NNN>`.
- [ ] Requirement sources/rationale and verification map/thresholds filled where applicable.
- [ ] Full profile: each section with requirements has `[X.16] Traceability` covering every
      requirement; ADRs/options alongside sections.
- [ ] Change logs (`Date | Summary | Author | PR / Issue`) present and updated.
- [ ] General docs use optional minimal four-field front matter if front matter is used.
- [ ] Contributor facts + `AGENTS.md` template linked from `CONTRIBUTING.md`.
- [ ] Reusable workflow configured and passing locally/CI.
- [ ] Branch protection/check requirement considered.
- [ ] Legacy archival/provenance recorded if migrating.
- [ ] Project README links the active SRS and contributor guide.

## 8. Rollout guidance for the org

Start with one pilot per profile (a compact hardware/board repo and a full platform repo),
fix friction in the standard/template/validator, then apply more widely. Do not force a full
workspace onto a tiny library; a good compact SRS is better than an empty full workspace.
Revisit the standard after pilots and record changes to `docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`
in the same PR.

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Rebased adoption guide on AgOpenGPS-Nexus template names/layout, inline metadata, per-section traceability, AGENTS template and updated validator/workflow. | Jon Fortney | |
| 2026-12-24 | Initial adoption guide. | Jon Fortney | |
