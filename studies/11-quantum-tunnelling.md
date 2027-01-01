# Time-dependent tunnelling versus stationary scattering
**Study 11 · Quantum mechanics / spectral numerics · 2027-01-01**

A Gaussian quantum wave packet encounters a rectangular barrier of height 2 and width 1, with ℏ=m=1. The initial centre is −40, position standard deviation 5, and central energy is 1, 2 or 3.2. The periodic domain length is 409.6; the time horizon is 45.

![Outgoing packet probability densities and transmission errors](../figures/11-quantum-tunnelling.png)

A fourth-order split-operator Fourier method propagates the wave through the potential. The exact stationary rectangular-barrier transmission is averaged over the packet's Gaussian momentum distribution. Independent adaptive quadrature checks that average. The coarse grid uses Δx=.1, Δt=.025; the fine grid uses Δx=.05, Δt=.0125.

| Central energy | Grid points | Right-side probability | Spectrum reference | Absolute difference |
|---:|---:|---:|---:|---:|
| 1.0 | 4096 | 0.21353360 | 0.21295784 | 5.758e-04 |
| 1.0 | 8192 | 0.21338463 | 0.21295784 | 4.268e-04 |
| 2.0 | 4096 | 0.49871530 | 0.50062898 | 1.914e-03 |
| 2.0 | 8192 | 0.50054533 | 0.50062898 | 8.366e-05 |
| 3.2 | 4096 | 0.78672208 | 0.79085704 | 4.135e-03 |
| 3.2 | 8192 | 0.78995636 | 0.79085704 | 9.007e-04 |

The fine-grid absolute difference is at most 9.01×10⁻⁴. Total probability differs from one by at most 3.47×10⁻¹². Across the six runs, the mass near a computational boundary is at most 8.91×10⁻⁴ and mass remaining in the barrier is at most 7.73×10⁻⁵. The asymptotic reference is distinct from the finite-time right-side probability; the reported boundary and barrier masses make finite-time and periodic-domain effects visible. A discontinuous potential can reduce the observed convergence order.

Reference: [Feit, Fleck and Steiger, spectral method for the time-dependent Schrödinger equation](https://doi.org/10.1016/0021-9991(82)90091-2).

[Measurements and independent reference](../science/README.md). Synthetic data and AI-assisted implementation/writing; numerical results were checked independently.
