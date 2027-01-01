# Why voltage steps pull in a MEMS actuator before its static fold

## Research question

How far below the static pull-in voltage must an ideal parallel-plate actuator operate when the voltage arrives as a step? How does the bias modify its small-signal resonance?

## Coupled model

With gap g, spring k, mass m, area A and damping ratio ζ, define y = x/g, τ = t√(k/m), and λ = εAV²/(2kg³). The motion satisfies y″ + 2ζy′ + y = λ/(1 − y)². The static relation is λ = y(1 − y)². Its maximum is 4/27 at y = 1/3; hence Vpi = √(8kg³/(27εA)). Around a stable equilibrium the tangent stiffness ratio is 1 − 2λ/(1 − y)³, which reduces the natural frequency by its square root. The frequency response is the complex compliance of that tangent oscillator.

For a sudden step from rest, the trajectory depends on stored mechanical and electrostatic energy. For zero damping the energy barrier is reached at λ = 1/8, giving Vstep/Vpi = √(27/32) ≈ 0.918559. Positive damping dissipates energy. We stop the numerical trajectory once y crosses 0.95, before the singular gap closes.

Set k=12 N/m, m=2×10⁻¹⁰ kg, A=10⁻⁸ m², and vacuum permittivity. Use gaps 1.5, 2, 3 µm, voltage ratios 0/0.5/0.8/0.95, and ζ=0.02/0.1/0.3. This gives 36 frequency-response cases, each sampled at 301 frequencies. Seven separate damping ratios from 0 to 0.8 are bracketed using 18 bisections over λ between 0.09 and 0.19, observing τ≤60.

## Results

| Damping ratio | Lower step-voltage ratio | Lower V at g=2 µm |
|---:|---:|---:|
| 0 | .918558 | 16.464 V |
| .05 | .937131 | 16.797 V |
| .1 | .953412 | 17.089 V |
| .2 | .978971 | 17.547 V |
| .4 | 1.000448 | 17.932 V |
| .8 | 1.004189 | 17.999 V |

The static fold at 2 µm is 17.924 V and the unbiased natural frequency is 38.985 kHz. At 95% of the static fold the tangent natural frequency falls to 25.791 kHz. For larger damping the measured finite-horizon threshold can exceed the static fold, because the trajectory may take longer than τ=60 to reach the stopping gap. This is a delay effect. No stable equilibrium exists above λ=4/27.

![Frequency response](../figures/mems-resonance.png)

![Dynamic threshold and trajectories](../figures/mems-window.png)

## Verification

The complex response was checked against direct dynamic stiffness and the static roots against the cubic. With the electrostatic potential −λ/(1−y), the dimensionless total energy plus accumulated viscous dissipation must remain −λ. Across 14 near-boundary trajectories its maximum error was 1.23×10⁻¹¹. For non-crossing trajectories the implicit BDF comparison was within 1.39×10⁻⁸ in y. The undamped lower threshold agrees with the analytic energy-barrier ratio.

## Engineering interpretation

A design using the static fold as the voltage ceiling has insufficient information about activation transients. Below-fold voltage steps can drive displacement past the unstable equilibrium. The resonance also moves with DC bias, affecting readout and actuator drive-frequency selection. A practical extension would incorporate the applied voltage waveform, parasitic capacitance, squeeze-film damping, fringing and mechanical nonlinearities, and validate against device measurements. The simulated crossing of 95% gap is a pre-contact event and says nothing about impact, adhesion or failure.

[Measurements](../frontier-studies/mems.json) · [Independent verification](../frontier-studies/verify.py).

Sources: [Fargas-Marques, Casals-Terré and Shkel, JMEMS 2007](https://cpb-us-e2.wpmucdn.com/faculty.sites.uci.edu/dist/e/700/files/2013/09/Fargas-Casals-Shkel-JMEMS2007.pdf); [Applied Sciences 13, 1118](https://www.mdpi.com/2076-3417/13/2/1118).

AI assisted simulation and independently checked numerical study. All inputs are synthetic.
