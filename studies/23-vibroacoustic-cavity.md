# Does adding cavity loss suppress a panel's largest coupled acoustic resonance?

## Research question

For a vibrating panel backed by a closed air space, the air pressure exerts a return force on the panel. A design based only on an uncoupled mechanical resonance can miss a dominant peak elsewhere in the frequency band. This experiment changes cavity depth and attenuation while keeping the drive and specified mechanical modes fixed.

![Coupled resonance and pressure along the cavity](../figures/23-acoustic-cavity.png)

## Model

Three synthetic modes are specified at 190, 310 and 520 Hz, with modal masses 0.08, 0.05 and 0.035 kg, damping ratios 0.012, 0.018 and 0.025, and effective pressure areas 0.025, 0.012 and 0.005 m². Peak generalized forces are 1, 0.3i and 0.15 N. The duct area is 0.04 m², density 1.2 kg/m³ and wave speed 343 m/s. The plane-wave duct terminates in a rigid wall.

Use the exp(iωt) convention and complex propagation factor γ=α+iω/c. For volume velocity U and pressure p at the panel, the acoustic impedance is

Z = ρc coth(γL) / A_duct.

The modal mechanical relation is Dq = F − a p, and U = iω aᵀq. Combining these equations gives p = iω Z aᵀHF / (1+iω Z aᵀHa), where H=D⁻¹ is the existing mechanical modal receptance. The acoustic field at coordinate x follows the rigid-end hyperbolic cosine solution. Positive attenuation makes the input impedance passive. The independent verification solves the full coupled matrix and checks average power balance.

Depths 0.30, 0.50 and 0.75 m, attenuation 0.03, 0.15 and 0.40 Np/m, and three frequency grids of 201/401/801 points over 100–600 Hz give 27 cases.

## Results

| Depth (m) | α (Np/m) | Maximum pressure amplitude (Pa) | Frequency (Hz) |
|---:|---:|---:|---:|
| 0.30 | 0.03 | 112.419 | 580.00 |
| 0.30 | 0.15 | 52.798 | 193.75 |
| 0.30 | 0.40 | 43.853 | 193.13 |
| 0.50 | 0.03 | 95.386 | 354.38 |
| 0.50 | 0.15 | 26.942 | 353.75 |
| 0.50 | 0.40 | 18.256 | 189.38 |
| 0.75 | 0.03 | 179.915 | 237.50 |
| 0.75 | 0.15 | 79.997 | 181.88 |
| 0.75 | 0.40 | 47.875 | 183.13 |

At 0.50 m depth increasing attenuation from 0.03 to 0.40 reduces the maximum sampled pressure amplitude by about 80.9%. The dominant peak switches from approximately 354 Hz to 189 Hz. At the same attenuation of 0.15, the 0.50 m cavity has a 26.94 Pa band maximum compared with 52.80 and 80.00 Pa at 0.30 and 0.75 m. The pressure-distribution diagram also shows that pressure at different locations in the cavity is not represented by the piston value alone.

![Sensitivity of peak pressure and frequency](../figures/23-acoustic-sensitivity.png)

## Numerical verification and grid resolution

The reduced feedback solution and separate complex block solve agree within 3.46×10⁻¹² Pa in the full study. The public independent reimplementation gives a maximum pressure-amplitude difference of 1.74×10⁻¹² Pa and average power-balance residual within 1.25×10⁻¹⁶ W. The pressure field at x=0 agrees with the coupled piston pressure.

Frequency resolution remains a separate issue. The largest difference between the 201- and 801-point sampled maxima is 4.486 Pa at 0.50 m and α=0.03. The intermediate 401-point grid differs from the 801-point grid by 2.640 Pa there. A dense or adaptive frequency scan is therefore important for estimating the maximum of a narrow resonance.

## Scope

The quoted pressures are synthetic internal peak amplitudes, not measured sound levels outside a real structure. The model assumes linear vibration, known modes, uniform plane-wave acoustics, rigid termination and constant phenomenological attenuation. No transverse modes, external radiation, flow noise, or occupational-noise assessment is included.

Public data: [acoustic.json](../deep-studies/acoustic.json). Reproduce: `python deep-studies/verify.py acoustic`.

References: [UNSW introduction to acoustic impedance](https://www.phys.unsw.edu.au/~jw/z.html), [modal panel–enclosure coupling](https://onlinelibrary.wiley.com/doi/10.1155/2014/872963). AI assisted implementation and writing, with actual calculations and independent verification.
