# From pipe pressure head to heat exchanger duty
**Study 14 · Fluid / heat transfer · 2027-01-01**

Each stream is supplied by two serial 2 m pipe segments (12 mm internal diameter), with imposed head differences 0.004 or 0.008 m. Density is 1,000 kg/m³, kinematic viscosity is 10⁻⁶ m²/s and heat capacity is 4,180 J/(kg K). The hot and cold inlets are 360 and 300 K. Three capacity ratios and UA values of 20 or 30 W/K are tested in both flow arrangements, with 16, 64 and 256 exchange cells.

![Flow-arrangement profiles and grid refinement](../figures/14-hydraulic-heat-exchange.png)

The pipe network yields the stream heat capacity rates. A sparse finite-volume two-stream energy balance then gives hot and cold temperature profiles. An independent Poiseuille formula checks hydraulic flow (Reynolds numbers 529.56 and 1059.12), and a matrix exponential of the continuous two-temperature ODE checks effectiveness-NTU and grid calculations.

| Capacity scenario | Arrangement | Continuous heat duty (W) | 256 cells (W) | Absolute difference (W) |
|---|---|---:|---:|---:|
| balanced | counterflow | 612.661 | 611.492 | 1.169 |
| balanced | parallel | 533.867 | 533.207 | 0.660 |
| cold_high | counterflow | 848.570 | 846.959 | 1.612 |
| cold_high | parallel | 737.965 | 737.088 | 0.876 |
| hot_high | counterflow | 848.570 | 846.959 | 1.612 |
| hot_high | parallel | 737.965 | 737.088 | 0.876 |

All 18 runs conserve heat between streams within 1.68×10⁻¹⁰ W. Effectiveness-NTU agrees with the continuous matrix calculation within 7.96×10⁻¹³ W. Heat-rate error decreases for all six scenarios, and the largest 256-cell error is 1.612 W (0.190% in that case). For equal capacity rates the continuous duty is 612.661 W in counterflow and 533.867 W in parallel flow.

The coupling uses steady prescribed pressure heads and temperature-independent fluid properties. No axial conduction, heat loss to the surroundings, phase change, fouling or pressure drop inside the exchange element is assumed.

[Measurements and independent formula checks](../multiphysics/README.md). AI-assisted implementation and writing; all inputs synthetic, results independently verified.
