# Single-topic frontier multiphysics studies

Every article addresses one design question and provides measurements, plots, and independent recalculation. All scenarios are synthetic.

- [How orbital eclipse couples battery reserve and radiator sizing](../studies/26-orbital-thermal-power.md) · [日本語](ja/26-orbital-thermal-power.md) · [data](orbit.json)
- [Why voltage steps pull in a MEMS actuator before its static fold](../studies/27-mems-pullin.md) · [日本語](ja/27-mems-pullin.md) · [data](mems.json)
- [How flow and grain size change a migrating sediment bed wave](../studies/28-sediment-bed-waves.md) · [日本語](ja/28-sediment-bed-waves.md) · [data](sediment.json)
- [How liquid-film resistance limits oxygen penetration into an aggregate](../studies/29-aggregate-oxygen.md) · [日本語](ja/29-aggregate-oxygen.md) · [data](oxygen.json)

Run Python 3 with NumPy and SciPy: python verify.py [orbit|mems|sediment|oxygen|all]. The independent references are documented in each article.
