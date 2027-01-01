# Multiple steady states in an exothermic stirred reactor
**Study 16 · Reaction / thermal dynamics · 2027-01-01**

A perfectly mixed first-order reactor has normalized reactant fraction x, residence time τ=1 s, feed and coolant temperatures 300 K, reference rate 0.02/s at 300 K, activation temperature 8,000 K, and adiabatic temperature rise 160 K. Heat removal is represented by γ(T−Tc). The concentration balance and heat balance are coupled through the Arrhenius rate k(T).

![Equilibrium branches and transient outcomes](../figures/16-exothermic-reactor.png)

The reduced steady energy balance is solved by locating its monotonic intervals. Linear stability is classified using the trace and determinant of the two-state Jacobian. A separately registered Chebyshev root finder and independent bracketed roots verify the equilibrium temperatures. The reaction-network mass-action rate supplies the full transient ODE; an independent BDF integration verifies trajectories.

| Cooling coefficient γ (1/s) | Equilibrium temperatures (K) | Stability |
|---:|---|---|
| 0.1 | 304.027, 334.305, 444.200 | stable, unstable, stable |
| 0.5 | 302.622, 349.184, 400.406 | stable, unstable, stable |
| 1.2 | 301.644 | stable |

At γ=0.1/s, the low and high equilibria are 304.027 K and 444.200 K; the intervening 334.305 K equilibrium is unstable. At γ=1.2/s, the fixture has one stable root near 301.644 K. The 76-point cooling sweep finds 37 three-root and 39 one-root cases. Nine dynamic trajectories agree with independent integration within 5.65×10⁻⁸ K and 2.01×10⁻¹⁰ concentration fraction.

The model assumes perfect mixing, a single irreversible reaction and constant thermal parameters. The sweep identifies the sampled transitions; very near a fold, root separation and stability are sensitive to numerical precision. It is demonstrative and does not determine safe conditions for real equipment.

[Measurements and independent formula checks](../multiphysics/README.md). AI-assisted implementation and writing; all inputs synthetic, results independently verified.
