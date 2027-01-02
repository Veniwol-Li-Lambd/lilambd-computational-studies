# Experimental discrepancy and held-out validation

- [37 · Thermoviscous pressure loss](../studies/37-microchannel-pressure-viscosity.md) · [日本語](ja/37-microchannel-pressure-viscosity.md) · [data](pressure.json)
- [38 · Acoustic resonator](../studies/38-acoustic-resonator-distributed.md) · [日本語](ja/38-acoustic-resonator-distributed.md) · [data](acoustic.json)
- [39 · Single-diode PV](../studies/39-pv-diode-holdout.md) · [日本語](ja/39-pv-diode-holdout.md) · [data](pv.json)

```sh
python validation-studies/verify.py
```

Requires NumPy and SciPy. Independent graph incidence assembly recomputes 192 thermoviscous duct sections using the saved computed [temperature field fixture](field_fixtures.json). A separate continuous two-state transfer function recovers 48 acoustic reference modes. An implicit monotonic root independently reproduces all PV predictions and held-out errors in 18 model/fold combinations. Published experimental values are attributed to their sources; the numerical results document assumptions and model discrepancies.
