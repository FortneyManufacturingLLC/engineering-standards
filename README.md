# Fortney Manufacturing — Engineering Standards

Shared engineering standards, templates, contributor facts, and validation workflows
for Fortney Manufacturing LLC repositories.

**Status:** v0.1 initial standard (2026-12-24). This repo is intentionally small and
portable: project repositories opt in, copy the templates they need, and call the
validation workflow from CI.

## Start here

| I want to… | Read |
|---|---|
| Understand what an SRS is and how it works | [`standards/srs/README.md`](standards/srs/README.md) |
| See the rules for SRS documents, IDs, verification and traceability | [`standards/srs/standard.md`](standards/srs/standard.md) |
| Apply the SRS standard to hardware, electronics or embedded firmware | [`standards/srs/hardware-addendum.md`](standards/srs/hardware-addendum.md) |
| Review an SRS or ADR | [`standards/srs/review-checklist.md`](standards/srs/review-checklist.md) |
| Copy an SRS, option, ADR, charter or traceability template | [`templates/`](templates/) |
| Know how contributing, review, roles and licensing work | [`contributors/README.md`](contributors/README.md) |
| Find or add a contributor profile | [`contributors/profiles/README.md`](contributors/profiles/README.md) |
| Roll this into a project repository | [`docs/ADOPTION.md`](docs/ADOPTION.md) |
| Run the validator locally or in CI | [`scripts/validate_srs.py`](scripts/validate_srs.py) |
| See where this material came from | [`docs/PROVENANCE.md`](docs/PROVENANCE.md) |

## Two SRS profiles

The same rules apply at two scales; choose one per repository or per product area.

| Profile | Use when | Shape | Minimum checks |
|---|---|---|---|
| **Compact** | A board, firmware component, library, single-subsystem feature or early project that needs one source of truth | One `SRS.md` with metadata, requirement tables and change log | Front matter, requirement tables, unique IDs, links, change log |
| **Full** | A platform, multi-domain product or safety-relevant system with decisions and multiple owners | SRS workspace: overview, system slices, sections, options, ADRs, references and traceability matrix | Everything in compact plus traceability: every requirement is mapped to verification and status |

Both profiles use the same requirement grammar, ID scheme and verification vocabulary.
A compact SRS can graduate to the full workspace without renumbering requirements.

## Quick start

1. Read [`standards/srs/README.md`](standards/srs/README.md) and pick compact or full.
2. Copy the matching template(s) from [`templates/srs/`](templates/srs/) into your repo
   (normally `docs/SRS.md` for compact or `docs/development/SRS/` for full).
3. Add the reusable validation job to your repo, for example:

   ```yaml
   name: SRS validation
   on: [pull_request, push]
   jobs:
     srs:
       uses: FortneyManufacturingLLC/engineering-standards/.github/workflows/srs-validate.yml@main
       with:
         srs-path: docs/development/SRS
         profile: full
   ```

4. Run the validator locally before opening a PR:

   ```bash
   python scripts/validate_srs.py --profile full docs/development/SRS
   ```

Adoption steps, migration rules and branch-protection advice are in
[`docs/ADOPTION.md`](docs/ADOPTION.md).

## Repository map

```text
engineering-standards/
├── standards/srs/          What an SRS is, the rules, hardware addendum, review checklist
├── templates/              Copyable templates (SRS, options, ADRs, charter, docs, profile)
├── contributors/           Contributor facts and contributor profiles
├── docs/                   Adoption guide and provenance
├── scripts/validate_srs.py Dependency-free SRS validator
├── examples/               Passing compact and full example workspaces
└── .github/workflows/      Self-CI and the reusable srs-validate workflow
```

## What lives elsewhere

- **Licensing, stewardship and intellectual-property policy:** the public
  [`FortneyManufacturingLLC/governance`](https://github.com/FortneyManufacturingLLC/governance)
  repo. This repo summarises the contributor-facing facts and links back to it.
- **Organization profile and org-wide automation:** `FortneyManufacturingLLC/.github`.
- **Product requirements, decisions and contributor profiles:** each project repo,
  using the templates here. Project-specific facts stay with the project.
- **Living project team rosters and roles:** project repos; the profile system here is
  the shared format and import point.
- **Original full Nexus SRS workspace:** the public
  [`FortneyMFG/AgOpenGPS-Nexus`](https://github.com/FortneyMFG/AgOpenGPS-Nexus) repo
  (`docs/development/SRS/`). This standards repo consolidates and simplifies that work;
  see [`docs/PROVENANCE.md`](docs/PROVENANCE.md) for the lineage.

## Licensing

This is a mixed-license repository; see [`LICENSE`](LICENSE) and
[`LICENSES/GPL-3.0-only.txt`](LICENSES/GPL-3.0-only.txt).

| Area | License |
|---|---|
| Documentation, templates and examples (`standards/`, `templates/`, `contributors/`, `docs/`, `examples/`, `README.md`) | CC-BY-SA-4.0 |
| Validation scripts and workflows (`scripts/`, `.github/workflows/`) | GPL-3.0-only |

`Copyright (c) 2026 Fortney Manufacturing LLC`. Third-party material remains under its own
terms; see [`docs/PROVENANCE.md`](docs/PROVENANCE.md) for the lineage of adapted material.
