# How liquid-film resistance limits oxygen penetration into an aggregate

## Research question

How does an external liquid film change oxygen concentration at the centre of a spherical aggregate with saturating consumption? The output is a critical radius for an explicit, synthetic centre concentration limit, allowing a trade-off between agitation-related film transfer and aggregate size.

## Model

For radius R, effective diffusion D, maximum consumption vmax, and Michaelis constant Km, the steady spherical equation is D/r² d/dr(r² dc/dr)=vmax c/(Km+c). At the centre dc/dr=0. At the surface D dc/dr = kL(cb−cs), where the surrounding liquid has concentration cb.

After scaling radius by R and concentration by cb, the three governing groups are φ=R²vmax/(Dcb), κ=Km/cb, Bi=kL R/D. The spherical shell finite-volume discretisation enforces flux continuity. The internal modal-basis reconstruction reuses a diffusion geometry component originally developed for spherical particle diffusion. An independently assembled finite-volume system and a log-concentration collocation boundary-value solution provide two comparisons. The collocation nonlinear solve uses the finite-volume profile as its initial guess; the residual is solved on an independent continuous discretisation.

D=1.5×10⁻⁹ m²/s, cb=.2 mol/m³, Km=.01 mol/m³. Radii 100/200/350/500 µm, film coefficient 5e-6/2e-5/1e-4 m/s, maximum consumption .005/.02/.04 mol/m³/s. The 36 physical cases are computed on 32 and 64 shells for 72 runs. A centre threshold of .04 mol/m³ is used for nine critical-radius roots.

## Results

| vmax (mol/m³/s) | kL = 5e-6 m/s | kL = 2e-5 m/s | kL = 1e-4 m/s |
|---:|---:|---:|---:|
| .005 | 350.320 µm | 501.930 µm | 556.798 µm |
| .02 | 118.937 µm | 221.274 µm | 271.222 µm |
| .04 | 65.280 µm | 141.573 µm | 187.693 µm |

At R=350 µm and vmax=.02, improving kL from 5e-6 to 1e-4 increases surface oxygen from .03066 to .18010 mol/m³, while centre oxygen improves from 5.88×10⁻⁶ to only .001752 mol/m³. The geometric volume fraction below the chosen threshold decreases from 100% to 19.18%. A near-bulk surface concentration can coexist with a severely depleted core.

![Radial concentration](../figures/oxygen-profiles.png)

![Critical radius](../figures/oxygen-critical.png)

## Verification

The reconstructed modal system and separate shell finite-volume calculation agreed to 6.10×10⁻¹⁴ mol/m³ maximum profile difference. Against continuous log-collocation, the maximum centre difference was 2.33×10⁻⁵ mol/m³ and surface difference 3.50×10⁻⁴ over both grids. For the nine critical radii, the maximum difference from collocation was 0.01061 µm. The surface influx minus integrated consumption residual was below 1.13×10⁻²⁵ mol/s.

## Interpretation and limits

The model distinguishes surface-transfer limitation from internal diffusion-reaction limitation. At vmax=.02, raising kL fourfold from 5e-6 to 2e-5 raises the synthetic critical radius by 102.34 µm. A further fivefold improvement adds only 49.95 µm in this sweep. This is a useful design sensitivity, not a prediction of a biological outcome. The aggregate is spherical, homogeneous and steady, with prescribed diffusivity, fixed uptake kinetics and liquid oxygen. No growth, cell death, metabolic adaptation, transient exposure or flow fields are included. The chosen threshold is synthetic and has no clinical meaning.

[Measurements](../frontier-studies/oxygen.json) · [Independent verification](../frontier-studies/verify.py).

Sources: [Open-access study on oxygen transport and consumption](https://pmc.ncbi.nlm.nih.gov/articles/PMC7870006/), [open-access study on aggregate transport](https://pmc.ncbi.nlm.nih.gov/articles/PMC8402086/).

AI assisted simulation and independently checked numerical study. All inputs are synthetic.
