# Family, model, evidence and coverage workflow

Shared specifications define reusable capabilities. Each hardware model selects capabilities, binds parameters, allocates resources and records evidence for its exact revision and assembly. The shared tooling generates definition-level reports and subject-scoped conformance from those inputs.

## Ownership and schemas

Engineering-standards owns `family_model.py`, `family_srs.py`, `coverage_report.py` and the coverage presentation template. Consumers own requirements, decisions, selected values, model identities, pin allocations, evidence artifacts, catalog locks, scenarios and branding. The [synthetic example](../../examples/family/README.md) exercises a separate four-channel consumer.

The canonical schema identifiers are `engineering-srs-inventory/v1`, `engineering-board/v1`, `engineering-model-pinout/v1`, `engineering-evidence/v1`, `engineering-block/v1` and `engineering-parameter-constraints/v1`. Version1 also accepts preceding `ufc-*` identifiers for existing consumers. Legacy input retains its resolved schema identity and context-fingerprint behavior.

## Validation and evidence

The inventory declares document/model scope, decisions, options, board manifests and previews. Optional `srs_root` and `dependency_directories` configure discovery. Selected shared specifications and optional parameter contracts have content locks. Selection includes dependency closure and explicit optional-requirement exclusions.

Parameters retain kind, units, source requirements, conditions and target/unresolved/validated status. Null values remain unresolved. Validated parameters require verified source requirements. Complete pin allocation requires known contacts and full declared group membership. A physical contact belongs to at most one power-stage group.

Shared constraint numbers must be finite, ranges ordered and scalar bounds numeric.
The model parameter must retain every source requirement required by its shared contract.
Additional model-specific source requirements may supplement those sources. Each selected
capability needs applicable requirements in its own specification, alongside its dependency
requirements.

Evidence retains subject, context hash, requirement hash, artifact/hash, procedure, conditions and reviewer. Stale identities and artifacts fail validation. Reviewed SHOULD waivers retain rationale. Evidence stays scoped to the exact model, PCB revision and assembly. Versioned blocks lock released contracts, populations and source artifacts while retaining model integration obligations.

Completed evidence records require nonblank text for procedure, conditions and reviewer.
Waiver rationale uses the same rule. Reviewers inspect the linked result, its acceptance
threshold and the recorded conditions before accepting a verified claim.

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

### Reviewed wording changes

When an owner authorizes editorial clarification, retain the historical migration baseline
and supply `editorial_changes_path` in consumer configuration. The optional journal uses
`engineering-requirement-editorials/v1`, the exact `baseline_commit` and a `changes` list.
Each change records its `id`, complete original semantic `before` row, `after_summary`,
`reason` and `reviewer`. The original row must match the historical baseline hash.

Only the summary may change through this path. IDs, priorities, categories, source and
verification fields retain their baseline values. Duplicate, stale, unattributed and
unrecorded changes fail validation. Crosswalk and impact reports identify applied edits.
Preserve unresolved design questions and review intent explicitly. Substantive requirement
changes follow the project's requirement-change process.

Editing a specification still changes its content hash. Refresh selected specification and
parameter-contract locks after review. Existing evidence must pass the updated context,
requirement and artifact checks before any verified claim is reused.

The coverage plan declares `model_path`, `pinout_path`, `output_prefix`, catalog locks, channel proposals, cases and scenarios. Optional `presentation` supplies title, project and support attribution. Catalogs use exact Git commits and data-file SHA-256 values. The reader checks committed blobs and rejects drift. The current hardware schema names the logical envelope `field_channel_count`.

Coverage checks known source records/contacts/capabilities, complete resource groups and exclusive channel use. Explicit current/voltage comparisons support A/mA and V/mV conversions. Quantities retain source conditions and nominal/minimum/maximum/startup/stall/unknown semantics. Conditional permanent-power demand stays separate from command-lead current. Candidate coverage and values within proposed targets retain electrical, timing, aggregate-load and qualification obligations.

Catalog record and scenario identities are unique. Each numeric check names equipment
included in its case. A minimum demand below the model limit leaves upper demand unresolved.
A minimum demand above that limit establishes a numeric gap. Nonfinite values, booleans,
empty numeric lists and malformed comparison ranges fail validation.
Dedicated transport or power-path cases may consume zero logical field channels. Their
companion resources still require allocation and engineering review.

## Electrical and transport coverage review

For controlled model/application behavior choices, see the optional
[operating-policy contract](operating-policies.md). It binds selected configuration to
subject, requirements, content locks and evidence while consumers own policy semantics.

Record the exact equipment variant, operating profile, supply and signal roles, return path,
source revision and unresolved quantities. Preserve continuous, startup, stall, duty and
temperature conditions when comparing driver capacity. Aggregate supply, return, connector
and thermal budgets need separate analysis for each simultaneous-use scenario.

For each transport alternative, record the physical layer, framing, baud or bit rate,
payload or messages per update, configured output rate, latency/jitter requirement and
device response time. Include protocol overhead and other traffic in the capacity analysis.
A serial baud rate and a sensor's measurement update rate describe different quantities.
Identify which messages, precision or timing features each transport actually exposes.

Record mutually exclusive profiles on the same device and shared UART, I2C, timer, ADC,
DMA or driver resources. State whether alternatives describe one configurable device or
independent simultaneously connected instances. The current coverage engine checks logical
channel allocation and explicit voltage/current quantities. Transport budgets, device-instance
exclusivity and aggregate electrical behavior require linked contract analysis and review.

Use the [hardware addendum](hardware-addendum.md) and [review checklist](review-checklist.md)
for engineering acceptance alongside the machine-checkable subset.

## Upstream-first improvements

1. Put reusable algorithm, validation, renderer and template changes in engineering-standards with synthetic regression fixtures.
2. Run the existing standards gates and separate synthetic consumer before publishing the shared commit.
3. Pin the exact commit in each adopting project's tooling lock and CI checkout.
4. Run the consumer's existing corpus, artifact checks and applicable rendered-behavior checks.
5. Keep adapters small and project-specific. Requirements, selected values, datasets and branding stay in the consuming repository.

Corrections to shared behavior follow this workflow, followed by an explicit tested pin update. The synthetic fixture demonstrates reuse without adopting another project's hardware selections.
