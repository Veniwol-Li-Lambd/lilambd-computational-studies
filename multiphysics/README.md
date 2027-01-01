# Multiphysics computational experiments · studies 13–17

This release contains synthetic measurements from five integrated numerical studies. All data and formula references are recorded in the JSON. Individual elapsed times are measured on one machine, with package versions in the results.

```sh
python multiphysics/verify_results.py
```

The independent code separately assembles heat-transfer matrices, integrates mechanical sections, checks pipe flow and two-stream ODEs, solves nonlinear electrical-thermal balances, verifies reaction equilibrium and trajectories, and computes complex optical characteristic matrices. It reproduces the published reference comparisons. The full integrated solvers reside in the private computation library; this release includes independent reference code and complete measured arrays for each fixture.

- [Results JSON](results.json)
- [Reference implementations](reference.py)
- [Verification entry point](verify_results.py)

AI-assisted implementation and writing, with independent numerical verification. No real equipment or measurement data are used.

