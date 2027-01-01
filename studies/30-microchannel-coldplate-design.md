# Designing a semiconductor cold plate under thermal and pumping constraints

## Research question

For a compact liquid-cooled semiconductor cold plate, which channel geometry minimizes the worst temperature, and which minimizes ideal pumping power while satisfying the same thermal limit? Localised heating changes this choice. I compare two hotspot locations and uncertainty in the prescribed heat-transfer coefficient rather than designing only for a spatially uniform load.

## Model and design space

A synthetic 18 × 35 mm copper-like thin plate, thickness 1 mm and conductivity 300 W/(m K), receives a total of 100 W. The coolant has density 997 kg/m³, heat capacity 4180 J/(kg K), conductivity 0.6 W/(m K), viscosity 0.89 mPa s and inlet temperature 298 K. The parallel rectangular ducts share inlet and outlet pressures.

For smaller side b and longer side a, fully developed Newtonian laminar flow has conductance Q/Δp = ab³/(12μL) [1−192b/(π⁵a) Σodd tanh(nπa/(2b))/n⁵]. Parallel branches allocate flow according to this conductance. The model rejects Reynolds numbers over 1800. Heat-transfer coefficient is h=Nu kf/Dh with Dh=2ab/(a+b). For each axial segment with constant plate temperature, the coolant outlet is Tsolid+(Tin−Tsolid) exp(−UA/C), where C=ρcpQ. Between solid cells the plate conducts in both axial and transverse directions. The coupled linear system conserves heat and imposes insulated outer plate boundaries.

The hotspot is a fractional-coordinate Gaussian on a 45% uniform baseline: the other 55% of power peaks near the downstream centre or the side edge. Each design is tested for both layouts and Nu=3.2, 4.0 and 4.8. The first 81 candidates use 6, 10 and 14 ducts, 0.4–1 mm height, width/pitch 0.4–0.7, and 0.15–0.45 L/min. A second search adds 24 candidates at 18 or 22 ducts, heights 0.3/0.4 mm, fractions 0.6/0.7, flows 0.45/0.6/0.75 L/min. Fin thickness must be at least 0.15 mm. The synthetic constraints are worst plate temperature ≤345 K, pressure drop ≤45 kPa and ideal hydraulic power ≤0.5 W. The 24-cell screening is followed by 19 refined 48-cell geometries, including hot-edge grading that redistributes channel width by ±15% of the local width scale.

## Results

25 of the 105 screened geometries met all three constraints. Two selected refined candidates are:

| Goal | Channels | Height | Width fraction | Flow | Worst T | Δp | Ideal pump |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lowest T | 22 | 0.3 mm | .7 | .75 L/min | 332.196 K | 20.447 kPa | .255584 W |
| Lowest pump | 14 | 0.4 mm | .7 | .45 L/min | 343.676 K | 4.825 kPa | .036191 W |

Both use width grading 0.15. The colder design reduces its worst temperature by 11.480 K for 7.06 times the ideal pumping power. The equal-width geometry at the same 22 channels, 0.3 mm height and 0.75 L/min gave 332.925 K in the coarse screening. Grading and refinement together give about 0.73 K lower peak; grid differences should be accounted for before attributing the whole reduction to grading.

![Thermal-pumping design trade-off](../figures/coldplate-pareto.png)

![Temperature distributions](../figures/coldplate-hotspots.png)

## Verification and external comparison

Replaying all 105 nominal and 19 refined designs (744 thermal scenarios) with independent dense elimination gives a maximum absolute reported temperature/pressure difference of 7.28×10⁻¹² in the respective units; relative energy conservation residual in the coarse sweep is below 1.74×10⁻¹⁴. The existing NTU heat-exchanger limit agrees with individual segment heat transfer to 7.17×10⁻¹² W. At the two selected geometries, refining 48 to 96 axial cells changes the maximum by at most 0.01243 K.

An external experiment reports a nominal square channel 50 µm × 50 µm × 40 mm at water viscosity 1.0016 mPa s. Its analytical resistance is 506.7 mbar h/mL, and two measured results are 507.8 and 513.6 mbar h/mL. Our calculated resistance is 506.661 mbar h/mL, differing from the measurements by 0.22% and 1.35%, within their reported expanded uncertainties of 7.2% and 6.1%. This validation concerns hydraulic resistance in the referenced low-flow test channel. The 100 W thermal design remains synthetic. [Published experimental comparison](https://www.mdpi.com/2673-8244/6/4/90).

## Design interpretation and limitations

The discrete search supports early screening of channel pitch and pumping constraints; the best points are within the chosen grid and refined subset. The fully developed approximation omits entrance effects and manifold losses, which may be important near the high-flow candidates. The plate is a thin, single-temperature-through-thickness network with ideal fluid contact; actual junction temperature also depends on die attach, thermal interface material, flow maldistribution, developing heat transfer and three-dimensional conduction. Nu variation is a scenario test, not a calibrated correlation. Ideal hydraulic power excludes pump efficiency. Extension to conjugate CFD and measured thermal resistance should precede a device-specific design.

[Data](../design-studies/cooling.json) · [Independent recalculation](../design-studies/verify.py). Background: [pressure drop in microchannel heat sinks](https://pmc.ncbi.nlm.nih.gov/articles/PMC6413217/), [developing laminar heat transfer](https://www.sciencedirect.com/science/article/pii/S0017931006001311).

AI assisted computation and writing, independently verified; design and measurement fixtures are synthetic unless the cited external hydraulic experiment is explicitly identified.
