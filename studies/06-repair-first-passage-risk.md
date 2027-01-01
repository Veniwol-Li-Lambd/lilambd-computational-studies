# 06 · First-passage risk in a repairable computing fleet

**Question.** How much does adding repair capacity change the chance that three or more of twelve service units are down at any time in a 72-hour interval?

Machines fail independently with exponential up-times. Repair is exponential, and a finite crew repairs at most one unit per person concurrently. The state i is the number down. The birth and death rates are (12−i)λ and min(i,c)μ. The two fictional demand cases use normal λ=0.008/h, μ=0.5/h and stressed λ=0.015/h, μ=0.4/h. The fleet starts fully available.

![First-passage risk and hypothetical mitigation](../figures/06-repair-risk.png)

## Result

The design constraints are at most 20% probability of ever reaching three down within 72 h and at most 3% endpoint risk across the reported horizons. Four staffing levels cost 900 illustrative units each per crew member.

| Repairers | Stress endpoint risk at 72 h | Stress ever risk | Ever risk with hypothetical λ=0.010/h |
|---|---:|---:|---:|
| 1 | 5.896% | 57.345% | 27.501% |
| 2 | 1.333% | 40.524% | 16.993% |
| 3 | 0.839% | 40.524% | 16.993% |
| 4 | 0.814% | 40.524% | 16.993% |

No crew-only candidate met the first-passage limit. Moving from one to two repairers reduces stress first-passage risk, but adding a third or fourth cannot affect the transition rates in states 0, 1 and 2, before the first entry into state 3. Their endpoint risks still improve.

If preventive work hypothetically lowers the stress failure rate to 0.010/h while retaining μ=0.4/h, two repairers meet both limits, at 1,800 staffing cost units. The feasibility is conditional on the assumed rate improvement; preventive-work cost and its field effectiveness are unmeasured.

## Method and independent verification

Uniformization evaluates the transient distribution as a Poisson mixture. A second chain absorbs on first entry to the threshold, so its absorbed mass directly measures the probability of ever entering the unsafe state. Steady-state availability is also computed. The independent reference builds the generator and its absorbing variant, evaluates matrix exponentials, then solves the stationary global balance equations. See [Columbia University CTMC notes](https://www.columbia.edu/~ww2040/3106F12/CTMCchapter121906.pdf) and [SciPy matrix exponential documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.expm.html).

Over 1,056 comparisons, the maximum absolute transient difference was 6.122e-11, and maximum stationary difference was 5.967e-16. The median evaluation of the baseline eight plan/scenario combinations was 0.029 s. Uniformization's reported tail bound covers Poisson series truncation; floating-point propagation has additional rounding error.

## Scope

This model uses independent, homogeneous exponential failure/repair times. It omits common-cause outages, time-varying loads, nonexponential repair, shared dependency failures and actual service-level measurements. The inputs are fictional. The model supports a conditional design decision; production evidence would be needed to establish an actual service guarantee.
