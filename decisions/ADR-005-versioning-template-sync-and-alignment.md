# ADR-005 - Versioning, template sync and alignment governance

*(Status: Accepted)*

**Authors:** Jon Fortney
**Created:** 2026-12-24
**Last Updated:** 2026-12-24
**Related:** [upstream manifest](../docs/upstream-templates.json), [template sync script](../scripts/check_upstream_templates.py)

## 1) Context

Templates copied from another repo can silently drift; project repos calling a reusable
workflow from `@main` can be broken by changes. The org also needs a simple rule that forces
future deviations to be explicit.

## 2) Decision

- The standards repo uses SemVer-style versions and **release tags** (`v0.2.0` for this
  revision); project repos should pin a tag/commit for stable adoption and may track `main`
  only during pilots.
- Copied upstream templates (`03_SRS_Section_Template.md`, `04_Option_Template.md`,
  `05_ADR_Template.md`) are tracked in `docs/upstream-templates.json` with the upstream
  repo, ref/commit and SHA-256 hash. `scripts/check_upstream_templates.py` runs in CI to
  ensure local copies are not edited accidentally.
- Updating a copied template requires refreshing the manifest from a named upstream
  commit, re-running the validator/CI, and updating `docs/ALIGNMENT-WITH-AGOPENGPS-NEXUS.md`
  with the new commit and any changes.
- Every change to a rule or template must classify itself in the alignment document as:
  1. upstream-derived verbatim, 2. upstream-derived adapted, or 3. org extension/deviation —
  and explain any adaptation/deviation.
- Accepted decisions in `decisions/` are superseded, not rewritten.

## 3) Consequences

- CI catches accidental edits to the verbatim templates and stale hashes.
- Upstream changes become deliberate sync PRs with an auditable commit reference.
- Release tags give consumers a stable reference; `main` remains development.

## 4) Alternatives considered

- Always copy latest upstream automatically (rejected: uncontrolled churn).
- No manifest/hash check (rejected: copied templates drift silently).

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-24 | Accepted: SemVer tags, upstream template hash manifest/CI check, alignment classification rule for every rule/template change. | Jon Fortney | |
