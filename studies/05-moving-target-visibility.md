# 05 · Continuous occlusion and multi-observer visibility

**Question.** How long can a moving target be seen simultaneously by five of seven observers when fixed finite walls block the sight lines?

The synthetic point moves 40 m at 1 m/s, past four opaque wall segments. The observers and walls are fixed in a two-dimensional plane. A wall is closed, so touching an endpoint at an isolated instant counts as occlusion.

![Geometry and exact visibility timeline](../figures/05-moving-visibility.png)

## Result

| Requirement | Qualified duration | Longest blind run |
|---|---:|---:|
| 1 visible | 40 s | 0 s |
| 2 visible | 40 s | 0 s |
| 3 visible | 40 s | 0 s |
| 4 visible | 38 s | 2 s |
| 5 visible | 29 s | 3 s |
| 6 visible | 7 s | 27 s |
| 7 visible | 0 s | 40 s |

With the required five observers the route is qualified for **29 of 40 seconds (72.5%)**, and contains seven blind runs, the longest lasting 3 s. Uniform 4 s midpoint sampling reported only 16 s qualified, an error of −13 s; 2 s sampling returned 28 s. The 1 s and finer sampled durations happen to agree on this fixture.

A separate tangent-contact example is visible for the full 4 s in a duration measure, but its longest uninterrupted visible run is only 2 s. Interval-only exposure accounting would merge the two runs and report 4 s. This is why the individual closed event times are preserved.

## Calculation and verification

For each observer the segment intersection events partition the time domain into open intervals and singleton times. Per-sensor closed occlusion intervals are unioned before a simultaneous visibility-count sweep. The reference uses a separate exact-rational projection onto vertical wall lines, followed by direct interval/event counting. It matched all 16 events and 15 open intervals in the five-observer case, all seven threshold variants, and the durations under reversed motion and doubled speed. The positive-duration exposure cross-check had zero residual.

The median integrated calculation time across three repeats was 0.033 s. The independent projection is available in [reference.py](../advanced/reference.py). The [results](../advanced/results.json) retain all event times, per-sensor closed intervals and sample-grid errors.

## Scope

The model covers fixed thin walls, point observers, a point target and straight-line motion. Sensor range, beam shape, diffraction, reflections, weather and localization uncertainty would be separate models.
