# 38 · Acoustic resonator: lumped formula versus a distributed Webster model

## Research question

How much accuracy does a one-dimensional distributed pressure field add to the familiar Helmholtz formula, and can an effective end correction learned from one geometry predict the other two? The source is the published glass-resonator experiment, [Experimental study into the Helmholtz resonators, Tables 1–5](https://media.neliti.com/media/publications/307991-experimental-study-into-the-helmholtz-re-b82b6f5e.pdf). Nominal volumes 250, 500 and 1000 mL, neck diameters 32, 30.5, 30.5 mm and lengths 63, 70, 180 mm are used. The source uses c=330 m/s.

## Numerical model

The lumped formula uses f=c/(2π)√(S/(V(L+δ))). In the distributed model, represent the spherical cavity by an equivalent straight chamber having the measured nominal volume and axial length equal to the reported diameter (82, 105, 125 mm). With a circular neck, solve the lossless Webster eigenproblem −(S p′)′=(ω/c)² S p using cell-centred finite volumes. Rear wall is closed and the mouth is pressure release after an added length δ=κr. This effective length approximates end radiation; no radiation resistance is solved. The distributed model retains axial pressure variation and yields higher eigenvalues. The actual sphere supports three-dimensional modes beyond this equivalent geometry.

| Resonator | Measured Hz | Uncorrected lumped Hz | Distributed 1.6r Hz | Distributed fitted Hz |
|---:|---:|---:|---:|---:|
| 1 (fit) | 306 | 375.31 | 292.29 | 306.00 |
| 2 (test) | 204 | 239.96 | 196.89 | 204.93 |
| 3 (test) | 99 | 105.81 | 96.08 | 97.91 |

The end coefficient 1.11738 was inferred only from resonator 1. Unseen fundamentals 2 and 3 differ by +0.46% and −1.10%. An uncorrected lumped model overpredicts all three. The result is conditional on the equivalent-cavity model, assumed speed of sound and nominal volume; it is not a measurement of the true radiation length.

![Fundamental frequencies and pressure shapes](../figures/38-acoustic-fundamental.png)

## Higher frequencies and independent check

A 48-case sweep (three geometries, four end corrections, four grids) resolves convergence and higher frequency changes. The finite-volume error against the independent transfer reference at 96 cells per segment is below 0.018% for the first four modes. Separate continuous pressure/area-flux transfer roots agree to 2.5e-15 relative over 48 reference frequencies; a uniform quarter-wave check uses the existing closed-tube impedance component. The higher measured spectral peaks are far less well predicted by the sequential eigenfrequencies (for example, resonator 2's second peak 1871 Hz vs 1479 Hz with the fitted end coefficient). The higher peaks need not share modal identity with the one-dimensional eigenvalues; spherical geometry, three-dimensional modes, microphone position and radiation are relevant.

![Grid and high-frequency limitations](../figures/38-acoustic-higher.png)

The model is suitable for preliminary low-frequency sizing under these assumptions. It does not establish sound absorption or transmission loss. AI assisted implementation and writing; calculations and reference checks executed. [Data and independent checker](../validation-studies/README.md).
