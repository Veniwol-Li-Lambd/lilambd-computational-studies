# 04 · Kinematic traffic waves and conservation

**Question.** Can a discrete traffic model reproduce both directions of shock propagation and a triangular-flux rarefaction without artificially smearing the fronts?

The experiment uses a homogeneous 6 km fictional road, a triangular fundamental diagram with free speed 15 m/s, backward-wave magnitude 3 m/s, jam density 0.15 vehicle/m, and a single initial density discontinuity at the road centre. Three initial states are simulated for 60 s on 100, 200, 400 and 800 cells. Only the central 3 km are compared with the infinite-road solution to exclude outer-boundary influence.

![Exact and numerical traffic waves](../figures/04-traffic-waves.png)

## Conservation law

The LWR model satisfies ∂ρ/∂t + ∂q(ρ)/∂x = 0, with q(ρ) = min(vρ, w(ρ_j−ρ)). The critical density is 25 vehicles/km. A shock between two states travels at (q_R−q_L)/(ρ_R−ρ_L). A decreasing density jump across the triangular peak resolves into two contacts at −w and v, with the critical density between them. See the [FHWA Traffic Flow Theory chapter on continuum models](https://www.fhwa.dot.gov/publications/research/operations/tft/chap5.pdf).

| Initial state (vehicles/km) | Wave speed(s) m/s | Front positions at 60 s |
|---|---|---|
| 15 → 100 | −0.882353 | −52.941 m |
| 8 → 55 | +3.510638 | +210.638 m |
| 100 → 15 | −3, +15 | −180 m, +900 m |

## Measured verification

Across 12 simulations and 2,250 independently integrated reference cell values, the largest analytic-reference discrepancy was 7.078e-16 vehicle/m. The maximum numerical-versus-analytic cell error was 4.296e-14 vehicle/m. The largest interior L1 count error was 9.719e-13 vehicles; total finite-road vehicle conservation residual was at most 4.547e-12 vehicles.

The variational lattice is aligned to the two characteristic velocities, so this single-jump, triangular-flux fixture is at floating-point rounding scale across grids. Smaller errors are not evidence of a general higher-order rate for arbitrary flux functions. The three-run median for all 12 simulations was 0.032 s, after an initial JIT warm-up of 1.711 s.

The reference integrates piecewise constant entropy states over every published cell. The [reference implementation and results](../advanced/) permit independent recomputation.

## Scope

There is no physical traffic controller, acceleration model, multilane interaction, ramps or nontriangular calibrated flux in this demonstration. The density is a continuum model and does not certify roadway safety.
