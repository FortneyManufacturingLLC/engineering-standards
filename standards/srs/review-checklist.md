---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: SRS Review Checklist
version: 0.2.1
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-26
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Minimum human review pass for SRS sections, options and ADRs (aligned to the AgOpenGPS-Nexus templates).
---

# SRS Review Checklist

Use this alongside the validator (`python scripts/validate_srs.py ...`). Passing the
validator is necessary for structural compliance; this checklist covers quality, intent and
the upstream template's content expectations.

## Header and document control

- [ ] Section/option/ADR uses the upstream template header (Status line, ID, version/authors,
      dates, related sections/ADRs, dependencies) — inline metadata, not YAML front matter.
- [ ] Status matches the lifecycle in the standard/README; version and `Last Updated`
      reflect the change.
- [ ] Change-log heading + table (`Date | Summary | Author | PR / Issue`) is present and has
      a row for this change.
- [ ] Absolute links (if any) are current; relative links resolve; no placeholder text like
      `[TBD]` remains without an open question.
- [ ] No secrets, credentials, personal data, vendor CAD or unlicensed third-party material
      is included.

## Section completeness (from 03_SRS_Section_Template)

- [ ] Purpose & scope: what this section governs and what is explicitly out of scope.
- [ ] Context: dependencies, assumptions and boundaries; definitions for non-obvious terms.
- [ ] Legacy comparison: how prior/legacy implementations behaved, limitations and
      modernization opportunities (informative, sourced).
- [ ] Requirements: canonical table with ID, Priority, Category, Summary, Source / C-IDs,
      Key Metrics / Verification; RFC-2119 terms; no weak words without measurable criteria.
- [ ] Requirement Sources & Rationale table filled for requirements needing traceability.
- [ ] Acceptance Criteria & Verification + Requirement-to-Verification Map define thresholds
      and artifacts.
- [ ] Constraints and non-functional requirement classes addressed where applicable.
- [ ] Risks & Open Issues table has IDs, impact, mitigation/status and owner.
- [ ] Design Considerations / Assumptions & Preconditions captured and referenced as C-IDs
      from requirements.
- [ ] Option Overview, Comparison Matrix and Decision Matrix (weights, scoring scale,
      evidence, weighted total, decision summary) are present for non-trivial choices.
- [ ] Evaluation & Verification, Implementation Policy and Community Sentiment captured as
      applicable.
- [ ] `[X.16] Traceability` table maps every requirement to options, ADRs, verification
      artifacts and implementation references.
- [ ] Conformance block and Standards Context retained; placeholders replaced.
- [ ] Unsupported requirements, compromises, exclusions and known risks are recorded — not
      omitted.

## Requirements

- [ ] Each requirement states one observable behaviour/constraint with a clear actor and
      condition; compound requirements are split where practical.
- [ ] Priority is one of MUST / MUST NOT / SHOULD / SHOULD NOT / MAY and is justified where
      non-obvious.
- [ ] Every quantitative requirement includes units, conditions, tolerance/threshold and
      where relevant the stress case (not just nominal).
- [ ] Weak words ("fast", "robust", "adequate", "appropriate", "etc.") are replaced with
      measurable criteria or explicitly defined terms.
- [ ] Wording cleanup preserves obligation strength, polarity, scope, quantities and open
      engineering questions. Remaining warnings have a disposition and rationale. Required
      positive and negative clauses share an obligation level. Optional features may retain
      mandatory safety or interface constraints.
- [ ] Implementation choices are not smuggled into requirements unless they are genuine
      constraints/interfaces; options are captured separately.
- [ ] Each requirement has a source/rationale and a verification method with a concrete
      check/artifact/pass criterion.
- [ ] Unverified limits/claims are marked proposed/target/TBD rather than presented as
      validated.
- [ ] Requirement IDs follow `R-<SECTION/DOMAIN>-<NNN>`, are unique, and no retired ID was
      reused.

## Traceability and evidence

