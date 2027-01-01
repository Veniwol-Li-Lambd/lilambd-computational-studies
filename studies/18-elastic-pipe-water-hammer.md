# Elastic-pipe water hammer: closure time and wall strain

![Pressure waves and closure duration](../figures/18-water-hammer.png)

A 250 m uniform pipe with 150 mm inner diameter, 7 mm wall, 0.012 m³/s initial demand and 180 m reservoir head is a synthetic fixture for comparing valve closure strategies. First solve a steady Darcy network. Then superpose a linear, lossless pressure/velocity transient using the Korteweg wave speed and characteristics on a CFL=1 mesh. Compute incremental and total thin-wall hoop stress and strain. This is an idealized perturbation about the steady operating point.

| Wall modulus | Wave speed | Rapid closure pressure rise | Closure in 4 round trips |
|---|---:|---:|---:|
| 3 GPa | 363.16 m/s | 246.117 kPa | 61.529 kPa |
| 200 GPa | 1335.63 m/s | 905.162 kPa | 226.291 kPa |

Across 18 runs (two moduli, three closure durations and three meshes), valve histories agree with an independently evaluated delay-series solution within 1.29 × 10⁻⁹ Pa. For the stiff wall, the total peak hoop stress changes from 28.497 MPa to 21.223 MPa when closure is extended to four round-trip times. The more flexible wall gives smaller pressure rise but larger elastic strain.

**Assumptions:** a single thin, linearly elastic pipe, ideal restraint coefficient of one, reservoir pressure fixed, prescribed velocity ramp, steady friction accounted for only in the base state. No transient friction, vapor formation, pipe support dynamics, or pressure-rating verdict. All values are synthetic.

**Reference:** [Korteweg and ideal water hammer equations](https://pure.tue.nl/ws/files/2418153/625359.pdf). [Reproducible verification and arrays](../coupled-design/). AI assisted implementation and writing; the calculations were executed and independently checked.
