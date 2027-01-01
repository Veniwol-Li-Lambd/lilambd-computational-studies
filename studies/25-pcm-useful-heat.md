# How much useful heat can a phase-change store deliver after a short charging period?

## Research question

A latent heat store can contain considerable energy without delivering the outlet temperature required by a process. Charging time, heat exchanger conductance, and fluid capacity flow rate jointly determine the usable heat above a specified outlet threshold. This study compares energy inventory and delivered temperature explicitly.

![Partial-charge histories](../figures/25-pcm-cycle.png)

## Model

A synthetic 20 kg PCM is divided into equal axial segments. Melting temperature is 313 K, latent heat 180 kJ/kg, solid specific heat 2000 J/(kg·K), and liquid specific heat 2300 J/(kg·K). Initial material temperature is 303 K. Inlet temperature is 333 K during charge and 293 K during discharge.

Specific enthalpy H is measured relative to the solid at the melting point. The temperature is T_m+H/c_s below H=0, T_m between 0 and the latent heat L_h, and T_m+(H−L_h)/c_l above L_h. Liquid fraction is clip(H/L_h,0,1).

Fluid capacity rate C_f=ṁc_p, segment conductance UA_j, and PCM bulk temperature T_j give

q_j=C_f[1−exp(−UA_j/C_f)](T_in,j−T_j)

T_out,j=T_in,j−q_j/C_f

m_j dH_j/dt=q_j.

The fluid outlet of each segment is the input of the next. DOP853 integration advances the phase state, and a separate quadrature of the fluid heat flow checks the energy inventory. NTU results are compared with the existing large-capacity two-stream heat-exchanger code and the well-mixed limiting case with a high-conductivity Stefan solver. BDF time integration independently reconstructs all segment enthalpies.

The original 27-case sweep uses 2-hour charge and discharge, capacity flows 80/160/320 W/K, total UA 100/250/500 W/K and 4/8/16 axial segments. Because all long-charge cases approached saturation, a further 27 short-charge cases use 15/30/60 min charging, 60 min discharge and 16 segments. The combined 54 cases reveal the transient design tradeoff.

## Results

For the 30-minute charge and 80 W/K flow:

| Total UA | Energy stored above initial | Mean liquid fraction | Sampled time outlet ≥310 K | Sampled useful heat |
|---:|---:|---:|---:|---:|
| 100 W/K | 2.145 MJ | 48.5% | 0 min | 0 MJ |
| 250 W/K | 2.863 MJ | 61.4% | 27.5 min | 2.499 MJ |
| 500 W/K | 3.096 MJ | 63.5% | 32.5 min | 3.082 MJ |

Useful heat here is the heat released to the fluid only at sampled outlet temperatures of at least 310 K. It is calculated using end-of-interval samples on a 150 s grid for the short cycles. It is therefore a discrete estimate rather than an exact threshold-crossing integral.

![Charging and useful-temperature tradeoff](../figures/25-pcm-tradeoff.png)

At UA=250 W/K and 30-minute charging, increasing capacity flow from 80 to 160 W/K raises stored energy from 2.863 to 4.288 MJ. The higher-flow case never reaches the sampled 310 K discharge threshold. This demonstrates that maximizing heat inventory and meeting a minimum outlet-temperature target can lead to different decisions.

The ideal maximum energy above the 303 K initial state at a uniform 333 K is 20[2000×10+180000+2300×20]=4.92 MJ. A long discharge can cool below the initial state and release up to a further 0.40 MJ. Therefore the ratio of released energy to charged-above-initial energy can exceed one in an ideal model with endpoints at different temperatures. It is not a round-trip efficiency.

## Verification

All 54 cases have independent BDF checks. The study's maximum specific-enthalpy discrepancy is 0.0650 J/kg. The independent public BDF reimplementation yields 0.0610 J/kg and outlet-temperature difference 9.36×10⁻⁶ K. The separate fluid-energy quadrature differs from PCM energy inventory by at most 0.165 J, with the existing heat-exchanger output check within 5.12×10⁻¹³ K.

The 4/8/16 segment comparison checks the long-cycle discretization. Short-cycle results use 16 segments and 150 s sampling. Their threshold metric should be refined if used for a tightly constrained design.

## Scope

The material values and schedules are synthetic. Equal well-mixed PCM regions, quasi-steady stream, no external heat loss, no axial conduction or supercooling, constant conductance, and no compressor/pump energy are assumed. No real equipment efficiency or capacity guarantee is inferred.

Public data: [pcm.json](../deep-studies/pcm.json). Reproduce: `python deep-studies/verify.py pcm`.

Reference: [NREL reduced-order phase-change thermal storage heat-exchanger modeling](https://www.osti.gov/servlets/purl/1867878). AI assisted implementation and writing, with actual numerical execution and independent verification.
