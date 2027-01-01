# Joule heating, local resistance, and current-drive instability
**Study 15 · Electrothermal simulation · 2027-01-01**

An 80 mm resistive rod with cross section 10⁻⁴ m², initial resistance 20 Ω, conductivity 15 W/(m K), positive resistance coefficient 0.004/K and two convective ends (h=1,000 W/(m² K), ambient 300 K) is driven at 2, 5 and 8 V. A second configuration places three times the nominal local resistance per length in the middle quarter while holding total cold resistance constant.

![Rod temperature and ideal current-driven instability](../figures/15-electrothermal-feedback.png)

A DC circuit solver determines Joule power in each cell; a heat-conduction solver returns local temperatures and updates resistance. The coupled iteration is checked by independently assembling a conductance matrix and directly solving its nonlinear thermal residual. A separate ideal lumped current-driven model is compared to numerical time integration.

| Resistance distribution | Voltage (V) | Current (A) | Electrical power (W) | Peak temperature (K) |
|---|---:|---:|---:|---:|
| uniform | 2 | 0.099255 | 0.198509 | 302.317 |
| uniform | 5 | 0.239165 | 1.195825 | 313.992 |
| uniform | 8 | 0.360512 | 2.884097 | 333.872 |
| local_resistance | 2 | 0.099125 | 0.198251 | 302.645 |
| local_resistance | 5 | 0.237428 | 1.187141 | 315.881 |
| local_resistance | 8 | 0.354912 | 2.839298 | 338.139 |

Twelve distributed simulations (8 and 32 cells) agree with an independent nonlinear solve within 5.04×10⁻¹¹ K. Heat balance residual is at most 5.48×10⁻¹² W. At 8 V, the localized-resistance fixture reaches 338.139 K, versus 333.872 K for uniform resistance, although its total power is lower.

For the separate lumped current-driven fixture, G=0.04 W/K, R₀=20 Ω, α=0.004/K, heat capacity=3 J/K. Its critical current sqrt(G/(R₀α))=0.707107 A. The ideal model is stable at 0.5 A and lacks a finite stable equilibrium at or above the threshold. Three transient curves agree with independent integration within 3.41×10⁻⁹ K.

These are synthetic constant-property DC models. The large idealized transient temperature rises illustrate the equation's instability regime; real resistance, conduction, cooling and phase changes can depart substantially from this model.

[Measurements and independent formula checks](../multiphysics/README.md). AI-assisted implementation and writing; all inputs synthetic, results independently verified.
