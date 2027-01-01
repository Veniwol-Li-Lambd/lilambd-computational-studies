# A dielectric mirror across angle, polarization and thickness variation
**Study 09 · Electromagnetics / optics · 2027-01-01**

Select the smallest candidate multilayer mirror that reflects at least 95% across 570–620 nm under 18 operating scenarios. The model uses a lossless quarter-wave stack at 600 nm with refractive indices 2.3 and 1.45, air incidence and substrate index 1.52. Angles are 0°, 15°, 30°, common thickness scaling is 0.99, 1.00, 1.01, and both s and p polarizations are considered.

![Reflectance and common wavelength intervals](../figures/09-dielectric-mirror.png)

## Method

A multilayer scattering calculation evaluates 201 wavelengths from 400 to 800 nm. Each sampled reflectance spectrum is interpolated linearly, and the common threshold intervals are intersected. A separate complex characteristic-matrix calculation verifies all 18,090 reflectance entries (5 candidates × 18 scenarios × 201 samples).

| Pairs | Nominal thickness (nm) | Common 95% band containing 600 nm | Meets request |
|---:|---:|---|---|
| 4 | 674.66 | – | No |
| 6 | 1011.99 | 537.79–634.08 | Yes |
| 8 | 1349.33 | 529.63–652.24 | Yes |
| 10 | 1686.66 | 527.64–657.14 | Yes |
| 12 | 2023.99 | 527.24–658.65 | Yes |

**Six pairs** are the smallest feasible candidate, with a common band of 537.79–634.08 nm. The maximum reflectance discrepancy with the matrix method is 4.26×10⁻¹⁴; the maximum lossless energy residual |R+T−1| is 1.39×10⁻¹⁴.

The study assumes nondispersive indices, lossless coherent planar films and common rather than independent layer thickness errors. The calculated band depends on the sampled piecewise-linear spectra. Fabrication qualification requires material and measurement data. See [multilayer optical calculation](https://arxiv.org/abs/1603.02720).

[Measurements and independent reference](../science/README.md). Synthetic data and AI-assisted implementation/writing; numerical results were checked independently.
