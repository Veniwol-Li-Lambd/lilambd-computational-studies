# Lilambd Computational Studies

Small, reproducible studies in scientific computing, operations research and verification. Each study states its problem, numerical model, input assumptions, measured result and independent reference. All examples in this portfolio use **synthetic data**.

| Study | Measured outcome | Reference |
|---|---|---|
| [01 · Full-day staffing and traffic capacity](studies/01-staffing-and-traffic.md) | 8 plans × 4 demand cases; 192 exact numerical comparisons; least-cost feasible plan at 2,926 units | Independent dispatch and exact rational fluid arithmetic |
| [02 · Occlusion-aware sensor placement](studies/02-sensor-placement.md) | 48 centres, 12 candidates, 8 selected; minimum cost 6,620 units; nine global operating/failure cases | Exhaustive 4,096 subsets; 576 geometry comparisons |
| [03 · Database migration and recovery](studies/03-migration-and-recovery.md) | 30,000 rows migrated and recovered, zero round-trip differences; seeded defects detected | SQLite bag/key comparison and round-trip |
| [04 · Kinematic traffic waves](studies/04-traffic-conservation-waves.md) | 12 simulations; 2,250 exact cell averages; conservation residual below 5×10⁻¹² vehicles | Entropy Riemann solution and conservation |
| [05 · Continuous moving-target visibility](studies/05-moving-target-visibility.md) | Seven observers; continuous qualification 29/40 s; sampled 4 s estimate 16 s | Exact rational wall projection and event sweep |
| [06 · Repair fleet first-passage risk](studies/06-repair-first-passage-risk.md) | 12 machines; 1,056 CTMC values; staffing-only risk constraints infeasible | Matrix exponential with absorbing states |
| [07 · Two-dimensional advection–diffusion](studies/07-advection-diffusion-convergence.md) | Nine numerical runs; 27,648 fine-grid Fourier averages; WENO-Z RMS 1.27×10⁻⁵ at 96² | Exact complex Fourier cell integrals and refinement |
| [08 · Dam-break waves](studies/08-dam-break.md) | 12 simulations; 640-cell depth L1 ≤0.00870 m² | Ritter/Stoker exact cell averages and adaptive quadrature |
| [09 · Dielectric mirror design](studies/09-dielectric-mirror.md) | Six pairs meet 95% reflectance across 18 scenarios | Independent characteristic matrices |
| [10 · Cantilever dynamic response](studies/10-beam-modal-response.md) | Six corrected modes within 7.34×10⁻¹⁰ m/N | Direct dynamic stiffness and eigenmode sum |
| [11 · Quantum tunnelling](studies/11-quantum-tunnelling.md) | Fine-grid transmission error ≤9.01×10⁻⁴ | Independent Gaussian spectrum integration |
| [12 · Synthetic tomography](studies/12-synthetic-tomography.md) | Four geometries; TV image L2 0.0664–0.1438 | Independent finite-bin quadrature and image norms |
| [13 · Thermoelastic laminate](studies/13-thermoelastic-laminate.md) | 13 runs; steady cross-section and transient refinement | Gaussian section integration and thermal matrix exponential |
| [14 · Hydraulic heat exchange](studies/14-hydraulic-heat-exchange.md) | 18 runs; 256-cell heat-rate error ≤1.612 W | Poiseuille and matrix exponential |
| [15 · Electrothermal feedback](studies/15-electrothermal-feedback.md) | 12 distributed runs; hotspot and current-drive threshold | Independent nonlinear heat balance and transient integration |
| [16 · Exothermic reactor states](studies/16-exothermic-reactor.md) | 76-point cooling sweep, 37 three-root cases | Bracketed equilibria and independent BDF |
| [17 · Optothermal absorption](studies/17-optothermal-absorption.md) | 12 cases; feedback −4.052 to +2.306 K at highest irradiance | Complex characteristic matrix and thermal balance |

