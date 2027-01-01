# 07 · Fourier verification of two-dimensional advection–diffusion

**Question.** How much numerical diffusion remains when three spatial schemes transport a smooth periodic scalar field?

The fictional square domain is 1 m × 1 m, periodic in both coordinates, with constant velocity (0.55, 0.31) m/s and diffusivity 0.001 m²/s. The initial field contains two Fourier modes. We evolve it to 0.5 s, using grids of 24², 48² and 96² cells and the same conservative finite-volume integration structure with first-order upwind, Koren-limited and WENO-Z face reconstructions.

![Analytic and numerical fields, residual and refinement error](../figures/07-advection-diffusion.png)

## Analytical solution

For wavevector k and velocity u, an initial mode A cos(k·x+φ) evolves as A exp(−D|k|²t) cos(k·(x−ut)+φ). The reference integrates the complex exponential exactly over every cell rather than sampling the centre, so cell averaging is included. A periodic domain eliminates flux through the outer boundary in the global mass balance. For the PDE context, see [NYU Computational Fluid Dynamics, advection–diffusion equations](https://math.nyu.edu/inmemoriam/donev/Teaching/CFD/Assignments/Homework-AdvDiff.pdf).

| Method | RMS 24² | RMS 48² | RMS 96² | Observed orders |
|---|---:|---:|---:|---:|
| upwind | 0.0856186 | 0.050712 | 0.0278099 | 0.76, 0.87 |
| koren | 0.0138949 | 0.00419857 | 0.00103525 | 1.73, 2.02 |
| weno | 0.00126687 | 0.000105109 | 1.26998e-05 | 3.59, 3.05 |

At 96² cells, WENO-Z RMS error is 2,190 times smaller than first-order upwind in this smooth test. The observed error slopes differ from formal spatial orders because the time integration, diffusion discretization, nonlinear reconstruction and resolution all contribute. All sampled methods exhibit decreasing RMS error over these three meshes.

## Verification

The independent Fourier integrals matched 27,648 fine-grid reference values to a maximum absolute difference of 1.044e-14. The greatest mean-concentration conservation residual was 9.104e-15. The full nine-run study (three methods × three grids) completed in a median of 0.663 s over three repeated sets, after initial JIT warm-up of 10.861 s. Additional scalar-variance extrapolation and grid-error estimates are recorded in [results.json](../advanced/results.json).

## Scope

The test uses a smooth, periodic scalar with constant prescribed velocity. It does not solve a coupled Navier–Stokes flow, turbulence, combustion, chemical reactions or real-world boundary conditions. The reported accuracy ratios apply to the stated manufactured solution, grids and time interval.
