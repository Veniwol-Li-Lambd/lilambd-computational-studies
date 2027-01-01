# How flow and grain size change a migrating sediment bed wave

## Research question

When a shallow, steady water flow passes over a small bed undulation, how do discharge, sediment size and smoothing affect the movement and distortion of that bed wave? The purpose is to separate transport onset, migration and numerical diffusion in a reduced morphodynamic model.

## Model

Let z be the periodic bed elevation, h = W−z the depth under a fixed flat water surface, q prescribed flow per unit width, and nM Manning roughness. For a wide channel the bed shear is ρg nM²q²/h^(7/3). The Shields number θ divides shear by (ρs−ρ)gd50. MPM-style transport is qb = 8√[(ρs/ρ−1)gd50³] max(θ−0.047,0)^(3/2). The Exner conservation law with bed smoothing is (1−p) zt + ∂qb/∂x = (1−p)νb zxx.

The bed changes the water depth, which changes the shear and the bedload. A conservative upwind face flux, centred diffusion and SSPRK2 integrate the equation on a periodic mesh. Linearising the flux about z=0 predicts the speed c = (dqb/dz)/(1−p). A sinusoidal mode of wave number k decays as exp(−νb k²t) and translates by ct.

Length 20 m, W=0.8 m, Manning 0.025, porosity 0.4, initial sinusoid amplitude 0.04 m. The 36 runs cover q=0.2/0.5/0.8 m²/s, grain size 0.8/1.5 mm, diffusion 0.0001/0.0004 m²/s, and 32/64/128 cells, recording 0, 1000, 3000, 6000 s.

## Results

| Discharge | Grain | Diffusion | Shift after 6000 s (m) | Amplitude (mm) |
|---:|---:|---:|---:|---:|
| .2 | .8 mm | 1e-4 | 0.000 | 37.697 |
| .5 | .8 mm | 1e-4 | 2.495 | 36.835 |
| .5 | 1.5 mm | 1e-4 | 2.133 | 36.950 |
| .8 | .8 mm | 1e-4 | 11.113 | 32.567 |
| .8 | .8 mm | 4e-4 | 11.107 | 27.744 |

All table values use 128 cells. At q=.2 the baseline Shields number for 0.8 mm is .03188, below the transport threshold .047. There is diffusion without migration. At q=.5 and .8 the Shields numbers are .19924 and .51005, and the predicted linear speeds are 0.413 and 1.843 mm/s. The observed mode shift is close to the prediction, but the profile distorts at high discharge. Increasing bed diffusion from 1e-4 to 4e-4 at q=.8 decreases the final amplitude by about 4.82 mm while changing the shift only 6.3 mm.

![Evolving bed profiles](../figures/sediment-wave.png)

![Migration and amplitude](../figures/sediment-design.png)

## Verification

Across all 36 cases the average-bed conservation residual stayed below 5.54×10⁻¹⁸ m and the maximum Froude number was below 0.386. In the small-amplitude comparison (0.1 mm, q=.5, d50=.8 mm, νb=1e-4, 6000 s), nonlinear-Exner versus linear Fourier RMS error fell from 4.89×10⁻⁶ m at 32 cells to 2.49×10⁻⁶ m at 64. The independently reused WENO transport solver had linear errors 1.23×10⁻⁸ and 3.16×10⁻⁹ m. Its purpose is to isolate linear numerical transport from the nonlinear morphodynamic feedback. At 40 mm initial amplitude and q=.8 the linear/nonlinear profile RMS mismatch is 7.80 mm, which includes nonlinearity rather than pure grid error.

## Use and scope

The model supports early sensitivity studies of assumed bedload laws, discretisation and the transport threshold. The water surface and discharge are prescribed; hydrodynamic momentum, unsteady free surfaces, suspended load, sediment sorting and boundary exchange are omitted. The periodic closed mass budget is an intentional idealisation. A site-specific engineering study requires calibration and coupling to measured hydraulics.

[Measurements](../frontier-studies/sediment.json) · [Independent verification](../frontier-studies/verify.py).

Sources: [USGS sediment transport report](https://pubs.usgs.gov/pp/0462a/report.pdf), [USGS SIR 2004-5178](https://pubs.usgs.gov/sir/2004/5178/pdf/sir2004_5178.pdf).

AI assisted simulation and independently checked numerical study. All inputs are synthetic.
