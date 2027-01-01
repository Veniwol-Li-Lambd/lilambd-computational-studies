# Which load resistance maximizes piezoelectric energy harvesting across a vibration band?

## Research question

An ideal resistor-capacitor match suggests R ≈ 1/(2πfC). A piezoelectric harvester also changes its own mechanical response when the electrical load varies. Can a resistor selected at one nominal vibration frequency remain appropriate when the excitation is broad or concentrated near two modes?

![Loaded frequency response and resistor objective](../figures/22-piezo-harvesting.png)

## Model and fixtures

The synthetic two-mode system has modal frequencies 90 and 124 Hz, modal masses 0.025 and 0.016 kg, and a shared 100 nF capacitance. The peak harmonic generalized forces are 0.08 N and 0.03i N. Base coupling is (0.006, 0.004) N/V. Damping ratio of the second mode is 1.5 times that of the first.

For peak phasors with time convention exp(iωt), define the diagonal dynamic stiffness D_j = m_j(ω_j² − ω² + 2iζ_jω_jω), electrical admittance Y = 1/R + iωC, and coupling vector θ. The coupled equations are

- D q − θ V = F
- Y V + iω θᵀ q = 0
- P_load = |V|²/(2R)

The factor 1/2 converts peak phasors to time-average power. Using an existing modal receptance component gives H = D⁻¹. Elimination of the mechanical response gives V = −iω θᵀHF/(Y + iω θᵀHθ). The term involving θᵀHθ is the mechanical back-action. The direct alternative solves the complete complex block matrix at each frequency.

The scan covers 70–145 Hz in 0.5 Hz increments. Three normalized frequency weights are used: Gaussian centered at 90 Hz (σ=2 Hz), uniform, and two Gaussian bands centered at 93 and 123 Hz (σ=5 Hz each). Three coupling multipliers and first-mode damping ratios give 27 design conditions. Each resistance objective is searched from 100 Ω to 10 MΩ on 81 log-spaced points with bounded refinement of sampled local maxima. The objective is weighted mean load power, not the peak at one frequency.

## Results

At nominal coupling and first-mode damping ratio 0.012:

| Excitation weighting | Selected R | Weighted mean power | Nominal RC-match power | Peak frequency |
|---|---:|---:|---:|---:|
| Near first mode | 13.017 kΩ | 1.47060 mW | 1.44144 mW | 90.5 Hz |
| Uniform band | 16.281 kΩ | 0.19785 mW | 0.19748 mW | 91.0 Hz |
| Two bands | 18.039 kΩ | 0.43931 mW | 0.43927 mW | 91.0 Hz |

The simple 90 Hz RC estimate is 17.684 kΩ. Its mean-power penalty is only about 0.18% for the uniform band and about 2.0% near the first mode. The detailed calculation therefore supports an inexpensive approximate match in some regimes while identifying which excitation distribution gives a materially different resistor.

![Coupling and damping sensitivity](../figures/22-piezo-sensitivity.png)

For uniform excitation and damping ratio 0.012, increasing coupling from 0.5 to 1.5 times the nominal values changes the optimized load from 17.175 to 14.975 kΩ and mean power from 0.07858 to 0.27397 mW. This is why coupling strength should be included in the design rather than selecting the resistor from capacitance and frequency alone.

## Numerical verification

Across 27 design cases, separate modal-feedback and full block solutions differ in load power by at most 4.78×10⁻¹⁸ W. The independent public verifier reconstructs all 151 frequency responses per case and finds a maximum difference of 1.46×10⁻¹⁷ W. Mechanical source power equals mechanical damping plus resistor power within 4.78×10⁻¹⁸ W in the verification. Resistance search results also dominate the independent 31-point log-resistance scan.

These checks test the stipulated reduced model. The resistance optimum is refined from a grid and is not a formal global-optimization certificate.

## Scope

The modal parameters and harmonic forces are synthetic. There is no material property identification, beam electromechanical finite-element extraction, rectification, battery charging, or nonlinear strain limit. The weighted spectrum is discrete and is not a measured vibration spectrum or predicted annual energy yield.

Public data: [piezo.json](../deep-studies/piezo.json). Reproduce: `python deep-studies/verify.py piezo`.

Reference: [Erturk and Inman, distributed electromechanical modeling (2008)](https://www.ssdsl.gatech.edu/wp-content/uploads/2012/11/JVA_2008.pdf). The equations above are independently implemented for the synthetic reduced model. AI assisted implementation and writing, with actual numerical execution and independent checks.
