---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Adopting the Engineering Standards
version: 0.1.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: How a project repository adopts the SRS standard, templates and validation workflow.
---

# Adopting the Engineering Standards

This guide is for rolling the SRS standard and contributor facts into a project repository.
Adopt deliberately: a project may start compact and graduate later, and old archives do not
need to be rewritten overnight.

## 1. Choose a profile

| If the repo is… | Start with |
|---|---|
| A PCB/board, mechanical assembly, firmware module, library, plugin or single subsystem | **Compact** — one `docs/SRS.md` |
| A platform or multi-domain product with several owners/decisions, or safety-relevant | **Full** — `docs/development/SRS/` workspace |
| Existing AgOpenNexus/AgOpenNext SRS workspace | **Full** — keep its shape, migrate to the rules incrementally |

You can run compact first and graduate to full later without renumbering requirements. See
[compact-to-full graduation](../standards/srs/standard.md#9-compact-to-full-graduation).

## 2. New compact SRS

1. Copy [`templates/srs/SRS.md`](../templates/srs/SRS.md) to `docs/SRS.md`.
2. Fill in front matter, purpose/scope, context and the requirement table(s). Replace every
   placeholder; delete sections that do not apply.
3. Keep requirement IDs `R-<NS>-<NNN>` stable from the first commit. Use the verification
   codes (`I/A/T/D/E`) and measurable thresholds.
4. Record open questions/risks and any unverified claims explicitly.
5. Run the validator:

   ```bash
   python scripts/validate_srs.py --profile compact docs/SRS.md
   ```

6. Add the reusable workflow (see §5).

## 3. New full SRS workspace

1. Create `docs/development/SRS/` and copy the templates:
   - [`templates/srs/README.md`](../templates/srs/README.md) → `docs/development/SRS/README.md`
   - [`templates/srs/SYSTEM_SLICES.md`](../templates/srs/SYSTEM_SLICES.md) → `.../SYSTEM_SLICES.md`
   - [`templates/srs/TRACEABILITY_MATRIX.md`](../templates/srs/TRACEABILITY_MATRIX.md) → `.../TRACEABILITY_MATRIX.md`
   - [`templates/srs/SECTION.md`](../templates/srs/SECTION.md) → `.../sections/<NN>-<slug>.md` for each section
   - [`templates/srs/OPTION.md`](../templates/srs/OPTION.md) → `.../options/<NN>-O<n>-<slug>.md` when evaluating alternatives
   - [`templates/srs/ADR.md`](../templates/srs/ADR.md) → `.../adr/<NN>-ADR-<nnn>-<slug>.md` when deciding
   - [`templates/srs/PROJECT_CHARTER.md`](../templates/srs/PROJECT_CHARTER.md) → project `docs/PROJECT_CHARTER.md` (or root)
2. Add an `SRS/README.md` index linking sections, ADRs and references.
3. Fill the requirement tables using the canonical columns. Make sure every requirement is
   entered exactly once in `TRACEABILITY_MATRIX.md` with verification, evidence and status.
4. Add the reusable workflow (see §5) and run:

   ```bash
   python scripts/validate_srs.py --profile full docs/development/SRS
   ```

5. Add a contributor profile template pointer if the repo keeps a `docs/team/` roster; copy
   [`templates/contributor/PROFILE.md`](../templates/contributor/PROFILE.md) and link to the
   [contributor facts](../contributors/README.md).

## 4. Add contributor facts to a project repo

At minimum, a project `CONTRIBUTING.md` should state (or link to):

- how to build/test and what evidence a PR should include;
- the local branch/PR conventions and non-author review rule;
- that normal contributions are licensed under the repo/area license and contributors
  keep copyright; link to the project `LICENSE`/`THIRD_PARTY_NOTICES.md`;
- how to report security/safety issues privately;
- the pointer to the org [contributor facts](../contributors/README.md) and this repo's
  SRS/ADR rules;
- project-specific AI/agent disclosure expectations if any, plus the local `AGENTS.md`.

Do not copy the whole org policy into every repo if a link plus local specifics is enough,
but do not leave contributors guessing about licensing or evidence.

## 5. Configure CI

Create a caller workflow in the project repo, for example
`.github/workflows/srs.yml`:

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

For a compact SRS:

```yaml
    with:
      srs-path: docs/SRS.md
      profile: compact
```

Notes:

- The reusable workflow checks out the caller repository, then this public standards repo
  for `scripts/validate_srs.py` and runs it with Python 3.12. It needs only `contents: read`.
- Pin `@main` for now while the standard is v0.1; use a release tag/commit once tags exist.
- Recommended branch protection: require the SRS validation check on PRs to the main/default
  branch, at least one non-author approval, and no direct pushes for `L3`/`L4` paths if your
  plan supports it.
- The validator is also runnable locally with any Python 3.9+ installation; it uses only the
  standard library and needs no `pip install`.

## 6. Migrating an existing SRS workspace

Existing workspaces (for example the AgOpenNexus/AgOpenNext SRS or a compact `docs/srs.md`)
can adopt the standard without a big-bang rewrite:

1. **Snapshot and freeze scope.** Read [`PROVENANCE.md`](PROVENANCE.md) and record the source
   repo/branch/commit. Do not renumber or delete IDs in the first pass.
2. **Add front matter + change log** to controlled documents. Keep legacy metadata that is
   still true; map status words to the standard set (or explain project-local statuses in
   the overview). Fix broken encoding while you are there.
3. **Normalise filenames** if practical (ASCII kebab-case) and update links in the same PR;
   otherwise leave paths stable and record an exception in the adoption PR.
4. **Align requirement tables.** Convert to the canonical header set, move modal words into
   `Priority` if needed, ensure each row has source/rationale and verification. Do not
   silently change meaning while formatting — split meaning changes into separate PRs.
5. **Build/refresh the traceability matrix.** Map every requirement to verification,
   evidence and status. Mark missing evidence `planned`, not `verified`. Surface stale
   sections honestly; do not invent evidence to make the matrix green.
6. **Move decisions into ADRs** where they are buried in prose or PR history. Link affected
   requirements. Mark old decision docs as superseded with cross-links.
7. **Run the validator** in the chosen profile and fix errors. If the migration is partial,
   isolate not-yet-migrated folders or keep adoption PR draft until complete; don't suppress
   CI checks permanently.
8. **Archive legacy copies** clearly (for example `docs/archive/`) and update the repo README
   and contributor links so there is one active source of truth.

For old workspaces with spaces/spelling inconsistencies, prefer one mechanical formatting PR
plus one semantic PR over a mixed rewrite. Preserve attribution and license headers.

## 7. Adoption checklist

- [ ] Profile chosen (compact/full) and documented in the repo README or SRS overview.
- [ ] Templates copied; placeholders removed; unused sections deleted intentionally.
- [ ] Front matter completed on every controlled document; change logs started.
- [ ] Requirement IDs follow `R-<NS>-<NNN>` and are stable/unique.
- [ ] Verification codes and measurable criteria present; unverified claims marked.
- [ ] Full profile: traceability matrix covers every requirement exactly once, statuses honest.
- [ ] Contributor facts linked from `CONTRIBUTING.md`; local setup/test/security specifics added.
- [ ] Reusable workflow configured (compact or full inputs) and passing locally/CI.
- [ ] Branch protection/check requirement considered.
- [ ] Legacy archival/provenance recorded if migrating.
- [ ] Project README links the active SRS and contributor guide.

## 8. Rollout guidance for the org

Start with one pilot per profile (for example one compact hardware repo and one full platform
repo), fix any friction in the standard/template/validator, then apply to other repos. Don't
force a full workspace onto a tiny library; a good compact SRS is better than a stale,
empty full workspace. Revisit the standard after the pilots and record changes via PR to
this repository.

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial adoption guide: profiles, copy steps, CI caller, migration and checklist. | Jon Fortney | |
