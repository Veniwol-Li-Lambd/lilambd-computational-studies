# Dam-break waves on dry and wet beds
**Study 08 · Fluid mechanics · 2027-01-01**

A frictionless, flat 20 m channel with a sudden step in water depth provides a benchmark for inundation solvers. Initial velocity is zero; left depth is 1 m and right depth is 0, 0.1 or 0.25 m. Gravity is 9.81 m/s². All wave fronts remain inside the domain at t = 1.2 s.

![Depth profiles and convergence](../figures/08-dam-break.png)

## Method

A shallow-water finite-volume solver evolves cell averages. Ritter's dry-bed rarefaction and Stoker's wet-bed rarefaction/shock solution supply exact cell averages. An independent reference obtains wet-bed intermediate depth by Brent root finding and integrates depth and discharge with adaptive quadrature, splitting cells at wave locations. Each case is refined from 80 to 640 cells.

## Measured results

Depth L1 is the sum of absolute depth differences times cell width (m²). Discharge L1 is in m³/s.

| Downstream depth (m) | 80 cells | 160 | 320 | 640 | Discharge L1, 640 |
|---:|---:|---:|---:|---:|---:|
| 0.00 | 0.071062 | 0.034099 | 0.016772 | 0.008308 | 0.023084 |
| 0.10 | 0.074225 | 0.034348 | 0.014920 | 0.008690 | 0.015118 |
| 0.25 | 0.070491 | 0.031533 | 0.013310 | 0.008677 | 0.019935 |

Across 12 runs, volume residual is at most 1.78×10⁻¹⁵ m². The independent reference and analytical cell averages agree within 6.20×10⁻¹³ in their respective units. All integrated depth errors decrease with refinement. Observed adjacent-grid orders range from 0.617 to 1.245, including shock-position effects.

## Scope

This idealized benchmark omits friction, bed slope, vertical accelerations and real topography. It establishes measured numerical behavior for these fixtures. The [SWASHES analytical benchmark collection](https://arxiv.org/abs/1110.0288) describes related exact shallow-water solutions.

[Measurements and independent reference](../science/README.md). Synthetic data and AI-assisted implementation/writing; numerical results were checked independently.
