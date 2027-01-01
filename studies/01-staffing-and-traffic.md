# 01 · A full-day capacity plan under shifting demand

**Question.** Which of eight staffing and road-capacity plans meets a three-minute service-start SLA across four demand cases, at the lowest declared cost?

This is a fully synthetic, deterministic operations study. Each day has 24 hourly demand bins. The four cases are normal (391 jobs), morning surge (429 jobs), evening surge (435 jobs), slow service (391 jobs). The normal and slow-service cases have the same hourly arrival counts. Service durations are seeded integer seconds; a slow-service case adds 80 seconds to every job. The road model uses hourly piecewise-constant fluid inflow rates.

![Demand profiles and cost-SLA tradeoff](../figures/queue-capacity.png)

## Result

The first six plans failed at least one hard threshold, so two higher-capacity candidates were added while keeping the targets fixed. The least-cost feasible plan among eight was **extended at 2,926 illustrative cost units/day**. It uses four staff per eight-hour shift, one additional staff member during each peak window, and a road service capacity of 0.3125 vehicles/s (1,125 vehicles/hour). Two plans passed all targets.

| Demand case | Jobs starting within 180 s | Peak road backlog (vehicles) | Final backlog | Delay (vehicle·s) |
|---|---:|---:|---:|---:|
| normal | 99.74% | 0.00 | 0.00 | 0.00 |
| morning surge | 98.83% | 0.00 | 0.00 | 0.00 |
| evening surge | 98.16% | 56.25 | 0.00 | 322,159.09 |
| slow service | 96.68% | 0.00 | 0.00 | 0.00 |

The conditions were a minimum 90% service-start SLA, zero unserved jobs and overtime, a peak road backlog of at most 180 vehicles, zero remaining vehicles and at most 2,000,000 vehicle-seconds of delay.

## Calculation and independent verification

FCFS dispatch respects staff work intervals, exact job durations and tie-breaking. For traffic, net cumulative inflow minus capacity is reflected at zero; if a queue clears within an interval its integral is evaluated before the clearance time. The reference uses a separate exhaustive scan over work intervals and exact rational arithmetic for the reflected fluid trajectory.

Across **32 plan–demand combinations**, all 192 reported values (SLA, unserved, overtime, peak, final, delay) matched the independent arithmetic to the recorded precision. Maximum absolute observed error was zero for all six metrics. Deliberately undersized staffing/road capacity and a complete outage of road capacity both produced no feasible plan.

Median integrated-system execution time was **0.042 s** over three repeat runs; the narrower independent reference took 0.025 s. These are local timing observations.

## Scope

The road model is aggregate and continuous. It does not model individual vehicles, junction spillback, traffic signals, physical safety or stochastic demand beyond the supplied cases. The costs are assumed illustrative units, so the feasible selection is conditional on these inputs.

Run the independent experiment from the repository root using `python reference.py`. The per-plan metrics are in [queue_comparison.csv](../queue_comparison.csv) and the full measurements in [benchmark_results.json](../benchmark_results.json).
