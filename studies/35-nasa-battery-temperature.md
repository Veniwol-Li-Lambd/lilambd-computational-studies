# 35 · Battery temperature prediction across aging: chronological NASA discharge validation

## Research question

Does a measured previous-cycle capacity improve a compact temperature model on later discharges? The experiment uses the public NASA PCoE Li-ion battery aging data, four cells B0005, B0006, B0007 and B0018. All 636 discharge cycles were usable. The first 60% of each cell's discharges define the training window; 24 evenly spaced training curves per cell calibrate the thermal model. The later 257 cycles are evaluated chronologically without fitting their temperature curves.

## Model and data handling

The model integrates dT/dt = a I² − (T − Ta)/τ exactly for each recorded time interval, holding the earlier current sample constant. The initial temperature, ambient temperature and measured discharge current provide inputs. The aging-aware alternative uses a = a0 exp(γ(1 − h)), where h is the previous recorded capacity divided by the first recorded capacity. The first cycle uses h = 1. This is an effective heat coefficient and cooling timescale, without identifying a physical resistance or a detailed electrochemical model. The discharge current is max(−I_measured, 0), and full recorded samples are integrated using trapezoids for Ah and Wh; source capacity is the recorded value, whose voltage cutoff convention can differ.

| Cell | Fit window | Evaluation cycles | No heating RMSE °C | Fixed a °C | Health-aware °C |
|---|---:|---:|---:|---:|---:|
| B0005 | 100 | 68 | 10.141 | 2.302 | 0.815 |
| B0006 | 100 | 68 | 10.430 | 2.816 | 1.001 |
| B0007 | 100 | 68 | 9.758 | 1.785 | 0.879 |
| B0018 | 79 | 53 | 9.031 | 1.486 | 0.799 |

Each score is the square root of the mean per-curve MSE, excluding the initial temperature. Health awareness improves all four cells in this test, reducing temperature error by roughly 46–65%. The previous recorded capacity is available for this operational prediction, so these are conditional predictions of later discharges, not forecasts without future operating measurements.

![Later discharge temperature time series](../figures/35-battery-temperature.png)

## Capacity and energy accounting

The median absolute difference between the full-trace Ah integral and reported capacity on the later cycles is 0.21%, 1.08%, 1.61% and 1.19%, respectively. The source records use different discharge cutoffs and these differences must remain visible. For a separate capacity extrapolation task, linear and floor-plus-exponential models fit the first 60% of capacity observations and predict the later part without updating. The best model differed by cell: linear for B0005 and exponential for B0006, B0007 and B0018. Persistence served as a baseline.

![Temperature and capacity forecast errors](../figures/35-battery-errors.png)

## Independent verification

The existing exact thermal step was used to independently advance every held-out curve, with maximum difference below 7.3e-13 °C. The public verifier independently integrates eight last-cycle trajectories with SciPy solve_ivp and reproduces the saved curves within 1.0e-13 °C. It also checks all published per-cell summary RMSE values. These numerical comparisons confirm the implementation; the measured residuals quantify model error. The data are four cells at the recorded 24 °C ambient, so generalization to other chemistries, operating temperatures, or rapidly varying loads remains untested.

## Source and reproducibility

[NASA PCoE datasets](https://www.nasa.gov/ames/intelligent-systems/pcoe/datasets/) and [NASA data catalog](https://data.nasa.gov/dataset/li-ion-battery-aging-datasets). The original download was unavailable, so the calculation used a public mirror pinned to [commit 5301bd7](https://github.com/changyeon99/Battery-Data-Set/tree/5301bd7e469dc8a1320b55719629571f2c02b6fc). Source file SHA-256 values and links are in the derived [battery results](../highfidelity-studies/battery.json). No complete source MAT files are redistributed. [Independent checker](../highfidelity-studies/README.md). AI assisted the implementation and writing; calculations were executed locally.
