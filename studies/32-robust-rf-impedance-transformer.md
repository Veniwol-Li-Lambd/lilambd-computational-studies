# Robust multisection RF matching under fabrication and load tolerances

## Research question

Does adding transmission-line transformer sections improve usable impedance matching when characteristic impedance, electrical length and load resistance vary? The optimisation compares worst reflected power and minimum delivered power, because additional lossy sections can improve matching while reducing delivered energy.

## Model and search

A 50 Ω source drives a nominal 100 Ω load at 1 GHz. Each TEM-like synthetic line has real positive characteristic impedance Z, propagation speed 2×10⁸ m/s, attenuation 0.45 Np/m, and electrical length factor 0.9/1.0/1.1 times its nominal quarter wavelength 0.05 m. The ABCD matrix has elements A=D=cosh(γl), B=Z sinh(γl), C=sinh(γl)/Z with γ=attenuation+i2πf/v. Cascading sections gives input reflection and power-normalized transmission. Passivity requires reflected + delivered + absorbed power = 1.

The discrete 156 candidates have one, two or three sections, impedances 52–95 Ω as appropriate for section count. For each candidate, 12 corners combine common impedance offset ±3%, common length offset ±3%, and load 85, 100 or 115 Ω. All corners share the same sign across sections; independent per-section tolerances are outside this search. Evaluate 161 frequency points over 0.6–1.4 GHz. Within 0.8–1.2 GHz, minimise maximum reflected power subject to minimum delivered power ≥0.8. Also calculate the connected common band containing 1 GHz for reflected power ≤0.1 and delivered power ≥0.8. Selected candidates are re-evaluated at 641 frequencies.

## Results

| Count | Characteristic impedances (Ω) | Length factor | Worst reflected | Minimum delivered |
|---:|---|---:|---:|---:|
| 1 | 70.711 | 1.0 | 2.857% | 92.186% |
| 2 | 60, 80 | 1.1 | 1.429% | 88.735% |
| 3 | 57, 70, 87 | 1.1 | 1.073% | 84.631% |

The three-section candidate has the smallest worst reflection in the examined set. The one-section candidate retains about 7.55 percentage points more delivered power in the target band. All selected candidates meet the common-band thresholds over the entire evaluated 0.6–1.4 GHz span; the true band may extend beyond the sampled span.

![Worst corner power spectra](../figures/rf-corners.png)

![Matching and transmission trade-off](../figures/rf-tradeoff.png)

## Verification

Each cascade is checked against the independent backward impedance recursion and forward voltage transfer. Across the final three candidates, the maximum reflected/delivered power difference is 3.00×10⁻¹⁵, and the public replay for all 156 candidates plus 3 fine-grid candidates gives 1.78×10⁻¹⁵. The maximum power-balance residual across the candidate sweep is 1.12×10⁻¹⁶. The existing common-threshold interpolation was tested separately, including connected-band boundaries and empty bands. Exact quarter-wave transformation, matched lossy lines, reciprocity and rejection of invalid parameters were checked in the core.

## Design interpretation and limits

The result illustrates a discrete, tolerance-aware electrical design choice. With a stricter delivered-power criterion a different candidate may be preferred, even though it reflects more. The per-section loss coefficient, velocity and characteristic impedance are independent synthetic inputs. Real microstrip geometry couples those quantities through materials, conductors and fabrication; connector parasitics, frequency dispersion and radiation are omitted. Exact robust optimisation over continuous tolerances, independent section-level variations and network analyser measurements remain separate tasks.

[Data](../design-studies/rf.json) · [Independent recalculation](../design-studies/verify.py). References: [transmission-line models](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_II_-_Transmission_Lines_%28Steer%29/02%253A_Transmission_Lines/2.07%253A_Models_of_Transmission_Lines), [lossy terminated lines](https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Electronics/Microwave_and_RF_Design_II_-_Transmission_Lines_%28Steer%29/02%253A_Transmission_Lines/2.05%253A_The_Lossy_Terminated_Line).

AI assisted computation and writing, independently verified; design and measurement fixtures are synthetic unless the cited external hydraulic experiment is explicitly identified.