| [18 · Elastic-pipe water hammer](studies/18-elastic-pipe-water-hammer.md) | 18 cases; stiff pipe rapid rise 905.162 kPa, slow 226.291 kPa | Independent characteristic delay series |
| [19 · Layered consolidation](studies/19-layered-consolidation.md) | 18 cases; slow upper layer 147.28 days to 90% one-sided vs 26.36 days double drainage | Terzaghi series and independent thermal analogy |
| [20 · Electrochemical thermal feedback](studies/20-battery-diffusion-thermal.md) | 27 cases; temperature error ≤6.93×10⁻⁶ K | Independently assembled continuous BDF |
| [21 · Ventilation and dehumidification](studies/21-hvac-envelope-dehumidification.md) | 81 cases; outdoor-air fraction changes RH and coil load | Closed-form moisture balance, heat resistance, EnergyPlus |
| [22 · Piezoelectric load design](studies/22-piezo-load-design.md) | 27 conditions; selected resistance 13.017–18.039 kΩ under nominal coupling | Direct coupled block matrix and power conservation |
| [23 · Vibroacoustic cavity](studies/23-vibroacoustic-cavity.md) | 27 runs; peak pressure and resonance switching | Independent coupled matrix and frequency-grid study |
| [24 · Groundwater tracer recovery](studies/24-groundwater-removal.md) | 36 scenarios; recovery versus drawdown | Independent face flux Radau/BDF and mass inventory |
| [25 · Phase-change useful heat](studies/25-pcm-useful-heat.md) | 54 scenarios; stored heat and useful outlet threshold | Independent BDF, NTU and Stefan limits |

| [26 · Orbital thermal and power design](studies/26-orbital-thermal-power.md) | 36 cases; 2 satisfy synthetic final-orbit temperature, reserve and load criteria | Kepler shadow, independent thermal-electrical replay |
| [27 · MEMS dynamic pull-in](studies/27-mems-pullin.md) | 36 response cases, 7 damping thresholds; undamped step voltage ratio 0.918558 | Cubic equilibrium, energy barrier, BDF |
| [28 · Sediment bed waves](studies/28-sediment-bed-waves.md) | 36 runs; nonlinear migration and diffusion, conservation 5.54×10⁻¹⁸ m | Fourier mode, conservative replay, existing WENO comparison |
| [29 · Aggregate oxygen supply](studies/29-aggregate-oxygen.md) | 72 runs, 9 critical radii; maximum BVP root difference 0.01061 µm | Independent radial finite volumes and collocation |

| [30 · Microchannel cold plate optimisation](studies/30-microchannel-coldplate-design.md) | 105 geometries and 19 refinements; temperature and pumping trade-off; 744 reference scenarios | Independent matrix elimination and published hydraulic measurements |
| [31 · Vibration fatigue](studies/31-vibration-fatigue-spectrum.md) | 45 cases; damping and secondary resonance change synthetic Miner damage | Direct dynamic stiffness and four-point cycle counting |
| [32 · RF tolerance-aware matching](studies/32-robust-rf-impedance-transformer.md) | 156 candidates across 12 process corners; three sections reduce reflection at the cost of delivery | Independent recursive impedance and power transfer |
| [33 · Inverse thermal sensor design](studies/33-inverse-thermal-sensor-placement.md) | 180 inverse fits; 43 warnings; 28 independent refits | Independent FV observations, analytic slab and residual comparison |

| [34 · Microchannel 3D conjugate cooling](studies/34-microchannel-3d-cht.md) | 32 synthetic grid and cover cases and six published-experiment grid cases | Independent dense CHT and hydraulic series |
| [35 · NASA battery discharge temperature](studies/35-nasa-battery-temperature.md) | 636 measured discharges; 257 held-out; health-aware temperature prediction | Independent exact thermal steps and ODE |
| [36 · Cantilever root stiffness](studies/36-beam-root-identification.md) | One measured mode identifies support; two held-out modes | Continuum state transfer and direct dynamic stiffness |

