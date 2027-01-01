# Advanced numerical studies 04–07

The files in this directory publish synthetic experiment inputs, numerical outputs and independently computed mathematical checks.

Run from the repository root with Python 3.13, NumPy 2.5.3 and SciPy 1.18.1 (versions measured in the experiment environment).

```sh
python advanced/verify_results.py
```

The independent reference checks the exact Riemann cell averages, rational geometry event intervals, CTMC distributions from matrix exponentials, and Fourier cell integrals against the measured output. [results.json](results.json) contains every published wave profile, event count, probability curve and finest-grid scalar field. The runtime measurements exclude explicitly reported initial JIT warm-up; the published independent reference checks do not benchmark the internal solver.

- [Kinematic traffic waves](../studies/04-traffic-conservation-waves.md)
- [Moving-target visibility](../studies/05-moving-target-visibility.md)
- [Repair fleet first-passage risk](../studies/06-repair-first-passage-risk.md)
- [Advection–diffusion convergence](../studies/07-advection-diffusion-convergence.md)
