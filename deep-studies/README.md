# Four single-topic design studies

Each of the 144 synthetic cases is available in its own study data file. The independently implemented verifier can be run by topic or over the entire set.

| Study | Data | Verification |
|---|---|---|
| Piezoelectric load design | [piezo.json](piezo.json) | python verify.py piezo |
| Vibroacoustic cavity | [acoustic.json](acoustic.json) | python verify.py acoustic |
| Groundwater tracer | [groundwater.json](groundwater.json) | python verify.py groundwater |
| Phase-change storage | [pcm.json](pcm.json) | python verify.py pcm |

Run with Python, NumPy and SciPy. The results are synthetic and the assumptions are documented separately in each article. Japanese versions are under [ja](ja/).
