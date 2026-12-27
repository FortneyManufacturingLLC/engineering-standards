# Family, model, evidence and coverage workflow

Shared specifications define reusable capabilities. Each hardware model selects capabilities, binds parameters, allocates resources and records evidence for its exact revision and assembly. The shared tooling generates definition-level reports and subject-scoped conformance from those inputs.

## Ownership and schemas

Engineering-standards owns `family_model.py`, `family_srs.py`, `coverage_report.py` and the coverage presentation template. Consumers own requirements, decisions, selected values, model identities, pin allocations, evidence artifacts, catalog locks, scenarios and branding. The [synthetic example](../../examples/family/README.md) exercises a separate four-channel consumer.

The canonical schema identifiers are `engineering-srs-inventory/v1`, `engineering-board/v1`, `engineering-model-pinout/v1`, `engineering-evidence/v1`, `engineering-block/v1` and `engineering-parameter-constraints/v1`. Version1 also accepts preceding `ufc-*` identifiers for existing consumers. Legacy input retains its resolved schema identity and context-fingerprint behavior.

## Validation and evidence

The inventory declares document/model scope, decisions, options, board manifests and previews. Optional `srs_root` and `dependency_directories` configure discovery. Selected shared specifications and optional parameter contracts have content locks. Selection includes dependency closure and explicit optional-requirement exclusions.

Parameters retain kind, units, source requirements, conditions and target/unresolved/validated status. Null values remain unresolved. Validated parameters require verified source requirements. Complete pin allocation requires known contacts and full declared group membership. A physical contact belongs to at most one power-stage group.

Evidence retains subject, context hash, requirement hash, artifact/hash, procedure, conditions and reviewer. Stale identities and artifacts fail validation. Reviewed SHOULD waivers retain rationale. Evidence stays scoped to the exact model, PCB revision and assembly. Versioned blocks lock released contracts, populations and source artifacts while retaining model integration obligations.

Text artifact hashes normalize CRLF to LF for supported text formats. Binary hashes use exact bytes. Hashes identify content. Qualification requires the engineering procedure, conditions and reviewed result.

## Entry points

```bash
python scripts/family_srs.py generate --root /path/to/consumer
python scripts/family_srs.py check --root /path/to/consumer
python scripts/coverage_report.py generate --root /path/to/consumer --plan docs/coverage/plan.json --board-index /path/to/boards --equipment-index /path/to/equipment
python scripts/coverage_report.py check --root /path/to/consumer --plan docs/coverage/plan.json --board-index /path/to/boards --equipment-index /path/to/equipment
```

The family default inventory is `docs/SRS/inventory.json`. `--inventory` selects another project-relative file. `--config` supplies consumer presentation and optional migration settings. `build_outputs(root, inventory, config=...)` exposes the same behavior to project CLI adapters. Reports cover definitions, health, index, evidence and per-model manifest, parameters, conformance and allocation.

Optional baseline configuration checks preservation of canonical requirement semantics. Project-specific hooks, historical baseline data and report labels stay in the consumer. The original copied section/option/ADR templates retain their existing provenance manifest.

The coverage plan declares `model_path`, `pinout_path`, `output_prefix`, catalog locks, channel proposals, cases and scenarios. Optional `presentation` supplies title, project and support attribution. Catalogs use exact Git commits and data-file SHA-256 values. The reader checks committed blobs and rejects drift. The current hardware schema names the logical envelope `field_channel_count`.

Coverage checks known source records/contacts/capabilities, complete resource groups and exclusive channel use. Explicit current/voltage comparisons support A/mA and V/mV conversions. Quantities retain source conditions and nominal/minimum/maximum/startup/stall/unknown semantics. Conditional permanent-power demand stays separate from command-lead current. Candidate coverage and values within proposed targets retain electrical, timing, aggregate-load and qualification obligations.

## Upstream-first improvements

1. Put reusable algorithm, validation, renderer and template changes in engineering-standards with synthetic regression fixtures.
2. Run the existing standards gates and separate synthetic consumer before publishing the shared commit.
3. Pin the exact commit in each adopting project's tooling lock and CI checkout.
4. Run the consumer's existing corpus, artifact checks and applicable rendered-behavior checks.
5. Keep adapters small and project-specific. Requirements, selected values, datasets and branding stay in the consuming repository.

Corrections to shared behavior follow this workflow, followed by an explicit tested pin update. The synthetic fixture demonstrates reuse without adopting another project's hardware selections.
