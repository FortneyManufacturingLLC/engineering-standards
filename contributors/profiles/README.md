---
# SPDX-License-Identifier: CC-BY-SA-4.0
title: Contributor Profiles
version: 0.1.0
status: draft
owner: Systems Engineering & Documentation
authors:
  - Jon Fortney
created: 2026-12-24
last_reviewed: 2026-12-24
review_cycle: Quarterly
license: CC-BY-SA-4.0
notes: How the contributor profile system works and how to add a profile.
---

# Contributor Profiles

Profiles are the human side of the contributor record: who is working on what, their
background and how to reach them. They are optional, community-facing and **not** an
authority, approval or security record.

This profile system was imported from the AgOpenNexus / AgOpenNext `docs/team/` convention
(originally created November 2025). The matching template is
[`templates/contributor/PROFILE.md`](../../templates/contributor/PROFILE.md).

## What lives here

- One profile per contributor in this directory, named with your GitHub username or a
  stable ASCII slug (for example `jon-fortney.md`).
- The shared template in [`templates/contributor/PROFILE.md`](../../templates/contributor/PROFILE.md).
- Project repositories may keep their own roster/profiles under `docs/team/` using the same
  template and link back to this directory for the format.

## Roles vs profiles

Roles describe **responsibility, not rank or authority**. The canonical descriptions and
review levels live in [`contributors/README.md`](../README.md). A profile describes a person
and their focus; it does not grant merge rights or approval authority.

## Add or update your profile

1. Copy [`templates/contributor/PROFILE.md`](../../templates/contributor/PROFILE.md).
2. Save it here as `<github-username>.md` (for example `double07killor.md`) or a stable
   ASCII slug matching your display name.
3. Fill in what you are comfortable sharing. Location, age, time zone and personal contact
   details are optional; use an approximate region/time zone if you prefer.
4. Keep roles/projects current and update `Last Updated`.
5. Open a pull request. No special form or agreement is needed beyond the normal
   contribution terms in [`contributors/README.md`](../README.md).

Project repos that keep a `docs/team/` roster can either link to profiles here or host their
own copies; avoid maintaining conflicting bios in two places.

## Profiles in this repo

| Contributor | Username | Notes |
|---|---|---|
| [Jon Fortney](jon-fortney.md) | `double07killor` | Imported starter profile (2025-11-08) from the original AgOpenNexus/AgOpenNext team directory |

## Change Log

| Version | Date | Changes | Author | PR / Issue |
|---|---|---|---|---|
| 0.1.0 | 2026-12-24 | Created profile directory guide; imported contributor profile convention and starter profile. | Jon Fortney | |
