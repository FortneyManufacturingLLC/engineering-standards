---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: SRS Review Checklist
version: 0.1.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: Minimum human review pass for SRS sections, options and ADRs.
---

# SRS Review Checklist

Use this alongside the validator (`python scripts/validate_srs.py ...`). Passing the
validator is necessary for full/compact structure; this checklist covers quality and intent.

## Author pre-flight

- [ ] The artifact is in the right place and uses the right profile (compact or full).
- [ ] Front matter is complete; version bumped; `last_reviewed` updated; change log row added.
- [ ] Purpose/scope states what this document governs and what is explicitly out of scope.
- [ ] Context, dependencies and assumptions are stated (and linked where they live elsewhere).
- [ ] Validator passes locally with the chosen profile.
- [ ] Relative links resolve; no placeholder text like `[TBD]` remains without an open question.
- [ ] No accidental secrets, credentials, personal data, vendor CAD or unlicensed third-party
      material is included.

## Requirements

- [ ] Each requirement states one observable behaviour/constraint with a clear actor and
      condition; compound requirements are split where practical.
- [ ] Priority is one of MUST / MUST NOT / SHOULD / SHOULD NOT / MAY and is justified where
      non-obvious.
- [ ] Every quantitative requirement includes units, conditions, tolerance/threshold and
      where relevant the stress case (not just nominal).
- [ ] Weak words ("fast", "robust", "adequate", "appropriate", "etc.") are replaced with
      measurable criteria or explicitly defined terms.
- [ ] Implementation choices are not smuggled into requirements unless they are genuine
      constraints/interfaces; options are captured separately.
- [ ] Each requirement has a source/rationale and a verification method with a concrete
      check/artifact.
- [ ] Unverified limits/claims are marked proposed/target/TBD rather than presented as
      validated.
- [ ] Unsupported requirements, compromises, exclusions and known risks are recorded — not
      omitted.

## Traceability and verification

- [ ] Requirement IDs are unique, stable and follow the ID pattern; no retired ID has been
      reused.
- [ ] Full profile: every requirement appears exactly once in the traceability matrix and the
      matrix has no unknown IDs.
- [ ] Matrix status is honest: `verified` has real evidence; `planned`/`failed`/`waived` has
      a next action/reason; waivers have an owner/approver.
- [ ] Verification evidence distinguishes inspection/analysis/test/demonstration/evaluation
      and links to the artifact.
- [ ] Requirements affected by a decision link to the relevant ADR(s).

## Options and decisions

- [ ] Options are implementation-neutral enough to be evaluated and include credible
      alternatives, constraints, risks and validation plan.
- [ ] Decision matrix/evaluation cites evidence and dates; scoring assumptions are stated.
- [ ] An accepted ADR records the decision, scope, consequences, rejected alternatives,
      affected requirement IDs and follow-up actions.
- [ ] Accepted ADRs are superseded rather than silently rewritten when direction changes.
- [ ] The chosen option's acceptance criteria exist before the section moves to *Decided*.

## Hardware / embedded addendum checks

- [ ] Operating range, absolute maximum and transient survival are separate requirements
      with conditions.
- [ ] Per-channel, per-group and aggregate ratings are distinct and supported by connector,
      harness, return path and thermal analysis.
- [ ] Pin allocation/interface contract exists; package resources (timers/PWM, DMA, ADC
      triggers, alternate functions, interrupts) are validated, not just GPIO count.
- [ ] Inputs/outputs have explicit voltage/current limits, mode exclusivity, protection and
      unpowered/backfeed behaviour.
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
