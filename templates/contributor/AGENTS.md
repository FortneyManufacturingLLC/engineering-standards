<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- AGENTS.md template adapted from FortneyMFG/AgOpenGPS-Nexus AGENTS.md. -->

# [Project Name] Contribution Guide

This document describes the shared workflow for every [Project Name] contributor, human or
AI. Unless a subdirectory includes its own `AGENTS.md`, treat this file as the source of
truth for local working agreements and update it as the project evolves.

See [`contributors/README.md`](../contributors/README.md) for org-wide roles, review levels,
licensing facts and evidence expectations.

## 1. Working Agreements

- Keep the main branch shippable; long-lived work belongs on feature branches.
- Map every change to exactly one ticket in `tasks.md` (`[PREFIX]-###` or `[PREFIX-PP]-###`).
  - Reference the ticket in commit messages (`[PREFIX]-123: ...`) and PR bodies.
  - Need a new ticket? Coordinate in [team channel] before writing code.
- Use short-lived branches: `feat/[PREFIX]-123-short-slug`.
- Respect freeze windows (contracts, core, public APIs). Do not merge into a frozen area
  without an approved ADR or documented exception.
- Surface blockers early, keep `tasks.md` status current, and hand off cleanly.

## 2. Task Flow

1. **Select a ticket** that is ready, within your ownership band, and roughly a small
   focused unit of work (about 20 minutes of focused work unless an ADR says otherwise).
2. **Collect context:** ADRs, SRS sections, existing implementation, crash reports, open PRs.
3. **Plan first.** Use the planning tool for any non-trivial task; update the plan after
   each step.
4. **Execute:**
   - Prefer fast tooling (e.g. `rg`, project build/test commands).
   - Maintain existing style; default to ASCII unless the file needs otherwise.
   - Do not roll back or overwrite unrelated changes.
5. **Validate** (see §4) and capture output.
6. **Document** the outcome using the PR template (§6) and update `tasks.md` if status changes.

## 3. Ownership Bands

| Area | Owner (interim) | Notes |
|---|---|---|
| `[path/to/contracts/]` | [Owner / TBD] | [Rules, generated files, freeze notes.] |
| `[path/to/core/]` | [Owner / TBD] | [Rules, freeze notes.] |
| `[path/to/ui/]` | [Owner / TBD] | [Rules, review requirements.] |
| `[path/to/hardware/]` | [Owner / TBD] | [Rules, validation gates.] |

Update this table as soon as ownership changes or a new area appears.

## 4. Quality Gates

Run every relevant check and record results in the PR template.

- **Baseline for all tickets**
  - `[build command]`
  - `[unit/integration test command]`
  - `[smoke/validation command]`
- **Area-specific checks:** [UI, hardware, firmware, simulation, schema, packaging, etc.]
- **SRS/docs checks:** run the SRS validator when the repo adopts it; update the affected
  SRS/ADR/traceability artifacts.
- Temporary helper scripts are fine; remove them before merge.

If you cannot run a required check (no hardware, missing dependency), note why and call out
follow-up verification.

## 5. Coding and Tooling Guidelines

- Use project-standard commands and tooling; state the shell in scripts/docs when it matters.
- Prefer surgical edits; avoid bulk or auto-generated changes without review.
- Follow analyzer/linter/formatter rules and nullable annotations.
- Keep public contracts and plugin manifests stable unless intentionally versioned.
- Preserve existing style and patterns in touched areas.

## 6. PR Template (required)

```markdown
## Task
- [PREFIX]-### Title

## Summary
- What changed (1-2 bullets) and why

## Testing / Validation
- [ ] [build command]
- [ ] [test command]
- [ ] [smoke/validation command]
- [ ] SRS/ADR/traceability updated where requirements or decisions changed

## Rollout / Flags / Risks
- Feature flag name(s) and default state
- Compatibility, migration or known risks
```

Only check a box after the command runs successfully. Include log snippets or links when
investigating failures. State what was not run and why.

## 7. Documentation and Configs

- Every feature ships with usage notes: README snippet, inline docs or config sample.
- New settings include a schema or example plus validation tests.
- Update ADR or SRS references whenever behavior changes; backfill missing links.
- Keep `tasks.md` in sync (`Status`, `Owner`, `Human QA` where used).

## 8. Freeze Windows

Document freeze windows here (contracts, core, public APIs, release candidates), their
trigger tickets/milestones, duration and the rule for exceptions/critical fixes. Only merge
critical fixes during a freeze, and capture ADR sign-off plus notes in the PR and
`tasks.md`.

## 9. Human in the Loop Verification

- Record the verifier in `tasks.md` (`Human QA` column) with name and date once the feature
  is exercised on real hardware or a representative environment.
- For operator-facing features, attach screenshots or scenario recordings to the PR or
  release notes.
- Note any difference between automated checks and human/field findings.

## 10. Quick Reference

- Issue tracker: `tasks.md` (or the project issue tracker)
- Specs: `docs/development/SRS` (sections and ADRs)
- Plugin manifests / configs / schemas: [paths]
- Support channel: [channel]
- SRS standard and templates: [engineering-standards link]

Stay focused, keep the build green, and deliver work that is useful and reliable in the
field.
