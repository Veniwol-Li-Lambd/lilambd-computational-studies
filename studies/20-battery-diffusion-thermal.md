# Intercalation particle diffusion with electrothermal feedback

![Temperature and concentration under a pulsed current](../figures/20-electrochemical-thermal.png)

A synthetic spherical half-cell particle of radius 5 µm is driven with piecewise-constant current density. Its radial concentration is advanced conservatively with an existing spherical finite-volume solver. Symmetric Butler–Volmer kinetic loss and area-specific resistance heat a lumped thermal state; Arrhenius diffusivity and exchange current are updated at the midpoint temperature. A separately assembled radial flux operator with continuous BDF time integration provides a reference.

| Pulsed fixture cooling conductance | Peak temperature (K) | Minimum surface concentration (mol/m³) |
|---|---:|---:|
| 0.015 W/K | 301.06 | 15969.52 |
| 0.08 W/K | 300.21 | 15932.84 |
| 0.25 W/K | 299.73 | 15883.56 |

Stronger cooling lowers temperature and also reduces the temperature-dependent diffusivity, increasing surface concentration polarization under the specified imposed current. The experiment compares 27 cases (three current schedules, three cooling conductances, and three time steps). Maximum temperature difference from the BDF reference is 6.93 × 10⁻⁶ K; maximum surface concentration difference is 2.44 mol/m³. Every case checks total intercalant inventory.

**Assumptions:** ideal synthetic OCV, single particle, imposed current, ideal thermal lump and irreversible heat only. No full-cell, electrolyte transport, degradation, reversible heat, or thermal-safety prediction.

**Reference:** [PyBaMM lumped thermal model and heat sources](https://docs.pybamm.org/en/v25.8.0/source/examples/notebooks/models/thermal-models.html). [Data and independent verification](../coupled-design/). AI assisted implementation and writing; calculations were executed and independently checked.
