# Fortney Manufacturing — Engineering Standards

Shared engineering standards, templates, contributor facts, and validation workflows
for Fortney Manufacturing LLC repositories.

**Status:** v0.2 (2026-12-24). The SRS standard is based on the original
[FortneyMFG/AgOpenGPS-Nexus](https://github.com/FortneyMFG/AgOpenGPS-Nexus) SRS workspace
(`docs/development/SRS/`); see
[`docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md) for the
source mapping and every deliberate extension/deviation.

> **New here?** Read [what an SRS is](standards/srs/README.md) → [how this repo aligns
> with Nexus](docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md) → [adoption guide](docs/ADOPTION.md).
> In a hurry: copy the matching template from [`templates/srs/`](templates/srs/) and run
> the validator.

## Start here

The [family/model workflow](standards/srs/family-workflow.md) provides shared inventory,
parameter, allocation, subject-scoped evidence and source-locked coverage tooling.
Run the [synthetic consumer](examples/family/README.md) to exercise the complete workflow.

| I want to… | Read |
|---|---|
| Understand what an SRS is and how it works | [`standards/srs/README.md`](standards/srs/README.md) |
| See the rules for SRS docs, IDs, verification and traceability | [`standards/srs/standard.md`](standards/srs/standard.md) |
| See how this repo relates to AgOpenGPS-Nexus (and what we added/changed) | [`docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md) |
| Read the standards repo's own accepted decisions | [`decisions/README.md`](decisions/README.md) |
| See what is done and what is next | [`docs/ROADMAP.md`](docs/ROADMAP.md) |
| Apply the SRS standard to hardware, electronics or embedded firmware | [`standards/srs/hardware-addendum.md`](standards/srs/hardware-addendum.md) |
| Review an SRS or ADR | [`standards/srs/review-checklist.md`](standards/srs/review-checklist.md) |
| Copy upstream SRS templates (`00_ReadMe` … `05_ADR_Template`, compact) | [`templates/srs/`](templates/srs/) |
| Copy a contributor `AGENTS.md`, doc template or profile template | [`templates/contributor/`](templates/contributor/), [`templates/docs/`](templates/docs/) |
| Know how contributing, review, roles and licensing work | [`contributors/README.md`](contributors/README.md) |
| Find or add a contributor profile | [`contributors/profiles/README.md`](contributors/profiles/README.md) |
| Roll this into a project repository | [`docs/ADOPTION.md`](docs/ADOPTION.md) |
| Run the validator locally or in CI | [`scripts/validate_srs.py`](scripts/validate_srs.py) |
| Generate health / evidence / index / manifest / impact reports | [`scripts/srs_report.py`](scripts/srs_report.py) |
| Build capability badges / pinout images from SRS evidence | [`standards/pinout/README.md`](standards/pinout/README.md), [`examples/pinout/`](examples/pinout/) |
| Read the Markdown styling conventions | [`docs/MARKDOWN_STYLE.md`](docs/MARKDOWN_STYLE.md) |
| See where this material came from | [`docs/PROVENANCE.md`](docs/PROVENANCE.md) |

## Two SRS profiles

The full profile is the AgOpenGPS-Nexus workspace standard. The compact profile is an org
extension that uses the same conventions for small repos.

| Profile | Use when | Shape | Minimum checks |
|---|---|---|---|
| **Full (upstream standard)** | A platform, multi-domain product or safety-relevant system | `docs/development/SRS/`: `00_ReadMe.md`, `01_Project_Charter.md`, `02_System_Slices.md`, `03`–`05` templates, `sections/<NX_Domain>/` (with options/ADRs alongside), `references/`, `appendices/` | Inline metadata, upstream requirement/verification/traceability/change-log tables, canonical headers/IDs, links, traceability coverage |
| **Compact (org extension)** | A board, firmware module, library, single subsystem or early project | One `SRS.md` using the same conventions | Inline metadata, canonical requirement table, unique IDs, links, change log |

Both use the upstream requirement table columns (`ID | Priority | Category | Summary |
Source / C-IDs | Key Metrics / Verification`), inline metadata headers (no YAML front matter
in SRS docs), IDs (`R-<SECTION/DOMAIN>-<NNN>`, `O-`, `ADR-`) and `Date | Summary | Author |
PR / Issue` change logs.

## Quick start

1. Read [`standards/srs/README.md`](standards/srs/README.md) and pick full or compact.
2. Copy the matching template(s) from [`templates/srs/`](templates/srs/):
   - full: `00_ReadMe.md` … `05_ADR_Template.md` into `docs/development/SRS/`;
   - compact: `templates/srs/compact/SRS.md` to `docs/SRS.md`.
3. Add the reusable validation job to your repo:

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
   python scripts/validate_srs.py --profile compact docs/SRS.md
   ```

Adoption steps, migration rules and branch-protection advice are in
[`docs/ADOPTION.md`](docs/ADOPTION.md).

## Repository map

```text
engineering-standards/
├── standards/srs/          What an SRS is, the rules, hardware addendum, review checklist
├── templates/
│   ├── srs/                00_ReadMe, 01_Project_Charter, 02_System_Slices, 03_Section_Template (verbatim upstream), 04_Option_Template (verbatim), 05_ADR_Template (verbatim), compact/SRS.md (extension)
│   ├── contributor/        PROFILE.md (from AgOpenNexus docs/team), AGENTS.md (adapted from upstream)
│   └── docs/               Generic doc template with upstream four-field front matter
├── contributors/           Contributor facts and contributor profiles
├── docs/                   Adoption guide, alignment with AgOpenGPS-Nexus, provenance
├── scripts/validate_srs.py Dependency-free SRS validator
├── examples/               Passing compact and full example workspaces
└── .github/workflows/      Self-CI and the reusable srs-validate workflow
```

## What lives elsewhere

- **Original full Nexus SRS workspace:** [`FortneyMFG/AgOpenGPS-Nexus`](https://github.com/FortneyMFG/AgOpenGPS-Nexus)
  (`docs/development/SRS/`). This repo extracts/copies the reusable standard and templates;
  the Nexus repo remains the canonical source and reference content.
- **Licensing, stewardship and intellectual-property policy:** [`FortneyManufacturingLLC/governance`](https://github.com/FortneyManufacturingLLC/governance).
- **Organization profile and org-wide automation:** `FortneyManufacturingLLC/.github`.
- **Product requirements, decisions and contributor profiles:** each project repo using
  the templates here. Project-specific facts stay with the project.

## Licensing

This is a mixed-license repository; see [`LICENSE`](LICENSE) and
[`LICENSES/GPL-3.0-only.txt`](LICENSES/GPL-3.0-only.txt).

| Area | License |
|---|---|
| Documentation, templates and examples (`standards/`, `templates/`, `contributors/`, `docs/`, `examples/`, `README.md`) | CC-BY-SA-4.0 |
| Validation scripts and workflows (`scripts/`, `.github/workflows/`) | GPL-3.0-only |

`Copyright (c) 2026 Fortney Manufacturing LLC`. Third-party/upstream material remains under
its own terms; see [`docs/PROVENANCE.md`](docs/PROVENANCE.md) and
[`docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md).
