# 37 · Microchannel pressure discrepancy: spatial water viscosity and geometry sensitivity

## Research question

[Study 34](34-microchannel-3d-cht.md) reproduced the rectangular hydraulic reference but overpredicted the measured pressure of two of three Tuckerman–Pease devices. Can a spatially resolved viscosity law reduce the model-to-experiment gap, and how much uncertainty remains?

The original [1981 paper, Table I and fabrication section](https://doi.org/10.1109/EDL.1981.25367) ([author-supplied full text](https://www.researchgate.net/publication/3255240_High-performance_heat_sinking_for_VLSI)) reports approximately 400 µm silicon wafers, inlet water near 23 °C, etched end manifolds, and approximate heated area 1 cm². Channel widths/depths 56/320, 55/287 and 50/302 µm are retained. The nominal base thickness is revised from 150 µm to 400 µm minus etch depth (80, 113, 98 µm). Channel number 100 and length 10 mm remain estimates from pitch and area. The cover thickness 100 µm and conductivity 1.1 W/(m K) remain assumptions.

## Calculation

From the previous conjugate 3D heat solution at fixed flow, extract the fluid temperature field. Water viscosity follows the empirical correlation μ(T) = 2.414e-5 × 10^(247.8/(T−140)) Pa s, valid here over 273.15–373.15 K. [Correlation reference](https://eprints.staffs.ac.uk/222/1/engineering-fluid-mechanics%5B1%5D.pdf). The local developed-flow equation −∇·(μ∇u) = G uses no-slip walls and flux-continuous conductances. For each axial station, solve at unit gradient then scale to the prescribed flow; sum axial pressure drops. This is a one-way temperature-dependent momentum update. Density and other thermal properties remain fixed. The hydraulic refinement uses three subcells per thermal dimension, holding each thermal cell's temperature constant.

| Experiment | Measured kPa | Previous kPa | Bulk-viscosity kPa | Spatial-viscosity kPa |
|---:|---:|---:|---:|---:|
| 1 | 103.42 | 104.78 | 94.77 | 88.87 |
| 2 | 117.21 | 172.58 | 154.47 | 140.18 |
| 3 | 213.74 | 283.51 | 225.73 | 183.81 |

At the published maximum power levels, the spatial-viscosity model reduces maximum absolute discrepancy from 47.2% to 19.6%, and the mean absolute discrepancy from 27.1% to 15.9%. The bulk-viscosity model has a mean absolute discrepancy of 15.3% and maximum 31.8%. Thus the spatial model improves the worst case, while the simpler bulk approximation has slightly smaller mean error. The respective spatial errors are −14.1%, +19.6%, −14.0%; revised thermal resistances 0.10862, 0.09764 and 0.08150 K/W versus measured 0.110, 0.113 and 0.090 K/W.

![Pressure validation](../figures/37-pressure-validation.png)

## Uncertainty and inlet loss

The paper describes measurements up to maximum power, without a separately tabulated simultaneous power condition for each pressure reading. A five-level 0–100% heating sweep spans the measured pressure of experiments 1 and 3, while experiment 2 remains above its measurement. Adding positive inlet/minor loss coefficients K=0, 0.5, 1, 2 increases pressure and cannot explain the remaining overprediction of experiment 2. With the normalized temperature field held fixed, ±5 µm width sensitivity and an estimated geometry envelope (±3 µm width, 9–11 mm length, 90–110 channels) show strong dimensional dependence. Equivalent widths 53.13, 58.56 and 47.45 µm could match the measured pressure if all other variables were held constant. These are counterfactual inverse estimates, without evidence that the fabricated dimensions take these values.

![Pressure sensitivity](../figures/37-pressure-sensitivity.png)

## Independent verification

A separate incidence-matrix assembly independently recomputes all 192 axial sections of the three fine-grid cases and reproduces friction loss to 8.9e-16 relative. The small variable-viscosity fixture agrees within 1.3e-15. The published isothermal 50 × 50 µm, 40 mm channel benchmark predicts 506.36 mbar h/mL against recorded 507.8 and 513.6, within the reported uncertainty ([source](https://www.mdpi.com/2673-8244/6/4/90)). The first-to-last grid change in variable pressure is below about 1.1%. Local Reynolds numbers remain below 1400 in the fine cases.

The source's manifold pressure conditions, detailed channel dimensions, actual power at pressure measurement, and developing velocity/axial acceleration remain unresolved. The spatial temperature update is not a two-way coupled Navier–Stokes computation. No geometry or pressure coefficient was calibrated in the headline comparison. AI-assisted implementation and writing; numerical studies and independent checks were executed.

[Data and independent checker](../validation-studies/README.md).
