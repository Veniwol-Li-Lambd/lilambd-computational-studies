# Optical absorption and temperature feedback in a thin film
**Study 17 · Electromagnetic / thermal simulation · 2027-01-01**

Two coherent films (140 and 120 nm) on a substrate with index 1.52 have indices 2.2+0.12i and 1.45. The first layer has a synthetic thermo-optic coefficient 0.0015/K; both expand at 10⁻⁵/K. Normal incidence at 500, 600 and 700 nm is tested from 0 to 5,000 W/m². The film is treated as a spatially isothermal node at ambient 300 K, h=12 W/(m² K), emissivity 0.8 and radiative environment 290 K.

![Equilibrium temperatures and optical feedback](../figures/17-optothermal-absorption.png)

A multilayer scattering calculation evaluates absorption at each candidate temperature. A scalar heat balance combines convection and gray-body radiation with the optical heat input. Independently formed complex characteristic matrices and a direct root solve check the coupled equilibrium. A frozen-optics case uses the optical absorption at ambient temperature as a baseline.

| Wavelength (nm), 5000 W/m² | Absorption fraction | Coupled T (K) | Frozen T (K) | ΔT (K) |
|---:|---:|---:|---:|---:|
| 500 | 0.291390 | 374.105 | 378.156 | -4.052 |
| 600 | 0.298968 | 375.862 | 375.835 | +0.027 |
| 700 | 0.255843 | 365.715 | 363.410 | +2.306 |

Across 12 cases the independent equilibrium differs by at most 4.27×10⁻¹² K; independently computed R/T/A differ by at most 2.86×10⁻¹⁵. The largest heat-flux residual is 5.43×10⁻¹¹ W/m². At 5,000 W/m², optical feedback decreases the equilibrium temperature by 4.052 K at 500 nm and increases it by 2.306 K at 700 nm.

The constant emissivity and heat-transfer coefficient, normal coherent incidence, and uniform film temperature are model assumptions. The solver checks the sampled heat-balance curve for monotonicity; it does not certify unobserved multiple equilibria. Actual optical properties and thermal contact require measurement.

Reference: [Byrnes, Multilayer optical calculations](https://arxiv.org/abs/1603.02720).

[Measurements and independent formula checks](../multiphysics/README.md). AI-assisted implementation and writing; all inputs synthetic, results independently verified.
