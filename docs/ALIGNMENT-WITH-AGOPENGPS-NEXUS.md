---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Alignment with AgOpenGPS-Nexus
version: 0.1.1
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-26
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Source mapping, deliberate extensions/deviations, and drift audit against FortneyMFG/AgOpenGPS-Nexus.
---

# Alignment with AgOpenGPS-Nexus

The canonical upstream for the SRS standard is
**[FortneyMFG/AgOpenGPS-Nexus](https://github.com/FortneyMFG/AgOpenGPS-Nexus)**, default
branch `develop`, `docs/development/SRS/`. This document records exactly what comes from
upstream, where this repository's additions diverge, and why.

**Reviewed snapshot:** 2026-12-24, upstream commit
`4ff3d5429f5d68cb213b952ff1def5b2e0d42e76` (latest commit touching `docs/development/SRS`
at review time: `4ff3d542`, 2025-11-07). Upstream continues to evolve; re-check this
mapping when that repo changes its SRS templates or workflow.

> **TL;DR**
> - **Canonical upstream:** AgOpenGPS-Nexus `docs/development/SRS/` at the commit above.
> - **Copied verbatim:** section, option and ADR templates `03`–`05` (hash-pinned in CI).
> - **Mirrored:** `00_ReadMe`, `01_Project_Charter`, `02_System_Slices` structure and the
>   workspace conventions (inline headers, table columns, IDs, change logs, traceability).
> - **Org additions:** compact profile, validator/workflow, hardware addendum, contributor
>   facts/profiles, AGENTS/doc templates — each justified in §2.
> - **Audit:** upstream mechanical drift is recorded in §4–5; the upstream repo was not
>   modified.

## 1. What is taken directly from AgOpenGPS-Nexus

| Standard element | Upstream source | How this repo uses it |
|---|---|---|
| Section template | `docs/development/SRS/03_SRS_Section_Template.md` | **Copied verbatim** to `templates/srs/03_SRS_Section_Template.md` (SHA-256 pinned in `docs/upstream-templates.json`) |
| Option template | `docs/development/SRS/04_Option_Template.md` | **Copied verbatim** to `templates/srs/04_Option_Template.md` |
| ADR template | `docs/development/SRS/05_ADR_Template.md` | **Copied verbatim** to `templates/srs/05_ADR_Template.md` |
| Overall workspace layout | `00_ReadMe.md`, `01_Project_Charter.md`, `02_System_Slices.md`, `sections/`, `references/`, `appendices/` | Mirrored in the templates and required by the full profile |
| Document-type model | 00_ReadMe “What lives here” / “How this SRS is organized” | Charter → system slices → sections (requirements) → options → ADRs → references → traceability |
| Requirement table columns | 03 template: `ID \| Priority \| Category \| Summary \| Source / C-IDs \| Key Metrics / Verification` | Canonical columns enforced by the validator |
| Supporting tables | 03 template: Requirement Sources & Rationale; Requirement-to-Verification Map; Design Considerations/`C#`; Option Overview/Comparison Matrix/Decision Matrix; Traceability; Conformance | Kept in templates, examples and review checklist |
| Requirement grammar & clarity list | 03 template (RFC-2119 MUST/SHOULD/MAY; measurable forms; weak-word list; one behavior/actor/condition/metric) | Kept in standard, checklist and validator warnings |
| IDs | `R-`, `O-`, `Q-`, `ADR-`, `C#`, `RISK-`, `ISSUE-` conventions in templates and 00_ReadMe | Kept; modern requirement IDs are `R-<SECTION/DOMAIN>-<NNN>` (e.g. `R-OS-000`, `R-10-000`) |
| Inline metadata headers | 03/04/05 headers (`Status`, IDs, Version, Authors/Editors, dates, related sections/options/ADRs) | Required style for SRS docs instead of YAML front matter |
| Change-log format | Section/option/ADR tables: `Date \| Summary \| Author \| PR / Issue`; Charter: `Version \| Date \| Changes \| Author \| PR / Issue` | Required for section/option/ADR docs; Charter variant allowed for Charter |
| Section/option status flows | 00_ReadMe “Status transitions”; 04/05 template status vocabulary | Kept; see §4 for the upstream inconsistencies we surfaced rather than silently resolved |
| ADRs alongside sections | 56 ADR files under `sections/<NX_Domain>/` with names `<NN>-ADR-### - <Title>.md` | Followed; options also live beside sections |
| Traceability | 03 `[X.16] Traceability` table (`Requirement ID \| Related Option(s) \| ADR(s) \| Verification Artifact \| Implementation Reference`) and 00_ReadMe traceability roll-up | Per-section traceability required for sections that define requirements; 00_ReadMe roll-up optional |
| Contributor workflow | `AGENTS.md` (working agreements, task flow, ownership bands, quality gates, PR template, freeze windows, human-in-loop verification) | Adapted as `templates/contributor/AGENTS.md` with project placeholders |
| General-doc front matter | Four-field convention from `tools/scripts/lint-doc-front-matter.sh` on branch `codex/add-front-matter-template-to-docs`: `owner`, `status`, `last_reviewed`, `related_tickets` | Documented as optional for non-SRS docs; SRS docs do **not** use YAML |
| Docs navigation habits | `docs/README.md`, `docs/development/INDEX.md`, `docs/development/catalog.md` | Reflected in overview template and adoption guidance |

Templates 03–05 are unchanged copies so the Section/Option/ADR shapes match the upstream
workspace exactly.

## 2. What this repository adds (org extensions)

These are additions, not replacements for upstream conventions. Each uses the upstream
formatting/IDs/tables so content can move between the Nexus SRS and this standard without
translation.

| Addition | Why it exists | Where |
|---|---|---|
| **Compact SRS profile** | Not every repo needs a 9-domain workspace. Boards/firmware/libraries need one durable requirements doc (e.g. CM5-AIO-V1 hardware SRS) without inventing a different format. | `templates/srs/compact/SRS.md`, `examples/compact/`, `standards/srs/README.md` |
| **Machine validator** (`validate_srs.py`) | The Nexus template explicitly lists linting ideas (unique IDs, tables, links) but has no validator; a few checks catch drift mechanically. | `scripts/validate_srs.py` |
| **Reusable GitHub workflow** | Gives repos opt-in CI validation without copying the script. | `.github/workflows/srs-validate.yml` |
| **Hardware / embedded addendum** | AgOpenGPS-Nexus is a software/platform SRS. Hardware projects need directions on provisional vs validated limits, bench evidence, pin contracts, independent hardware safety, dated sourcing snapshots and scaling gates. | `standards/srs/hardware-addendum.md` |
| **Contributor facts + review levels (`L0`–`L4`)** | Upstream `AGENTS.md` is project-specific (NX tickets, freeze windows). The org needs a reusable base covering roles, non-author review, evidence, licensing/copyright, security and AI/agent rules. | `contributors/README.md` |
| **Contributor profiles** | Requested contributor-profile format. Found in `AgOpenNexus`/`AgOpenNext` `docs/team/` history (Nov 2025): `README.md`, `TEMPLATE.md`, and Jon Fortney's filled profile. AgOpenGPS-Nexus has no `docs/team/`. | `contributors/profiles/`, `templates/contributor/PROFILE.md` |
| **`AGENTS.md` template** | Upstream's AGENTS.md is a strong project workflow; this provides a blank reusable template for new repos. | `templates/contributor/AGENTS.md` |
| **Generic doc template** | Upstream has no standalone generic doc template outside SRS; this uses the upstream four-field front matter. | `templates/docs/DOC_TEMPLATE.md` |
| **Review checklist** | Condenses the upstream template's checks plus org review/evidence rules into one reusable list. | `standards/srs/review-checklist.md` |
| **Reports & manifest tooling** | Generates health, evidence/waiver register, index, machine-readable manifest and change-impact reports from canonical tables; `--check` in CI. | `scripts/srs_report.py`, `.github/workflows/srs-report.yml` |
| **Evidence / hazard / interface / decision-card templates** | Optional companion artifacts for verification evidence, hazard trace, cross-repo interfaces and scannable ADR cards. | `templates/srs/EVIDENCE_REGISTER.md`, `HAZARD_TRACE.md`, `INTERFACES.md`, `ADR_DECISION_CARD.md` |
| **Agent playbook + Markdown style guide** | Safe agent commands/rules for SRS work and readability conventions for docs. | `templates/contributor/AGENT_PLAYBOOK.md`, `docs/MARKDOWN_STYLE.md` |
| **Capability decomposition convention** | Splits functional SRS, hardware SRS, ADR, pin allocation and verification specification responsibilities; adds resource-requirements table guidance and capability section convention (Purpose, Functional/Performance/Resource requirements, Implementation Options, ADR scope, Open requirements). | `standards/srs/standard.md` §13–14, `templates/srs/compact/SRS.md` |
| **Capability registry + pinout renderer** | Derives pinout SVG/HTML from capability registry + pin allocation manifest + SRS manifest/evidence; badges only appear when capability requirements are verified; badges link to SRS. | `standards/pinout/README.md`, `scripts/render_pinout.py`, `examples/pinout/` |
| **Family/model evidence and coverage** | Org extension extracted from the hardware pilot. Shared algorithms validate parameter provenance, subject-scoped evidence and source-locked candidate coverage. Synthetic fixtures demonstrate reuse. Consumers retain hardware requirements, observations and decisions. Transport budgets and device-instance exclusivity retain explicit engineering review. | `standards/srs/family-workflow.md`, `scripts/family_model.py`, `scripts/family_srs.py`, `scripts/coverage_report.py`, `examples/family/` |
| **Operating-policy references** | Optional org extension binds complete model/application configurations to exact subject, applicable requirements, content hashes and evidence. Consumers own behavior defaults, domain validation and qualification. | `standards/srs/operating-policies.md`, `templates/srs/family/operating-policy.json` |
| **Adoption / provenance docs** | Explains how to roll the standard into repos and preserves lineage/credit. | `docs/ADOPTION.md`, `docs/PROVENANCE.md` |

## 3. What changed from the first draft (v0.1) of this repo

The first draft was built before locating `AgOpenGPS-Nexus` and borrowed later
AgOpenNexus/AgOpenNext conventions. Those were actual deviations from the upstream SRS and
are now removed:

| First-draft choice | Problem | Now |
|---|---|---|
| Mandatory 9-field YAML front matter on every SRS document | Upstream SRS docs have no YAML; they use inline metadata headers. Forcing YAML creates unnecessary churn and diverges from the source workflow. | SRS docs use inline headers; YAML is not required. General docs may use upstream's optional 4-field front matter. |
| Requirement columns renamed to `Requirement`, `Source / Rationale`, `Verification` | Upstream's canonical columns are `Summary`, `Source / C-IDs`, `Key Metrics / Verification`. | Restored exact upstream canonical columns. |
| Change log required `Version \| Date` | Upstream's section/option/ADR change logs use `Date \| Summary \| Author \| PR / Issue`; only the Charter uses a versioned table. | Restored upstream change-log columns; version lives in the inline header. |
| Separate `sections/`, `options/`, `adr/` folders and ASCII kebab-case filename recommendation | Upstream keeps `sections/<NX_Domain>/` with section docs, ADRs and options side by side using `NN_Title.md`, `NN-O# - Title.md`, `NN-ADR-### - Title.md`. | Restored upstream workspace layout/naming. |
| Global `TRACEABILITY_MATRIX.md` required for full profile | Upstream uses the per-section `[X.16] Traceability` table plus the 00_ReadMe roll-up; no global matrix file exists in the current SRS tree. | Per-section traceability required for sections with requirements; global matrix/markdown roll-up optional. |
| Simplified section/option/ADR templates that dropped legacy comparison, definitions, requirement sources, verification map, comparison/decision matrix, community sentiment, traceability, conformance | Lost dozens of hours of the original template's structure and depth. | `03`/`04`/`05` copied verbatim from upstream; `00`–`02` templates mirror upstream structure. |
| Section lifecycle `Collecting proposals → Under review → Ready for ADR → Decided` was imported from AgOpenNext governance | Upstream's 00_ReadMe contains this flow, but its 03 template placeholder (`[drafting/review/final]`) and actual docs use other labels too. Presenting only the AON flow without noting upstream was misleading. | Status vocabularies are documented from upstream as-is; the README flow is recommended, template labels are accepted, and the inconsistency is listed in §4. |
| Contributor facts sourced only from later AgOpenNexus/Next governance | Upstream's `AGENTS.md` is the project-specific working agreement and should carry into the reusable standard. | Retained org facts AND added the upstream-derived `AGENTS.md` template. |
| We did not document derivation of templates | Attribution/source traceability was missing. | Provenance and §1 now point to the exact upstream paths/commit; 03–05 are verbatim copies. |

## 4. Upstream inconsistencies surfaced (not our inventions)

While extracting rules from the live repo, these inconsistencies were found **inside
AgOpenGPS-Nexus itself**. We did not silently "fix" upstream; the standard states the
canonical choice and the validator accepts legacy forms where practical:

1. **Requirement column drift.** Of 54 requirement-like tables in the reviewed tree, 28 use
   the canonical `ID | Priority | Category | Summary | Source / C-IDs | Key Metrics /
   Verification` header. The other 26 use seven variants (`Summary | Verification`,
   `Requirement | Notes`, `Source / Reference`, etc.).
2. **Legacy IDs.** 415 requirement rows were parsed; 129 use legacy forms such as
   `R-31000` or `R-BLOCK-01` (2 digits / no namespace hyphen) rather than
   `R-<SECTION/DOMAIN>-<NNN>`. No duplicate IDs were found.
3. **Status vocabulary.** `00_ReadMe` Section status flow uses Collecting proposals / Under
   review / Ready for ADR / Decided; the 03 template placeholder says
   `[drafting/review/final]`; actual sections use Proposed, Draft–grid, Drafting, Revised,
   etc. ADRs mostly use `*(Status: ...)*` but 12 docs use alternative header forms.
4. **Option statuses.** 04 template says Proposed / Favored / In Review / Approved /
   Deprecated while 00_ReadMe says Draft / Under comparison / Candidate decision / Retired.
5. **Traceability coverage.** Only 12 of 42 section docs have an `[X.16] Traceability`
   subsection; there is no global matrix file. 03 template includes the section but most
   live sections have not filled it yet.
6. **Change logs.** 7 section docs have no Change Log heading; 2 of the existing tables omit
   the `PR / Issue` column. ADRs all have change logs.
7. **Broken/stale links.** 150 relative links fail to resolve (mostly stale option-catalog
   links in `00_ReadMe.md` to files that do not exist, a stale `../templates/OPTION.md`
   link, and old reference paths in `NOTES.md`/appendices).
8. **Table shape.** 64 table rows/separators have column-count mismatches (some are
   escaped-pipe or wide-table artifacts; still not clean Markdown).
9. **Priority vocabulary.** 7 requirement rows use `COULD`, which is not in RFC-2119 or the
   03 template list (`MUST/MUST NOT/SHOULD/SHOULD NOT/MAY`).
10. **Generic doc front matter.** Only 16 of 293 docs under `docs/` use YAML front matter;
    they mix `owner/status/last_reviewed/related_tickets` with a different
    `intent/status/source_branch/last_audit` set on reference-note files.
11. **Template links.** 00_ReadMe refers to `../templates/OPTION.md` which does not exist in
    the repo (the template lives at `04_Option_Template.md`).

**How the standard treats these:** the templates are the canonical contract. The validator
enforces the template for new/clean repos and reports drift in legacy ones; it does not
auto-rewrite or renumber existing Nexus docs. Cleaning up the upstream docs is separate
adoption work (start with links, canonical headers, missing traceability/change logs) and
should preserve their content and IDs.

## 5. Upstream drift snapshot from the validator

Running `python scripts/validate_srs.py --profile full <AgOpenGPS-Nexus>/docs/development/SRS`
against the reviewed commit (templates skipped, 117 active docs checked, 286 valid IDs in
canonical tables parsed) produced **445 errors / 8 warnings**. These are template
compliance gaps, not a judgment on the content:

| Finding | Count |
|---|---:|
| Broken relative links | 150 |
| Legacy/non-conforming requirement IDs | 138 |
| Table row/separator shape issues | 64 |
| Sections defining requirements without a traceability table | 30 |
| Requirement tables using non-canonical headers | 26 |
| Section/ADR/option docs without a recognized inline Status line | 12 |
| Traceability rows missing requirements defined in the same section | 8 |
| Missing Change Log heading (sections) | 7 |
| Traceability header variant | 3 |
| Priority value `COULD` (not RFC-2119) | 7 |
| Weak-word warnings in requirement summaries (warnings) | 8 |

Errors: 445; warnings: 8.

(The counts above are from the first audit run on the reviewed commit; rerun the validator
after upstream edits rather than treating them as fixed.)

## 6. License/attribution note

`AgOpenGPS-Nexus`'s repository root carries GPL-3.0. The SRS templates and standard text are
first-party work by Jon Fortney/Fortney Manufacturing LLC; they are adapted/copied here with
attribution and distributed with the rest of this repository's documentation under
CC-BY-SA-4.0 (scripts/workflows remain GPL-3.0-only). Third-party names and material remain
under their own terms. See [`PROVENANCE.md`](PROVENANCE.md) and the repo-level licenses.

## 7. How we will know if we stray again

- Every new addition or change to an SRS template/rule must update this alignment document
  in the same PR, stating whether it is:
  1. **Upstream-derived verbatim** (record source path/commit),
  2. **Upstream-derived adapted** (explain the adaptation), or
  3. **Org extension/deviation** (state what upstream lacks and why we need it here).
- Changes to upstream template copies 03/04/05 should be upstreamable; if upstream accepts
  them, re-copy here and note the upstream commit.
- The review checklist asks reviewers to check this document when changing templates or
  validator rules.

## Change Log

The family workflow's optional editorial journal is an org extension for owner-authorized
summary clarification against a historical baseline. It preserves the original semantic
hash and rejects changes to priority, source, category or verification through that path.
Modal wording checks compare obligation levels across both positive and negative clauses
and recognize lowercase modal words. Human review retains unresolved design decisions.

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-28 | Added optional model/application operating-policy ownership, source locks and evidence-scoping convention. | Codex for Fortney Manufacturing | |
| 2026-12-26 | Recorded summary-only editorial provenance and obligation-level warning correction. | Codex for Fortney Manufacturing | |
| 2026-12-26 | Classified the family/model extension, evidence and coverage hardening, transport review and source-driven report guidance. Verbatim upstream templates retain their pinned bytes. | Codex for Fortney Manufacturing | |
| 2026-12-24 | Initial alignment audit against AgOpenGPS-Nexus commit 4ff3d542: source mapping, org extensions, resolved first-draft deviations, upstream inconsistencies and drift snapshot. | Jon Fortney | |
