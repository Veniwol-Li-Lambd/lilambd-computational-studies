# Limited-angle reconstruction of a synthetic ellipse phantom
**Study 12 · Inverse problems / tomography · 2027-01-01**

This numerical fixture compares filtered backprojection (FBP), conjugate-gradient least squares (CGLS) and nonnegative total-variation (TV) reconstruction from finite-width detector bins. The test object contains four synthetic ellipses, with no medical or measured data. The output grid is 64×64, detector spacing is 2/64, and Gaussian noise has standard deviation 1% of the peak noiseless projection. The seed is 431.

![Full and limited angular reconstruction](../figures/12-synthetic-tomography.png)

Analytic ellipse chord integrals create finite-bin averages. Adaptive numerical quadrature independently checks 120 randomly selected bins per geometry, or 480 comparisons total. The maximum difference (pixel-scaled projection units) is 2.07×10⁻¹³ and the mass residual is zero in each case. Reconstruction uses the pixel projector, so projection discretization itself contributes to the inverse error.

| Angle count | Nominal span (degrees) | FBP relative L2 | CGLS relative L2 | TV relative L2 |
|---:|---:|---:|---:|---:|
| 18 | 180 | 0.2260 | 0.2345 | 0.0724 |
| 36 | 180 | 0.1327 | 0.2364 | 0.0726 |
| 36 | 120 | 0.3960 | 0.2833 | 0.1438 |
| 72 | 180 | 0.0901 | 0.2338 | 0.0664 |

TV with fixed μ=.4 and 160 iterations obtains the smallest image error among these configurations; CGLS uses 30 iterations. The 36-view limited-angle result has about twice the TV error of the full-angle one. A smaller projection residual may coexist with a larger image error. The displayed images use the same colour range; residuals, minimum values and full image arrays are in the results JSON.

The study uses one synthetic phantom, one noise level and fixed regularization. It does not establish performance for other phantoms or real imaging. Reference: [Kak and Slaney, Principles of Computerized Tomographic Imaging](https://engineering.purdue.edu/~malcolm/pct/).

[Measurements and independent reference](../science/README.md). Synthetic data and AI-assisted implementation/writing; numerical results were checked independently.
