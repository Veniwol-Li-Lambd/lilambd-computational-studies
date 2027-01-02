# 44 · Transient cooling of an eleven-fin aluminum heat sink

## Research question

Can a GPU solid conduction calculation with a reduced natural-convection boundary predict an independently measured passive heat sink and a 960-second water-reservoir cooling transient?

[Experimental study, Tables 1, 2, 4 and 5](https://www.mdpi.com/2076-3417/15/21/11410) reports a 123×100 mm base, 6 mm thickness, eleven 30 mm fins of 3 mm thickness and 9 mm spacing. Three calorimetric tests used 3.467 kg water over 960 s. We use the three measured base and ambient temperatures as prescribed starting conditions and compare predicted heat dissipation, four fin temperature locations and reservoir cooling. No measured heat-transfer coefficient is used as model input.

## Numerical method

The solid is represented by a finite-volume voxel graph. Each internal face has conductance k Δx; Robin faces use Δx²/(1/h + Δx/(2k)). Inner faces use an isothermal parallel-plate correlation (Bar-Cohen/Rohsenow), exterior faces the Churchill–Chu vertical plate approximation. The latter is also used for small end faces, a simplification. Base faces connect to a single water heat capacity using 2k Δx. The steady problem starts at a prescribed base temperature. Then the base reservoir and every aluminum cell are coupled by backward Euler, solving the sparse symmetric system with double-precision GPU conjugate gradient.

Convection coefficients remain fixed at the initial base-to-ambient temperature difference. Aluminum conductivity 202.4 W/(m K), density 2719 kg/m³ and the source's reported heat capacity 381 J/(kg K) are adopted literally. The source's 381 value is atypical for aluminum; a separate lumped calculation with 900 J/(kg K) quantifies the sensitivity. Contact resistance, radiation and spatial air motion are approximated or omitted.

| Experiment | Grid mm | Step s | Solid cells | Predicted Q W | Measured Q W | Relative gap | Predicted ΔT water K | Measured ΔT K | Sensor max gap K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.0 | 20 | 172,800 | 5.1616 | 5.74 | -10.08% | 0.33333 | 0.38 | 0.274 |
| 2 | 1.0 | 20 | 172,800 | 9.0445 | 9.47 | -4.49% | 0.58291 | 0.61 | 0.379 |
| 3 | 1.0 | 20 | 172,800 | 15.2528 | 14.51 | +5.12% | 0.98117 | 0.96 | 0.427 |
| 2 | 0.5 | 20 | 1,382,400 | 9.0449 | 9.47 | -4.49% | 0.58294 | 0.61 | 0.380 |
| 2 | 1.0 | 10 | 172,800 | 9.0445 | 9.47 | -4.49% | 0.58300 | 0.61 | 0.379 |


Maximum absolute heat-dissipation gap across the three baseline runs: 10.08%; maximum water-drop gap 12.28%; maximum sensor-temperature difference 0.427 K. The measured heat-dissipation uncertainty is ±0.3 W. The 0.5 mm grid changes predicted Q of experiment 2 by 0.0051%; halving the 20 s step changes the 960 s water drop by 0.0145%. Numerical convergence and experimental discrepancy should be assessed separately.

![Heat comparison and cooling transient](../figures/44-fin-thermal-validation.png)

## Full geometry and solver verification

The fine calculation has 1,382,400 solid cells. The maximum per-step energy residual in all cases is 2.81e-06 J. A separate face-enumerated dense matrix and CPU direct solve reproduce a small GPU fixture, including reservoir coupling. The material-property sensitivity is recorded as a separate lumped bound, while the baseline uses the published properties.

![Fin temperature field and independent sensors](../figures/44-fin-thermal-field.png)

The reduced convection model is appropriate for rapid thermal screening, with empirical correlation assumptions and no resolved buoyant airflow. The reservoir temperature-drop reference is a measured quasi-steady interval; initialization at the reported average base temperature approximates the experimental beginning. AI assisted implementation and review.

[Raw cases and source data](../industrial-gpu/heat_cases.json) · [Independent CPU verifier](../industrial-gpu/verify.py).
