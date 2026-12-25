# ADR-006 - CAD in code: build123d default and shared CAD tooling

*(Status: Accepted)*

**Authors:** Jon Fortney
**Created:** 2026-12-25
**Last Updated:** 2026-12-25
**Related:** [fortney-cad](https://github.com/FortneyManufacturingLLC/fortney-cad), [hardware-viewer](https://github.com/FortneyManufacturingLLC/hardware-viewer)

## 1) Context

Fortney Manufacturing LLC product CAD is growing across the FortneyManufacturingLLC and
Viterbo HawkWorks repositories. `build123d` (Python on the OCP/OpenCascade kernel) is already
used for Fortney mechanical generators (CM5 AIO V1, CRSF/ELRS Receiver Bay), CadQuery on the
same kernel appears in `payload-standard`, and Fusion 360 hosts configuration-table product
lines and the release inspection add-in. Generic CAD helpers have been copied between product
repositories (`step_builder.py` in CRSF was adapted from CM5), and the existing reusable
workflow pattern (`engineering-standards`, `hardware-viewer`) shows that shared tooling works
when it lives in its own repository and is consumed at a ref.

The org wants one default for new product CAD and a clear boundary between product
repositories and shared tooling, so product repositories stay small, reviewable and reusable.

## 2) Decision

- **`build123d` is the default for new Fortney/Viterbo product CAD** — parametric parts,
  plates, brackets, enclosures, jigs, panel cutouts and PCB-adjacent mechanicals — modeled in
  Python, in millimetres, versioned in git.
- **Fusion 360 remains allowed** for freeform/organic surfacing, early industrial design,
  moving multi-part assemblies where mates and exploded views drive the work, and 2D drawing
  production. Existing Fusion configuration-table products keep their current release path.
  When a Fusion design becomes a settled catalog product, the shipping geometry gets a
  build123d source of truth that emits the release artefacts.
- **Existing CadQuery and Fusion repositories migrate opportunistically**, not by mandate;
  new work uses build123d.
- **Shared CAD code lives in `FortneyManufacturingLLC/fortney-cad`** (GPL-3.0-only; docs
  CC-BY-SA-4.0): the coloured-XCAF `StepBuilder`, deterministic STEP export, shape metrics,
  the product scaffold (`fortney-cad-new`) and the reusable CAD CI workflow (`cad-ci.yml`).
  Product repositories consume it at a pinned tag and never copy shared helpers.
- **Product repositories carry only the product**: parameters, geometry source, geometry
  tests, committed exports, product docs/licenses and a small CI caller. Anything that would
  be useful to a second product goes upstream to a shared repository (viewer tooling in
  `hardware-viewer`, standards/flows in `engineering-standards`, CAD tooling in
  `fortney-cad`).
- **Reusable workflows are called from the shared repository that owns the tooling**, pinned
  to a tag for stable consumption
  (`FortneyManufacturingLLC/fortney-cad/.github/workflows/cad-ci.yml@<tag>`), matching the
  existing `engineering-standards` and `hardware-viewer` pattern. `main` is development;
  tracking `main` is limited to pilots.
- **Traceable exports**: product repositories commit generated exports (STEP/STL/metrics);
  CI regenerates them and fails when committed bytes drift. STEP files use
  `fortney_cad.export_step` so timestamps are normalised and output is byte-reproducible.
  `build123d`/OCP versions are pinned by `fortney-cad`, not per product.
- **Licensing follows org policy**: product hardware/CAD and geometry source
  CERN-OHL-S-2.0; Python tooling GPL-3.0-only; documentation CC-BY-SA-4.0; tools and
  third-party dependencies are not bundled or relicensed.

## 3) Consequences

- New products start from `fortney-cad-new` with tests, exports, CI and the license layout in
  place; shared fixes reach every consumer by bumping a pinned tag.
- Product diffs stay small and reviewable; drifted exports and geometry regressions fail in
  CI instead of being discovered on the bench.
- `build123d` is not suited to sculpted/organic surfacing or full associative 2D drawings;
  those stay in Fusion or another authoring tool, with settled geometry scripted for release.
- The toolkit is a dependency: a breaking `fortney-cad` change means every consumer
  re-validates geometry, so changes are versioned and released deliberately.
- OCCT fillet/boolean failures surface as code and test failures; keep fillets late/small
  and cover them with tests.
- The Fusion release-packet schema/validator remains in `fortney-fusion-tools`; extracting a
  producer-agnostic schema package for build123d-produced products is a follow-up, not part
  of this decision.

## 4) Alternatives considered

- **Stay GUI-first Fusion** — rejected for parametric/catalog product work: manual edits,
  opaque diffs, per-line configuration tables and no CI geometry checks. Kept for the
  authoring cases listed above.
- **Standardise on CadQuery** — rejected as the default because `build123d` is the current
  Python API on the same OCP kernel and is already proven in Fortney repositories; existing
  CadQuery repositories do not need rewriting.
- **Keep helpers copied in each product repository** — rejected: already caused
  `step_builder.py` duplication and drift risk.
- **One monorepo for all products and tooling** — rejected: mixes product custody, licenses
  and release cadence, and works against reusable repositories and workflows.

## Change Log

| Date | Summary | Author | PR / Issue |
|---|---|---|---|
| 2026-12-25 | Accepted: build123d default for new product CAD, shared tooling in `fortney-cad`, pinned reusable CAD CI, product-repository boundary. | Jon Fortney | |
