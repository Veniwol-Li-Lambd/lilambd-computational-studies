# Ventilation, wall conduction and cooling-coil humidity equilibrium

![Humidity and thermal load](../figures/21-hvac-moisture.png)

For a synthetic single-zone room, hold indoor dry-bulb temperature at 24°C, solve steady heat conduction across two wall layers, mix outdoor and recirculated dry air, then calculate a wet coil with apparatus dew point and bypass factor. Solve the moisture balance and calculate the ideal sensible trim/reheat needed to maintain temperature. The coil total is the air-side enthalpy decrease, and the plotted thermal-load sum includes positive reheat.

Outdoor conditions 36°C / 80% RH; internal moisture generation 0.0005 kg/s; total dry-air flow 0.6 kg/s; bypass factor 0.15.

| Outdoor air fraction | Coil dew point | Room RH | Coil air-side load |
|---|---:|---:|---:|
| 20% | 8°C | 45% | 17.67 kW |
| 20% | 12°C | 56% | 15.01 kW |
| 20% | 16°C | 69% | 12.16 kW |
| 80% | 8°C | 56% | 39.42 kW |
| 80% | 12°C | 66% | 35.14 kW |
| 80% | 16°C | 78% | 30.26 kW |

In this particular case, an example 60% RH target requires 12°C coil dew point or colder with 20% outdoor air, and 8°C with 80% outdoor air. Airflow requirements must be supplied independently; the model does not prescribe minimum ventilation. The sweep includes 81 combinations of outdoor state, outdoor-air fraction, apparatus dew point and moisture source. The humidity equilibrium is verified against a closed-form piecewise algebraic balance, wall heat against series thermal resistance, and four moist-air states against the existing EnergyPlus psychrometric API.

**Assumptions:** steady-state single-zone, well-mixed air, dry-air mass conservation, fixed temperature through an ideal sensible controller; ideal coil bypass, no droplets, no condensate sensible draw-off, and no compressor COP or annual load claims.

**Reference:** [EnergyPlus Engineering Reference](https://energyplus.net/assets/nrel_custom/pdfs/pdfs_v24.2.0/EngineeringReference.pdf). [Data and independent verification](../coupled-design/). AI assisted implementation and writing; calculations were executed and independently checked.
