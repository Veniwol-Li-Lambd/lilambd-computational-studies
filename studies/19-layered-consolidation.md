# Layered saturated soil: staged loading, drainage and settlement

![Consolidation and pore pressure](../figures/19-layered-consolidation.png)

Compare three synthetic 4 m soil columns under 75 kPa initial load and an additional 25 kPa after day 90. Use a conservative one-dimensional pressure diffusion equation with layer-specific compressibility and hydraulic conductivity and harmonic face resistance. Settlement is the integrated effective-stress increment times local compressibility. A separate existing heat-conduction solver checks the same diffusion equation through thermal analogy.

| Profile | One-sided drainage: time to 90% | Two-sided drainage: time to 90% |
|---|---:|---:|
| Uniform | 30.82 days | 7.71 days |
| Low-permeability upper layer | 147.28 days | 26.36 days |
| Low-permeability lower layer | 102.81 days | 26.36 days |

The 90% times refer to a single 75 kPa increment. In the staged calculation, at day 90 immediately before the second load, single-drain settlement is 104.47 mm for the slow upper layer and 117.74 mm for the slow lower layer, even though the two layered columns have the same final compressibility. Double drainage removes the orientation difference. At 730 days, staged settlement tends to 160 mm for uniform soil and 180 mm for the layered soils.

The 18 cases span three profiles, one/two drains and three grids. The 90-day settlement difference against the separately executed heat solver is within 2.97 × 10⁻⁸ m. The homogeneous case is compared with the Terzaghi series and the water outflow with storage change.

**Assumptions:** small strain, saturated 1-D primary consolidation, fixed hydraulic conductivity and compressibility, step loading, ideal drained and impermeable boundaries. No secondary compression, lateral strain, or site-specific engineering conclusion.

**Reference:** [NPTEL/IIT Guwahati: one-dimensional consolidation](https://archive.nptel.ac.in/content/storage2/courses/105103097/web/chap8final/s6.htm). [Data and independent verification](../coupled-design/). AI assisted implementation and writing; calculations were executed and independently checked.
