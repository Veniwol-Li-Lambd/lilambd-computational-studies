# 39 · Photovoltaic single-diode models: held-out voltage and power estimation

## Research question

When estimating photovoltaic equivalent-circuit parameters, does a five-parameter circuit actually predict unseen voltage samples better than simpler nested circuits? The benchmark uses 26 measured RTC France silicon-cell pairs and 25 measured Photowatt-PWP201 module pairs from [Mathematics 2025, 13, 19, Appendix A, Table A1](https://www.mdpi.com/2227-7390/13/1/19), at the reported 1000 W/m², 33 °C (single cell) and 45 °C (36 cells).

The model satisfies I=Iph−I0 expm1((V+IRs)/a)−(V+IRs)/Rsh. The current is evaluated by a log-domain Lambert W equivalent to avoid overflow; bounded deterministic multistart least squares estimates log parameters. Compare ideal (Rs=0, Rsh infinite), series (Rs fitted, Rsh infinite), and full (both fitted). For validation, alternate even/odd training voltage samples and withhold a contiguous knee-voltage block. Training uses only the mask; all remaining measurements are used to calculate withheld RMSE. These are tests within a single measured I–V curve, not tests at new irradiance or temperature.

| Dataset | Split | Ideal mA | Series mA | Full mA |
|---|---|---:|---:|---:|
| RTC | Even train | 14.896 | 2.110 | 1.162 |
| RTC | Odd train | 12.248 | 2.701 | 1.086 |
| RTC | Knee withheld | 31.099 | 7.019 | 1.815 |
| PWP | Even train | 23.570 | 2.879 | 2.031 |
| PWP | Odd train | 25.992 | 3.134 | 2.308 |
| PWP | Knee withheld | 23.632 | 2.120 | 4.521 |

Full improves five of six holdouts over series, but series wins on the PWP knee block. This is evidence that an extra parameter and a low fit residual do not guarantee a better prediction of missing regions.

![Held-out errors](../figures/39-pv-holdout.png)

## Power prediction and identifiability

Fitting all points for descriptive comparison gives full-model current RMSE 0.773 mA (RTC), 2.053 mA (PWP). Predicted continuous maximum powers are 0.310695 W and 11.550744 W, compared with maximum observed sampled products 0.310055 W and 11.562179 W. Differences are about +0.21% and −0.10%; the sampled maximum is a reference, not a separately measured exact continuous MPP. Log-parameter Jacobian condition numbers about 2259 and 2481 indicate appreciable sensitivity. Parameter identifiability depends on the observed voltage range and noise.

![I–V and P–V measurements and fits](../figures/39-pv-iv.png)

## Independent verification

A monotonic scalar root of the implicit diode equation independently reproduces all predictions in 18 held-out model/fold combinations to 2.5e-14 A and verifies the measured held-out RMSE. The maximum-power point is checked against a dense voltage scan and the zero derivative of power. The circuits assume single-curve conditions, uniform cell behavior and no partial shading or bypass switching. No claim is made about a PV system's lifetime, safety or field yield. AI-assisted implementation and writing; all calculations and independent checks executed. [Data and independent checker](../validation-studies/README.md).