- [ ] Every requirement in the section appears in `[X.16] Traceability`.
- [ ] Traceability links real artifacts or marks planned/TBD honestly; no unrun checks are
      recorded as evidence.
- [ ] Verification distinguishes inspection/analysis/test/demonstration/evaluation and links
      to the artifact.
- [ ] Requirements affected by a decision link to the relevant ADR(s).
- [ ] Waivers name the requirement/decision, reason and approver.
- [ ] Family/model evidence identifies the exact PCB, assembly and variant, with current
      context, requirement and artifact hashes. Procedure, conditions, reviewer and any
      waiver rationale contain meaningful text.
- [ ] Shared parameter sources remain in model parameter provenance. Constraints use finite
      quantities and ordered ranges. Selected capabilities have their own applicable
      requirements and satisfy their dependency obligations.

## Options and decisions

- [ ] Option document follows `04_Option_Template`: summary; problem/goals/non-goals;
      architecture overview; interfaces/contracts; dependencies/constraints; security/privacy
      & compliance; performance/sizing; operability; packaging/distribution; migration/
      rollout/backout; risks; alternatives; validation plan; effort/complexity; community
      impact; references; change log; review checklist.
- [ ] Decision matrix/evaluation cites evidence and dates; weighting method and scoring
      anchors are stated.
- [ ] ADR follows `05_ADR_Template`: context; decision; consequences (positive/negative and
      follow-ups); rationale; alternatives; implementation/governance; risks/mitigations;
      legacy notes; governance updates; references; change log.
- [ ] Accepted ADRs are superseded rather than silently rewritten when direction changes.
- [ ] The chosen option's acceptance criteria exist before the section moves to Decided.

## Hardware / embedded addendum checks (org extension)

- [ ] Operating range, absolute maximum and transient survival are separate requirements
      with conditions.
- [ ] Per-channel, per-group and aggregate ratings are distinct and supported by connector,
      harness, return path and thermal analysis.
- [ ] Pin allocation/interface contract exists; package resources (timers/PWM, DMA, ADC
      triggers, alternate functions, interrupts) are validated, not just GPIO count.
- [ ] Inputs/outputs have explicit voltage/current limits, mode exclusivity, protection and
      unpowered/backfeed behaviour.
- [ ] Equipment variants retain separate power, command and return roles, plus nominal,
      minimum, maximum, startup/stall, duty and environmental conditions. Minimum or typical
      data leaves any unsupported worst-case demand open.
- [ ] Transport alternatives identify framing/overhead, available messages, configured data
      rates, latency/jitter and device response. Device-instance exclusivity and shared
      peripheral/concurrency budgets are reviewed alongside pin allocation.
- [ ] Coverage cases cite their selected equipment and source contacts. Numeric target
      comparisons retain pending circuit implementation and qualification work.
- [ ] Safety protections independent of firmware, reset/boot safe state, watchdog/shutdown,
      timeout/recovery and common-cause analysis are covered where applicable.
- [ ] Baseline audit classifies existing functions Preserve/Replace/Remove/Evaluate before
      removal.
- [ ] Sourcing/cost claims are dated snapshots with source named; BOM targets are not
      presented as validated costs.
- [ ] Scaling gate deliverables (reference cell, calculations, thermal/aggregate analysis,
      priced BOM, compliance matrix, test plan) are complete before replicating channel
      groups.

## Reviewer sign-off

- [ ] Scope and requirements are clear enough that a new contributor can work without the
      author in the room.
- [ ] The review level is appropriate (`L0`–`L4`); required non-author reviewers/approvers
      are included.
- [ ] Evidence and limitations are stated; no claim in the PR or document overstates what was
      verified.

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-26 | Added intent-preserving wording review and justified-warning disposition guidance. | Codex for Fortney Manufacturing | |
| 2026-12-26 | Added family evidence, parameter provenance, source-bound coverage and transport-profile review checks. | Codex for Fortney Manufacturing | |
| 2026-12-24 | Updated checklist to mirror the upstream AgOpenGPS-Nexus section/option/ADR templates and inline change-log conventions. | Jon Fortney | |
