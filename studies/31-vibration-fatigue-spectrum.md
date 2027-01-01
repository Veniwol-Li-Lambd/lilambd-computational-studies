# How operating speed and damping change vibration fatigue damage

## Research question

A component can experience very different fatigue loading as its operating speed crosses a structural mode. This study asks how a second harmonic, damping and tensile mean stress modify the cycle-counted damage of a synthetic two-mode stress transfer function.

## Model

The mass-normalized modal stress transfer is H(ω)=Σ rj/(ωj²−ω²+iαω). Natural frequencies are 60 and 110 Hz, synthetic signed stress residues 8×10⁴ and −5×10⁴, and α=2ζω1. The applied force contains a 4-unit fundamental and a second harmonic with amplitude 1.4. The stress history is a steady harmonic superposition plus mean stress. The output uses MPa for this synthetic stress scale.

Open histories are reduced to turning points and counted with the three-point rainflow stack; residual reversals receive half-cycle weight. For each cycle with amplitude A and mean M, use Aeff=A/(1−max(M,0)/500). A synthetic Basquin curve uses N=10⁶(100/Aeff)^4. Miner damage is Σ(count/N), with 100 MPa as a reference amplitude and no compressive mean credit. This curve is an assumed material model, not measured material data.

45 conditions combine fundamental speeds 30, 50, 55, 60 and 70 Hz, reference damping 0.02, 0.05 or 0.1 and mean stress 0, 40 or 80 MPa. Each steady-state record spans 4 seconds with 48 samples per cycle of the highest tone.

## Results

At the 60 Hz resonant operating point, mean stress 40 MPa gives:

| Damping | Four-second damage |
|---:|---:|
| .02 | 3.34039×10⁻⁵ |
| .05 | 8.54001×10⁻⁷ |
| .10 | 5.33284×10⁻⁸ |

In these parameters, increasing damping from .02 to .10 reduces modeled damage by a factor of about 626. At 55 Hz the second harmonic is 110 Hz and excites the other mode. With damping .02 and mean stress 40, the four-second damage is 2.516×10⁻⁷ at 55 Hz, compared with 6.003×10⁻⁹ at 50 Hz. The different resonance contributions therefore cannot be inferred from fundamental speed alone. Across the full sweep the minimum is 1.380×10⁻⁹ and maximum 4.805×10⁻⁵.

![Operating speed and damage](../figures/fatigue-speed.png)

![Resonant stress waveforms](../figures/fatigue-stress.png)

## Verification

Modal frequencies and residues were checked against direct complex dynamic stiffness. The maximum response discrepancy is 9.49×10⁻¹⁶. Independent four-point extraction and numerical Goodman-line solution agree with damage to 8.14×10⁻²⁰. Separate public recalculation of all 45 cases gave damage discrepancy 6.78×10⁻²⁰ and peak stress discrepancy 7.82×10⁻¹⁴ MPa. Repeating three 60 Hz cases at 96 samples per highest-tone cycle changed damage by at most 6.19×10⁻⁵ relative. Turning-point conservation, half-cycle accounting, mean correction and additivity were checked separately.

## Interpretation

The simulation gives a method for selecting speed windows and comparing damping or mean-stress interventions. It omits transients, broadband loading, multiaxial nonproportional stress, sequence effects and plasticity. The fatigue curve and stress residues are synthetic. Fatigue life prediction for a real part requires stress calibration, measured material S-N data, appropriate fatigue criteria and service histories.

[Data](../design-studies/fatigue.json) · [Independent recalculation](../design-studies/verify.py). Source: [NREL MLife theory, cycle counting and cumulative damage](https://www.nrel.gov/docs/libraries/wind-docs/mlife-theory.pdf).

AI assisted computation and writing, independently verified; design and measurement fixtures are synthetic unless the cited external hydraulic experiment is explicitly identified.
