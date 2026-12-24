---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Contributor Facts
version: 0.1.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Org-level contributor expectations, roles, review levels, licensing facts and profiles.
---

# Contributor Facts

This is the short, durable version of how contributing works across Fortney Manufacturing
open-source projects. Project repositories may add local setup, build and domain rules, but
these facts are the shared baseline.

> **If you read only five things**
> 1. Roles describe **responsibility, not rank or authority**.
> 2. Small, scoped pull requests with clear evidence are the default contribution path.
> 3. Every PR gets a review by someone other than its author; higher-impact changes need
>    more evidence and more reviewers.
> 4. You keep your copyright. Normal contributions are licensed under the license of the
>    area you change; no contributor agreement or sign-off paperwork is required for
>    ordinary PRs.
> 5. Decisions, requirements and safety behaviour are recorded in the
>    [SRS](../standards/srs/README.md) and ADRs, not only in chat, commit messages or PR
>    threads.

The formal licensing, stewardship and commercial-licensing policy is the public
[Open Source, Community Stewardship & Intellectual Property Policy](https://github.com/FortneyManufacturingLLC/governance).
If this summary and that policy differ, the policy controls.

## Roles and responsibilities

| Role | Responsibility | Authority / notes |
|---|---|---|
| **Project Coordinator / Owner** | Overall project direction, governance interpretation, milestone and release stewardship, conflict resolution | Final arbiter on scope and governance; approves `L4` changes; may request additional community review |
| **Maintainer / Project Lead** | Repository health, releases, CI, review merges, implementation oversight within a domain | Merges only after required reviews/evidence; does not bypass safety/architecture review |
| **Systems Engineer / Documentation Steward** | Owns the SRS/ADR structure, requirements quality, traceability and decision history | Steers requirement/ADR edits, checks traceability and verification evidence; neutral steward, not owner of the contributors' work |
| **Reviewer** | Independent peer review of correctness, clarity, risk and test coverage | Must not be the PR author; can require evidence before merge |
| **Contributor** | Proposes issues, requirements, docs, designs, code, tests, hardware changes or field feedback | Anyone; contributions welcome under repository license and review rules |
| **Field tester / User** | Tests builds/boards in real conditions, reports regressions and usability/operator feedback | Field evidence is first-class input to requirements and ADRs |
| **Emeritus / Alumni** | Former maintainers/contributors who remain credited | No standing authority unless re-engaged; history and attribution remain |

A project can combine roles when the team is small (especially during interim stewardship),
but every change still follows the evidence and non-author review rules below.

## How contribution works

1. **Start with context.** Read the project README, `CONTRIBUTING.md`, `AGENTS.md` (if
   present), LICENSE/third-party notices, and the SRS/ADRs for the area you are changing.
2. **Open or find an issue/discussion** for anything non-trivial — especially new features,
   requirement changes, architecture, safety or governance. Small fixes can go straight to PR.
3. **Branch and keep it scoped.** Use the project's branch naming (`feature/`, `fix/`,
   `docs/`, `refactor/` or its equivalent). Do not mix unrelated refactors with a feature or
   bug fix.
4. **Update the right documents.** If behaviour, interface, requirement, safety or workflow
   changes, update the affected docs/SRS/ADR/traceability artifact alongside the change.
5. **Show your evidence.** Run the relevant build/tests/checks and record what you ran.
   If something could not be run, say exactly what was not run and why.
6. **Open the PR** with:
   - what changed and why;
   - linked issue/discussion and, where applicable, requirement/ADR IDs;
   - risk/impact and any compatibility or migration notes;
   - validation evidence (commands, results, logs/screenshots/measurements);
   - anything intentionally unsupported or left open.
7. **Review.** Resolve feedback; a reviewer who is not the author approves. Do not merge
   changes that alter architecture, safety, public contracts or governance without the
   required level of review and recorded decision.

Ground rules:

- Preserve existing patterns and conventions in the area you touch.
- Do not rename, move or delete broad areas without explicit coordination in the PR.
- Keep public contracts, schemas and plugin manifests stable unless intentionally versioned.
- Never remove existing copyright/license notices or third-party attribution.
- Never commit secrets, credentials, vendor CAD or other third-party material without a
  compatible license; check `THIRD_PARTY_NOTICES.md` / `LICENSES/` where present.
