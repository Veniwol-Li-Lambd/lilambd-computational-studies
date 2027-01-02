# High-fidelity modelling and experimental comparison

Three single-topic studies compare computed quantities with published measurements, include their assumptions, and record independent checks.

- [34 · Microchannel cold plate, 3D vs reduced](../studies/34-microchannel-3d-cht.md) · [日本語](ja/34-microchannel-3d-cht.md) · [data](cht.json)
- [35 · NASA battery discharge temperature](../studies/35-nasa-battery-temperature.md) · [日本語](ja/35-nasa-battery-temperature.md) · [data](battery.json)
- [36 · Cantilever root stiffness](../studies/36-beam-root-identification.md) · [日本語](ja/36-beam-root-identification.md) · [data](beam.json)

```sh
python highfidelity-studies/verify.py
```

Required: Python 3, NumPy, SciPy. The independent checker reconstructs a small 3D thermal fixture, compares pressure with the rectangular Fourier series, independently integrates selected battery trajectories, verifies grouped RMSE, and evaluates beam frequencies by state transfer. The source file links and SHA-256 values are documented in the derived data. Original NASA MAT files are not redistributed. Timings are individual local runs; the studies do not establish device-level qualification.
