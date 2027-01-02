# 36 · Identifying a cantilever root spring from measured vibration

## Research question

When a nominal cantilever is slightly softer than an ideal clamp, can a single vibration measurement identify an effective rotational support and predict higher modes? This study uses the published measured 6061-T6 aluminum beam in [UC San Diego thesis, Tables 2.2–2.3](https://escholarship.org/content/qt7bb2b1f1/qt7bb2b1f1.pdf). The input values are L = 0.381 m, rectangular width 0.050 m, thickness 0.00224 m, E = 70.3 GPa, density 2710 kg/m³. Measured frequencies were 12.6, 79.1 and 221 Hz.

## Inverse model

The Euler–Bernoulli beam uses cubic Hermite displacement and rotation, consistent mass and a root rotational spring while the root translation remains fixed. The spring stiffness Kθ is identified using only the first measured frequency and a scalar logarithmic root solve. The higher modes remain held out. An independent continuum characteristic equation and an exponential state-transfer matrix provide reference frequencies.

| Mode | Measured Hz | Ideal clamp Hz | Identified spring Hz | Identified error |
|---:|---:|---:|---:|---:|
| 1 (fit) | 12.6 | 12.69613 | 12.60000 | 0.000% |
| 2 (test) | 79.1 | 79.56531 | 78.97057 | −0.164% |
| 3 (test) | 221 | 222.78566 | 221.13946 | +0.063% |

The inferred effective root stiffness is 2257.64 N m/rad (dimensionless KL/EI = 261.27). The ideal clamp already approximates the experiment well; the identified support reduces the two higher-mode absolute errors. The inferred stiffness depends on the chosen material, inertia, dimensions and idealized boundary; a single frequency cannot establish the physical root stiffness uniquely.

![Modal comparison](../figures/36-beam-modes.png)

## Mesh convergence and dynamic response

The maximum frequency error against the continuum solution decreased from 0.764% at four elements to 0.000247% at 32 elements and 0.0000155% at 64. A separate 20-case sensitivity study varies dimensionless spring stiffness and tip mass ratios 0–0.1; these are synthetic design conditions. The existing Rayleigh-damped modal superposition component is coupled to the finite-element modes and compared with a direct complex dynamic stiffness solve over 561 frequencies. The maximum relative difference is 8.8e-10 for the identified support. The illustrative coefficients α = 0.8 s⁻¹ and β = 1e-5 s are not experimentally identified. Static tip compliance is 0.005664 m/N.

![Convergence and response](../figures/36-beam-response.png)

## Independent verification and limits

The independent continuum transfer determinant reproduces all three reference frequencies within 7.8e-14 relative. Static compliance is checked against L³/(3EI) + L²/Kθ and mesh convergence against the Hermite method's expected order. Approximations include small deflection, uniform elastic material, slender beam theory, lumped support rotation and no shear deformation. Only the three measured frequencies are compared; neither the experimental damping nor forced response was measured in this demonstration.

[Numeric results and independent checker](../highfidelity-studies/README.md). AI assisted the implementation and writing; all numerical calculations and checks were executed locally.
