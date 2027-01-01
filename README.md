# Lilambd Computational Studies

Small, reproducible studies in scientific computing, operations research and verification. Each study states its problem, numerical model, input assumptions, measured result and independent reference. All examples in this portfolio use **synthetic data**.

| Study | Measured outcome | Reference |
|---|---|---|
| [01 · Full-day staffing and traffic capacity](studies/01-staffing-and-traffic.md) | 8 plans × 4 demand cases; 192 exact numerical comparisons; least-cost feasible plan at 2,926 units | Independent dispatch and exact rational fluid arithmetic |
| [02 · Occlusion-aware sensor placement](studies/02-sensor-placement.md) | 48 centres, 12 candidates, 8 selected; minimum cost 6,620 units; nine global operating/failure cases | Exhaustive 4,096 subsets; 576 geometry comparisons |
| [03 · Database migration and recovery](studies/03-migration-and-recovery.md) | 30,000 rows migrated and recovered, zero round-trip differences; seeded defects detected | SQLite bag/key comparison and round-trip |

First series: 2027-01-01.

## Reproduce

```sh
python reference.py
python verify_results.py
```

The independent reference uses Python 3.13 and its standard library. The figures and results were generated from the experiments. The integrated measurements were obtained on Windows using Python 3.13; medians are from three repeated local runs. Timing measurements include the listed computational work and are not cross-machine performance guarantees.

- [Machine-readable benchmark measurements](benchmark_results.json)
- [Detailed capacity comparison](queue_comparison.csv)
- [Standalone fixture and reference implementation](reference.py)
- [Independent result-checking entry point](verify_results.py)

The internal system implementation was created with AI assistance and tested independently against arithmetic, exhaustive enumeration and SQLite. These studies are demonstrative work, with the assumptions and limitations documented in each article.
