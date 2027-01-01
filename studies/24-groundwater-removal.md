# How does pumping rate trade tracer recovery against well drawdown?

## Research question

Removing a dissolved tracer by pumping is governed by water motion, dispersion, equilibrium sorption and reaction. A high pumping rate can remove more mass in a fixed time, but also increases hydraulic drawdown. This synthetic radial example separates captured mass, chemically decayed mass and remaining inventory.

![Extraction history and drawdown](../figures/24-groundwater-extraction.png)

## Model and assumptions

Consider a homogeneous confined aquifer 8 m thick with effective porosity 0.28, transmissivity 0.003 m²/s, storativity 0.0001, a 0.20 m well radius and an outer radius of 24 m. Initial dissolved-plus-equilibrium-sorbed tracer mass is normalized to 1 kg, distributed around a Gaussian ring of radius 10 m and width 0.8 m.

The stipulated steady radial water flux is Q inward. The pore velocity magnitude is Q/(2πrbn). A retardation factor R increases the mass stored per unit dissolved concentration. The dispersion coefficient is D = D_m + α_L Q/(2πrbn), with D_m=10⁻⁹ m²/s and α_L=0.15 m.

A finite-volume discretization uses annular storage πbnR(r_out²−r_in²), inward upwind advection and face dispersion. Matrix exponential integration also accumulates removed mass at the well and first-order decay of the total stored mass. The outer inflow is clean. The endpoints are impermeable to dispersion and the inner well removes the advective mass.

For comparison, a separate Theis diagnostic gives the drawdown s(r,t)=Q E₁(r²S/(4Tt))/(4πT). The flow for tracer transport is assumed steady, whereas Theis describes the hydraulic transient. The pressure diagnostic is not fed back into a transient velocity field.

Scan Q=1, 2 and 4 L/s, R=1, 2 and 4, total-mass decay rate 0 or 10⁻⁷ s⁻¹, and 36 or 72 equal-annular-area cells for 40 days. There are 36 cases.

## Results

For R=4 and decay rate 10⁻⁷ s⁻¹ on the 72-cell grid:

| Pump rate | 40-day extracted mass | Decayed mass | Remaining mass | 40-day well drawdown | Peak well concentration day |
|---:|---:|---:|---:|---:|---:|
| 1 L/s | 0.5342 kg | 0.2399 kg | 0.2259 kg | 0.5964 m | 29 |
| 2 L/s | 0.8554 kg | 0.1407 kg | 0.0039 kg | 1.1929 m | 15 |
| 4 L/s | 0.9265 kg | 0.0735 kg | <0.00001 kg | 2.3857 m | 7 |

![Tradeoff and concentration arrival](../figures/24-groundwater-tradeoff.png)

An example constraint of at least 0.85 kg physically extracted within 40 days and at most 1.5 m drawdown selects 2 L/s among the tested pump rates for this specific synthetic case. The 1 L/s case misses recovery and the 4 L/s case exceeds drawdown. Decay is separately counted because disappearance by reaction does not imply mass capture at the pump.

For no dispersion or reaction, the characteristic transit time from radius r₀ is πbnR(r₀²−r_w²)/Q. At R=4 the times for 1/2/4 L/s are 32.57/16.28/8.14 days. The concentration peaks occur earlier in these dispersed finite-volume examples because the initial tracer has finite width and dispersion spreads the arrival.

## Verification and discretization

The mass balance residual is at most 4.33×10⁻¹⁵ kg in the matrix-exponential calculation. Independent face-flux Radau integration at the final time differs by ≤3.54×10⁻¹³ in the checked concentration and cumulative-mass values. A separately implemented public BDF reference reproduces the histories with maximum difference 1.75×10⁻⁸ in the checked fields and mass-balance error 1.63×10⁻¹² kg. The Theis drawdown separately agrees with the exponential-integral formula.

The largest absolute 40-day extraction difference between 36 and 72 cells is 0.04310 kg, at 1 L/s, R=4 and no decay. Thus the first-order upwind numerical dispersion is meaningful, even though the time integration and mass conservation are accurate. Additional spatial refinement would be required before relying on tight extraction thresholds.

## Scope

No real contaminant, geology, groundwater calibration, multiple wells, anisotropy, partially saturated flow, changing water chemistry, or remediation compliance conclusion is included. A prescribed illustrative constraint is only a numerical decision example.

Public data: [groundwater.json](../deep-studies/groundwater.json). Reproduce: `python deep-studies/verify.py groundwater`.

Reference: [USDA Forest Service Technical Guide to Ground Water Resource Management, contaminant fate and transport](https://www.fs.usda.gov/geology/FINAL_Ground%20Water%20Technical%20Guide_FS-881_March2007.pdf). AI assisted implementation and writing, with actual calculations and independent verification.
