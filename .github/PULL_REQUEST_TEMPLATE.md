<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->

## Summary

<!-- What changed and why? Link issue/discussion and requirement/ADR IDs where applicable. -->

## Change type / review level

- [ ] `L0` trivial (typos/formatting; no meaning change)
- [ ] `L1` minor/internal (one non-author review)
- [ ] `L2` domain change (domain lead + non-author review)
- [ ] `L3` cross-domain / API / requirement change (two reviewers + linked SRS/ADR)
- [ ] `L4` architecture / governance / license / safety concept (owner + non-author systems engineer/maintainer)

## Scope and impact

- Affected areas/IDs:
- Compatibility, migration or rollout notes:
- Unsupported requirements / open risks / follow-ups:

## Validation evidence

<!-- Commands run, results, logs/measurements/screenshots, links to evidence. State what was NOT run. -->

- [ ] Local checks passed:
  - [ ] `python scripts/validate_srs.py --profile compact examples/compact/SRS.md`
  - [ ] `python scripts/validate_srs.py --profile full examples/full`
  - [ ] (project repos) SRS validation / project tests
- [ ] Docs/templates/changelog updated where behaviour or rules changed
- [ ] No secrets, private data or unlicensed third-party material included

## Licensing

- [ ] I agree this contribution may be distributed under the license of the area I changed.
