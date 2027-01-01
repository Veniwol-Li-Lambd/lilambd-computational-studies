# Heat conduction and thermal bending of a two-material beam
**Study 13 · Thermoelasticity · 2027-01-01**

A doubly layered 100 mm long, 20 mm wide beam has thicknesses 1 and 1.5 mm. The synthetic elastic moduli are 70 and 190 GPa, expansion coefficients 23 and 12 µm/(m K), and conductivities 167 and 16 W/(m K). The initial/reference temperature is 300 K. A through-thickness finite-volume heat field drives section-level thermoelastic equilibrium.

![Thermal profiles and step refinement](../figures/13-thermoelastic-laminate.png)

The section solver integrates axial stiffness, coupling stiffness, bending stiffness and thermal resultants; the free axial strain and curvature follow a two-variable equilibrium. Three steady boundary-temperature cases are evaluated at 4, 16 and 64 cells per layer. A step-heating transient at t=0.15 s uses four requested time steps. Independent Gaussian section integration and a separately assembled thermal conductance matrix with matrix exponentiation supply reference values.

| Boundary case | Left/right (K) | Curvature (1/m) | Small-deflection tip estimate (mm) |
|---|---:|---:|---:|
| uniform | 340/340 | -0.210149 | -1.051 |
| gradient | 300/380 | 0.439531 | 2.198 |
| reverse | 380/300 | -0.859829 | -4.299 |

Nine steady runs agree with the independent thermal matrix within 1.36×10⁻¹¹ K and curvature within 7.74×10⁻¹⁴ 1/m. Steady net boundary heat flux is within 1.65×10⁻⁶ W/m². At t=0.15 s the maximum temperature discrepancy against the exact semidiscrete transient decreases from 3.135 K to 0.437 K as the requested step changes from 0.04 s to 0.005 s; curvature error decreases from 8.69×10⁻³ to 1.03×10⁻³ 1/m.

The sign of thermal bending reverses when the temperature gradient reverses. Uniform heating can also bend a mismatched laminate. This one-way thermal-to-structural model assumes perfect bonding, small deflection, linear elasticity and constant properties. Temperature is piecewise constant for section stress. It does not include delamination or stress-dependent heat transfer.

Reference: [Timoshenko, Analysis of Bi-Metal Thermostats](https://www.wip.osapublishing.org/josa/abstract.cfm?uri=josa-11-3-233).

[Measurements and independent formula checks](../multiphysics/README.md). AI-assisted implementation and writing; all inputs synthetic, results independently verified.
