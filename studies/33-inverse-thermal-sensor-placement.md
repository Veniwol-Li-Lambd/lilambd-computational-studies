# Where and when to measure a cooling slab to identify two thermal parameters

## Research question

Can internal diffusivity and boundary convection be identified simultaneously from a cooling temperature record? How should a limited number of measurements be allocated between the centre and surface, and how does the observation horizon alter identifiability?

## Forward and inverse models

A homogeneous plane wall with half-thickness L=.005 m starts at 350 K and cools in a 295 K environment. With s=x/L, θ=(T−Ta)/(T0−Ta), Fo=αt/L², and Bi=hL/k, the forward equation is θFo=θss with symmetry θs(0)=0 and Robin boundary −θs(1)=Bi θ(1). A finite eigenseries uses roots λ tan λ=Bi with coefficients 4 sin λ/(2λ+sin2λ); a short-time semi-infinite Robin expression avoids truncation error. The inverse estimates log(α), log(Bi) using weighted least squares. The Jacobian singular values and inverse normal matrix provide local conditioning and covariance. Warnings identify rank deficiency, poor conditioning, bound proximity, large local uncertainty and excessive misfit. Both parameters are positive; a fitted value at a bound does not establish its physical value.

Synthetic observations are independently generated using 120-cell conservative one-dimensional half-slab finite volumes with exact-in-time eigendecomposition, so observations and inversion use different numerical approximations. The true diffusivity is 10⁻⁶ m²/s, Bi is .1, .7 or 3; temperature noise standard deviation .1 or .5 K. Centre-only, surface-only and paired layouts each record 16 evenly spaced times starting at .5 seconds, extending to 8 or 60 seconds. Five fixed random seeds per condition yield 180 fits.

## Results

At Bi=.7, noise .5 K, median absolute logarithmic errors over five seeds are:

| Layout | Horizon | α log error | Bi log error |
|---|---:|---:|---:|
| Centre | 8 s | .13457 | .44056 |
| Surface | 8 s | .19541 | .10715 |
| Pair | 8 s | .01217 | .00638 |
| Centre | 60 s | .04765 | .06822 |
| Surface | 60 s | .02873 | .02476 |
| Pair | 60 s | .02740 | .02406 |

The paired 8-second measurement directly covers the centre-to-surface thermal gradient, reducing the median errors in this configuration. The 60-second paired record did not improve every sampled error; the number of times is held constant, so longer recording reduces early-time sample density as well as adding later information. For the entire sweep all 180 optimisation calls reported convergence, but 43 had reliability warnings: centre 8 s: 20; centre 60 s: 6; surface 8 s: 16; surface 60 s: 1; paired: 0 across both horizons. The worst absolute log errors were 6.908 and 3.450. These illustrate severe non-identifiability despite a converged optimiser.

![Sensor-layout estimation errors](../figures/inverse-errors.png)

![Example cooling measurements and fitted curves](../figures/inverse-sensors.png)

## Independent checks

The analytical forward model was compared with the existing Solid finite-volume solver at three Bi values, giving a maximum 0.00899 K difference for 80 cells and the tested times/positions. The standalone reference reconstructs all 180 noisy fixtures and evaluates their reported fitted residuals; maximum chi-square discrepancy is 1.42×10⁻¹⁴. It also independently refits 28 warning-free seed-zero cases, with maximum log-parameter discrepancy 4.29×10⁻⁷. Of 175 cases with finite local standard deviations, 169 and 170 have the true α and Bi respectively within ±1.96 local log-standard deviations. These empirical counts are five-seed-per-condition synthetic results, not a calibrated confidence guarantee.

## Interpretation and limitations

Centre and surface temperatures respond differently to internal transport and boundary heat exchange. Measurement design can therefore be assessed through conditioning before estimating material values. The model assumes known geometry and known initial/ambient temperatures, constant properties, homogeneous material, correct boundary form and independent Gaussian noise. Estimating k and h separately requires additional information beyond α and Bi. Unknown sensor offsets, contact resistance, noise correlation and model discrepancy may change the conclusions.

[Data](../design-studies/inverse.json) · [Independent recalculation](../design-studies/verify.py). Sources: [plane wall analytical solution](https://www.mdpi.com/2227-9717/12/7/1411), [inverse heat-transfer coefficient estimation](https://www.mdpi.com/1996-1073/14/16/5073).

AI assisted computation and writing, independently verified; design and measurement fixtures are synthetic unless the cited external hydraulic experiment is explicitly identified.
