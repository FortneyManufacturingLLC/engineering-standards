# Synthetic family and coverage consumer

This invented example has four channels and a synthetic current-target gap. Its requirement, values, catalog observations and evidence state demonstrate shared tooling. Hardware qualification remains pending.

```bash
python scripts/demo_family.py --output /path/to/empty-directory
```

The command creates a consumer and two local Git catalogs in the empty output directory, locks their committed data and runs family/coverage generation and check through the public CLIs. Python and Git are required. Open `consumer/docs/study/demo-coverage.html` for the interactive report.

The fixture files can be adapted for another consumer. Replace requirement identities, model subject, selected values, catalog sources and complete resource allocations before evaluating real hardware. The regression suite covers evidence drift, dependencies, optional requirements, parameter contracts, resource groups, source locks and numeric comparisons.
