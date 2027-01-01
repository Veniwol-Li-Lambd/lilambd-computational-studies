# Cantilever frequency response and modal reduction
**Study 10 · Structural dynamics · 2027-01-01**

A 1 m aluminium-like cantilever with rectangular section 20 × 30 mm, elastic modulus 70 GPa and density 2700 kg/m³ is loaded by a unit harmonic tip force. Rayleigh damping coefficients are α=0.7 s⁻¹ and β=2×10⁻⁵ s.

![Direct and reduced frequency response](../figures/10-beam-modal-response.png)

The frame finite-element model is restricted to bending displacement and rotation. Its stiffness and consistent mass (including rotary inertia) are assembled for 4, 8, 16 and 32 elements. Direct complex dynamic stiffness solves from 0 to 300 Hz are compared with eigenmode superposition. Residual flexibility adds the difference between static flexibility and the retained static modal sum.

| Elements | f1 (Hz) | f2 | f3 | f4 |
|---:|---:|---:|---:|---:|
| 4 | 24.6722 | 154.6315 | 435.0726 | 856.1807 |
| 8 | 24.6714 | 154.4643 | 432.0072 | 845.8659 |
| 16 | 24.6714 | 154.4528 | 431.7629 | 844.1144 |
| 32 | 24.6714 | 154.4521 | 431.7469 | 843.9957 |

The analytical Euler–Bernoulli roots give a separate frequency reference. The largest first-four relative difference at 32 elements is 0.531%, affected by rotary inertia. The numerical static compliance is 1.05820106e-04 m/N; the exact static bending formula is L³/(3EI).

| Retained modes, 32 elements | Maximum complex error (m/N) | With correction |
|---:|---:|---:|
| 1 | 1.252e-04 | 1.244e-04 |
| 3 | 1.657e-07 | 1.577e-08 |
| 6 | 1.920e-08 | 7.340e-10 |
| 64 | 6.514e-12 | 6.488e-12 |

Independent full eigenmode summation agrees with the direct dynamic solve within 5.32×10⁻⁹ relative to the largest direct amplitude across the four meshes. Correction improves three- and six-mode approximation; one mode misses the second resonance. Linear geometry, proportional damping and the fixed-root idealization limit applicability. This fixture does not qualify actual load-bearing structures.

[Measurements and independent reference](../science/README.md). Synthetic data and AI-assisted implementation/writing; numerical results were checked independently.