- Security vulnerabilities: use the repository's private vulnerability reporting, not a
  public issue (see the project's `SECURITY.md` and the org security policy).
- Safety-critical behaviour: report even suspected hazards privately if public disclosure
  could lead to harm before a fix is available.

## Decision and review levels

Default org levels, adapted from the AgOpenNexus governance framework. A project may map
role names to its actual maintainers or tighten these rules, but must preserve non-author
review, evidence and recorded decisions for architectural/safety changes.

| Level | Scope | Examples | Required evidence | Approval |
|---|---|---|---|---|
| **L0 — Trivial** | Typos, formatting, comments; no meaning change | Fixing grammar, whitespace, broken link | None | Self-merge after CI passes |
| **L1 — Minor / Internal** | Tooling, build scripts, non-functional refactors, clarifications | CI tweak, internal rename, wording clarification that keeps intent | Build/test where applicable; note what ran | One non-author Reviewer or Maintainer |
| **L2 — Domain feature / refactor** | Confined to one area, no public interface change | UI tweak, algorithm tuning, adding a requirement within one section | Tests updated/passing or measured evidence; rationale in PR | Project Lead/domain reviewer + one non-author Reviewer |
| **L3 — Cross-domain / API change** | Spans modules, changes a public interface/contract/requirement, adds a section | New protocol message, schema change, cross-domain requirement, requirement supersession | Design note or evaluation; linked SRS + draft/updated ADR; validation plan | At least two Maintainers or Systems Engineers (non-author) |
| **L4 — Architecture / governance / license / safety concept** | Architecture direction, safety concept, governance, licensing, breaking platform change | New ADR framework, safety inhibit concept, license/contribution policy, platform split | ADR/RFC with rationale and acceptance criteria; validation/rollout plan | Project Coordinator/Owner + at least one non-author Systems Engineer or Maintainer |

Additional rules:

- Evidence is required above `L1`: requirement/ADR references, benchmarks/tests, design
  comparison, implementation notes and updated docs/changelogs. Missing evidence is grounds
  to request changes or reject.
- Every PR must be reviewed by at least one person who did not author it.
- A PR that changes a requirement or accepted ADR must not leave the SRS/traceability
  artifact stale.
- If reviewers disagree or scope crosses domains, the Project Coordinator/Owner mediates
  and records the ruling with the decision.

## Licences, copyright and contribution terms

This is a summary of contributor-facing facts; the
[org governance policy](https://github.com/FortneyManufacturingLLC/governance) and each
repository's `LICENSE` control.

- **You keep your copyright** on your contributions.
- **No CLA or DCO forms** are required for normal contributions unless a project explicitly
  says otherwise for a specific contribution (for example, where alternative commercial
  licensing needs additional written permission).
- By opening a PR, you agree your change may be distributed under the license of the area
  you changed. No fee, sign-off or paperwork is needed for ordinary fixes, docs or features.
- If Fortney wants to include a larger contribution in a commercial-licensing arrangement,
  it will ask in writing. You are free to decline; declining does not change the open-source
  license or your existing contribution.

Typical license by content type for new first-party Fortney projects (the repository's
actual `LICENSE` always wins):

| Content | Default license |
|---|---|
| Open-source applications, firmware, libraries, tools/scripts | GPL-3.0-only (network services: AGPL-3.0-only) |
| Documentation, SRS/standards, templates, media text | CC-BY-SA-4.0 |
| Open hardware: PCB, schematic, mechanical CAD | CERN-OHL-S-2.0 |
| Public SDKs, API clients, plugin interfaces, integration libraries | Apache-2.0 |
| Example integrations/plugins | MIT or Apache-2.0 |
| Logos, trademarks, brand assets | Project-specific trademark policy; no implied endorsement |
| Existing community projects/forks | Preserve their existing license and community conventions |
| Third-party dependencies/CAD/assets | Their own terms; preserve notices and do not relicense |

`Copyright (c) [Year] Fortney Manufacturing LLC` is used for company-owned work. Never
remove or alter third-party notices; never assume Fortney owns community-originated work
just because it hosts, funds or maintains the repository.

## Evidence expectations

Use evidence proportional to the change. Useful forms:

- tests/builds/static checks and the commands that ran;
- benchmarks or measurements with hardware/software version, conditions and pass threshold;
- design comparison or decision matrix (with dates/assumptions);
- inspection or review records for schematics, pin maps, safety chains or documents;
- links to requirement IDs, ADRs or issues;
- screenshots/log excerpts for UI or field behaviour.

"Works on my machine", "should be fine" and "tested" without scope are not evidence. State
limitations honestly: partial test coverage, unverified hardware, assumptions and follow-up
issues belong in the PR and, where they affect requirements, in the SRS traceability table.

## AI / agent-assisted contributions

Agents and AI coding tools are welcome when used responsibly. The same rules apply:

- The human author is responsible for correctness, licensing, security and review.
- Disclose material agent/tool use where the repository asks; do not misrepresent generated
  work or fabricated test results as independently verified.
- Agents must not bypass review, branch protections, safety gates or licensing checks, and
  must not commit secrets, private data or unlicensed third-party material.
- Agent-generated docs/code still need the same evidence, tests and scope discipline.
- Follow a repository's `AGENTS.md` / local rules when present.

## Contributor profiles

Profiles are the human side of the contributor record: who is working on what, their
background and how to reach them. They are optional, community-facing and not an authority
or approval record. Roles and governance live in the tables above and in project governance
documents; profiles describe people.

- Shared format and template: [`contributors/profiles/README.md`](profiles/README.md) and
  [`templates/contributor/PROFILE.md`](../templates/contributor/PROFILE.md).
- Imported starter profile: [`contributors/profiles/jon-fortney.md`](profiles/jon-fortney.md).
- Project repos can host their own roster/profiles under `docs/team/` using the same
  template and link back to this standard.

To add or update a profile, copy the template, fill in what you are comfortable sharing,
and open a PR. Location, age, time zone and personal contact details are optional. Keep
profiles factual and respectful; update them when roles/projects change.

## Where to find things

| Need | Where |
|---|---|
| Org licensing/stewardship/IP policy | [`FortneyManufacturingLLC/governance`](https://github.com/FortneyManufacturingLLC/governance) |
| SRS model and rules | [`standards/srs/README.md`](../standards/srs/README.md), [`standard.md`](../standards/srs/standard.md) |
| SRS/hardware templates | [`templates/srs/`](../templates/srs/), [`templates/contributor/AGENTS.md`](../templates/contributor/AGENTS.md) |
| Why the SRS standard looks the way it does | [`docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`](../docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md) |
| Adoption guide + validator workflow | [`docs/ADOPTION.md`](../docs/ADOPTION.md) |
| Org profile & org automation | [`FortneyManufacturingLLC/.github`](https://github.com/FortneyManufacturingLLC/.github) |
| Security reporting | Repository `SECURITY.md` / org security policy; report privately |

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Initial contributor facts: roles, workflow, L0–L4 review levels, licensing summary, evidence, AI/agent rules and profile links. | Jon Fortney | |
