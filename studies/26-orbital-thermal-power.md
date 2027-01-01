# How orbital eclipse couples battery reserve and radiator sizing

## Research question

Can a small satellite maintain its electrical load and a prescribed bus-temperature band across repeated eclipses? The design variables are solar array area, radiator area, and battery capacity. The Sun angle changes both the sunlight fraction and the heat input.

## Model and assumptions

For a circular orbit of radius a = Earth radius + altitude, period P = 2π√(a³/μ). With a cylindrical Earth shadow, the eclipse half-angle is arccos(√(a² − R²)/(a cos β)) when the argument lies below one. The eclipse is centred at the antisolar orbital phase. Each time interval integrates the exact sunlit fraction.

The bus uses a single heat capacity of 6,000 J/K, effective solar absorptance 0.75, emissivity 0.82, Earth heat input 8 W and an initial temperature of 288 K. The array converts 27% of insolation at 298.15 K, derating by 0.003/K. A 24 W base load has priority over a 25 W maximum heater with proportional gain 4 W/K below 278 K. Both battery charge and discharge use efficiency 0.95, with initial SOC 0.8. All electrical loads, conversion losses, battery losses and dumped surplus ultimately heat the lump. Radiator loss is εσA(T⁴ − 3⁴). The combined energy ledger should equal absorbed solar energy plus Earth heating minus radiation.

The 36 combinations are altitude 500 km, β = 0°, 45°, 75°, arrays 0.08/0.12/0.16 m², radiators 0.14/0.20 m², batteries 20/40 Wh. Simulate five orbits with 240 intervals per orbit, measuring temperature and SOC in the final orbit and base-load shortage over all five.

## Results

| β (deg) | Array (m²) | Radiator (m²) | Battery (Wh) | Final-orbit Tmin–Tmax (K) | Minimum SOC |
|---:|---:|---:|---:|---:|---:|
| 75 | .08 | .20 | 20 | 312.928–313.210 | 1.000 |
| 75 | .08 | .20 | 40 | 312.850–313.183 | 1.000 |

Only these two cases meet all three synthetic criteria (278–315 K in the last orbit, SOC ≥ 0.1 in that orbit, and no base-load shortage across five). The smaller battery is sufficient in the uninterrupted-light example. Increasing the array adds available electrical energy while increasing absorbed heat, which explains why increasing array area is not automatically beneficial.

![Temperature and battery histories](../figures/orbit-traces.png)

![Design cases](../figures/orbit-design.png)

The five-orbit combined-energy residual stayed below 8.85×10⁻⁹ J over the sweep. At the 0° and 75° representative cases of the 0.12 m² array, 0.20 m² radiator and 40 Wh battery, repeating with 960 steps per orbit changed temperature at common times by at most 0.02545 K and 0.00172 K, respectively. SOC changed by at most 0.001321 and 0.0000794. Independent Kepler and shadow geometry, full-battery radiation equilibrium, empty-battery load shedding, and energy balance were checked separately.

## Interpretation and limitations

This is a parametric screening model. A cold region calls for thermal capacity or heat input; a deficit calls for energy reserve; excessive temperature calls for more heat rejection. The reserve criterion covers the last orbit only, whereas the base-load criterion covers all five. The small number of feasible cases motivates expanding the radiator-area and heater policy search, or specifying an exported payload energy term. Real spacecraft have attitude and view factors, separate thermal nodes, albedo, time-varying Earth infrared, battery temperature and aging, and penumbra. Here all equipment shares one temperature and the load dissipation assumption makes the predicted thermal response configuration-dependent.

[Machine-readable measurements](../frontier-studies/orbit.json) · [Independent verification](../frontier-studies/verify.py).

Sources: [NASA Passive Thermal Control Engineering Guidebook](https://ntrs.nasa.gov/api/citations/20220006584/downloads/NASAPassiveThermalGuidebookv5%201Public.pdf), [NASA Basics of Space Flight: electrical power](https://science.nasa.gov/learn/basics-of-space-flight/chapter11-3/).

AI assisted simulation and independently checked numerical study. All inputs are synthetic.
