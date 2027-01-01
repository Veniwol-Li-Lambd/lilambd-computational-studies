# 02 · Sensor placement with occlusion and a single-device outage

**Question.** What is the least-cost sensor configuration that keeps the observation probability above 90% at all specified target centres for an entire day, even when any one installed sensor is unavailable?

The fictional warehouse has a 31 × 14 grid with 1 m cells, four sealed rooms, 48 target centres, 12 candidate sensors, and six four-hour operating intervals. Candidate costs and independent conditional detection probabilities are specified in the reproducible fixture. All positions and values are synthetic.

![Warehouse target cells and selected sensors](../figures/sensor-placement.png)

## Result

The minimum-cost feasible design installs **8 sensors** for **6,620 illustrative cost units**. Without the single-device outage condition the least-cost design costs 3,010 units. The eight devices are sufficient for all 48 specified centres, in normal operation and under each individual full-period device outage.

| Performance measure | Observed |
|---|---:|
| Minimum conditional probability over examined point/interval/outage combinations | 94.0% |
| Minimum continuous qualified visibility | 24 h |
| Maximum blind interval | 0 s |
| Independent geometry comparisons | 576 / 576 |
| Full-space reference enumeration | 4,096 subsets |

## Calculation and independent verification

A closed-wall line-of-sight check constructs the candidate-to-target incidence graph. Its four connected components give independent subproblems; no candidate observes targets in two different rooms. The cost is additive, so the sum of independently optimal local configurations is globally optimal within the declared candidate set. Conditional detection probability for at least one detection is calculated from the product of individual non-detection probabilities in the independent reference.

A separate exhaustive enumeration of all 2^12 candidate subsets, with explicit outages and six intervals, selected the same eight sensors at the same cost. The reference exploits the fixture's full-height room walls for a separate geometry oracle. Three deliberately broken cases were classified correctly: a budget one unit below the minimum, a missing observation room, and one scheduled sensor outage that removes the required redundancy.

Median integrated-system runtime was **0.328 s** over three repeated runs. The fixture-specific exhaustive reference took 0.084 s; the integrated timing includes explicit grid geometry and per-target exposure calculations.

## Scope

The result assumes fixed geometry, specified centre points, known candidate positions and conditional independence. Common power, weather, network or correlated sensing failures require separate modeling. The calculation does not certify an entire physical installation or coverage of every spatial point. If the incidence graph is connected beyond the supported local search size, the method returns an unsupported case rather than a spurious optimum.

Run the independent fixture with `python reference.py`. The [results](../benchmark_results.json) include selected identifiers, costs, exact comparison counts and fault outcomes.
