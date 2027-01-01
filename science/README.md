# Multidisciplinary scientific computation (studies 08–12)

This release records synthetic experiments conducted on January 1, 2027. The results file contains numerical field arrays, input parameters, errors, conservation diagnostics, and individual elapsed times. Quantum density profiles are sampled for display; integrated probabilities were calculated from the full simulation grids.

Verify the reference computations locally with Python 3.13, NumPy and SciPy (versions recorded in the dataset):

```sh
python science/verify_results.py
```

The checks independently integrate dam-break cell means, calculate transfer matrices, solve cantilever characteristic equations and complex modal sums, integrate stationary barrier transmission, and numerically integrate selected finite-width ellipse projections. They also recompute image and field error metrics from recorded arrays. These checks verify the published results and references. The original integrated solvers are maintained in a separate internal library, and this release does not contain their full implementation.

- [Measured results (JSON)](results.json)
- [Independent formulas](reference.py)
- [Verification entry point](verify_results.py)

All examples use synthetic data. AI-assisted implementation and writing, with independent numerical verification. Each study describes the model limitations.

