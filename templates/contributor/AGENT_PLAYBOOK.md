<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
<!-- Agent playbook template for SRS/ADR work. Adapt commands/paths per repo. -->

# SRS Agent Playbook

Use this playbook when an AI/agent helps with requirements, options, ADRs or SRS cleanup.
The human author remains responsible for correctness, evidence and review.

## Ground rules

- **Never invent requirements, evidence, measurements or decisions.** If something is
  unknown, write `TBD` and add an open question/issue.
- **Never mark a requirement `verified`** without a linked artifact that exists.
- **Do not renumber IDs** or rewrite accepted ADRs; supersede instead.
- **Keep changes scoped:** one requirement/ADR/cleanup theme per PR.
- **Run the checks** and report what actually ran; state what was not run.
- **Do not edit generated files by hand** (health/manifest/evidence/index/impact reports).

## Commands

```bash
# Validate the SRS (compact or full profile)
python scripts/validate_srs.py --profile compact docs/SRS.md
python scripts/validate_srs.py --profile full docs/development/SRS

# Regenerate reports (and check they are current)
python scripts/srs_report.py --profile compact docs/SRS.md \
  --manifest-out docs/srs-manifest.json --health-out docs/srs-health.md \
  --evidence-out docs/srs-evidence.md --index-out docs/srs-index.md
python scripts/srs_report.py --profile compact docs/SRS.md \
  --manifest-out docs/srs-manifest.json --health-out docs/srs-health.md \
  --evidence-out docs/srs-evidence.md --index-out docs/srs-index.md --check

# Change-impact report vs a git ref
python scripts/srs_report.py --profile compact docs/SRS.md \
  --impact-out docs/srs-impact.md --base-ref HEAD~1
```

## Playbooks

### Draft a requirement
1. Find the owning section and existing IDs; choose the next unused `R-<NS>-<NNN>`.
2. Write one observable statement with actor, condition and measurable threshold.
3. Fill `Source / C-IDs` (issue/standard/consideration) and `Key Metrics / Verification`.
4. Add it to the section traceability/evidence register as `planned`; update change log.
5. Run validator + report check; do not claim verification.

### Audit an SRS
1. Run the validator; group findings by category (links, headers, IDs, traceability,
   change logs, priorities).
2. Run `srs_report.py` and review health/evidence gaps.
3. Fix mechanical drift in separate commits from semantic changes.
4. Report unsupported items/risks; do not silently drop requirements.

### Propose an ADR
1. Confirm the option/decision matrix and affected requirement IDs exist.
2. Use the upstream ADR template (+ optional decision card); fill context, decision,
   consequences, alternatives, risks, references and change log.
3. Mark status Proposed; link from affected sections; never edit an accepted ADR's meaning.

### Change impact
1. Generate an impact report against the base ref.
2. Update verification/evidence, ADRs/options/interfaces and change logs.
3. Re-run validator + report check; include the impact summary in the PR.

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| YYYY-MM-DD | Initial agent playbook. | [Author] | |
