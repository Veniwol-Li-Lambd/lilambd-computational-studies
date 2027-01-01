# Focused design optimisation and identification studies

One research question per article. Synthetic case sweeps, independent references, measured limitations and figures.

- [Designing a semiconductor cold plate under thermal and pumping constraints](../studies/30-microchannel-coldplate-design.md) · [日本語](ja/30-microchannel-coldplate-design.md) · [Data](cooling.json)
- [How operating speed and damping change vibration fatigue damage](../studies/31-vibration-fatigue-spectrum.md) · [日本語](ja/31-vibration-fatigue-spectrum.md) · [Data](fatigue.json)
- [Robust multisection RF matching under fabrication and load tolerances](../studies/32-robust-rf-impedance-transformer.md) · [日本語](ja/32-robust-rf-impedance-transformer.md) · [Data](rf.json)
- [Where and when to measure a cooling slab to identify two thermal parameters](../studies/33-inverse-thermal-sensor-placement.md) · [日本語](ja/33-inverse-thermal-sensor-placement.md) · [Data](inverse.json)

Independent reproducibility: run python verify.py all with Python, NumPy, SciPy. Use one thread for BLAS. The cooling reference additionally compares a published external hydraulic experiment.