| [37 · Thermoviscous microchannel pressure](studies/37-microchannel-pressure-viscosity.md) | 3 published experiments, heating and geometry sensitivity; maximum pressure gap 47.2% → 19.6% | Independent 192-section graph assembly |
| [38 · Distributed acoustic resonator](studies/38-acoustic-resonator-distributed.md) | 3 published resonators, one fundamental identified, two held out | Independent transfer roots and grid convergence |
| [39 · PV diode model selection](studies/39-pv-diode-holdout.md) | 51 measured IV points, 18 model/fold combinations, MPP | Independent implicit diode roots |

| [40 · GPU D3Q19 flow](studies/40-gpu-d3q19-vortex.md) | 80.6 million cells, CPU/GPU matched timings and Taylor–Green transient | Independent shear-wave reduction |
| [41 · GPU heterogeneous heat](studies/41-gpu-heterogeneous-heat.md) | 1.024 billion cells, conservative heat transfer | Fourier decay and conservation |
| [42 · GPU Yee FDTD and CPML](studies/42-gpu-yee-cpml.md) | 512 million periodic cells; 134 million CPML cells | Plane-wave dispersion and absorbing pulse |

| [43 · GPU pin-fin pressure loss](studies/43-gpu-pin-fin-pressure.md) | Two measured pin arrays, up to 120,000 steps, 266 billion updates on 24 pins | Independent TRT/geometry, figure-derived friction comparison |
| [44 · GPU transient fin cooling](studies/44-gpu-fin-reservoir-transient.md) | 11-fin heat sink, 960 s, three calorimetry experiments | Dense face assembly and thermal energy closure |

Series 01–44: 2027-01-01 to 2027-01-02.

## Reproduce

```sh
python reference.py
python verify_results.py
```

The independent reference for studies 01–03 uses Python 3.13 and its standard library. Studies 04–07 use NumPy and SciPy for the independent [advanced reference checks](advanced/README.md). Studies 08–12 include additional independent [science reference checks](science/README.md), and studies 13–17 have [multiphysics reference checks](multiphysics/README.md). The figures and results were generated from the experiments. The integrated measurements were obtained on Windows using Python 3.13; the earlier series reports medians from three repeated local runs, and series 08–17 record the elapsed time of individual runs. Timing measurements include the listed computational work and are not cross-machine performance guarantees.

- [Machine-readable benchmark measurements](benchmark_results.json)
- [Detailed capacity comparison](queue_comparison.csv)
- [Standalone fixture and reference implementation](reference.py)
- [Independent result-checking entry point](verify_results.py)
- [Advanced numerical measurements and reproducibility](advanced/README.md)
- [Multidisciplinary science measurements and independent verification](science/README.md)
- [Multiphysics measurements and independent verification](multiphysics/README.md)
- [Coupled design measurements and independent verification](coupled-design/README.md)
- [日本語の研究概要](coupled-design/ja.md)
- [Single-topic studies and independent reproduction](deep-studies/README.md)
- [日本語の個別研究記事](deep-studies/ja/)
- [Frontier single-topic studies](frontier-studies/README.md)
- [日本語の個別研究記事・第26–29回](frontier-studies/ja/)
- [Design optimisation and identification studies](design-studies/README.md)
- [日本語の個別研究記事・第30–33回](design-studies/ja/)
- [High-fidelity and experimental validation studies](highfidelity-studies/README.md)
- [日本語の個別研究記事・第34–36回](highfidelity-studies/ja/)
- [Experimental discrepancy and held-out validation](validation-studies/README.md)
- [日本語の個別研究記事・第37–39回](validation-studies/ja/)
- [GPU scientific computing benchmarks](gpu-studies/README.md)
- [日本語の個別研究記事・第40–42回](gpu-studies/ja/)
- [Industrial-shape GPU validation](industrial-gpu/README.md)
- [日本語の個別研究記事・第43–44回](industrial-gpu/ja/)

The internal system implementation was created with AI assistance and tested independently against arithmetic, exhaustive enumeration and SQLite. These studies are demonstrative work, with the assumptions and limitations documented in each article.
