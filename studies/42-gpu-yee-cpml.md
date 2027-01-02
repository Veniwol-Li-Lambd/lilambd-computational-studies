# GPU Yee FDTD: 512 million-cell fields and CPML absorption

## Research question

How much three-dimensional numerical work fits on a 16 GiB mobile workstation GPU, and how closely does the implementation agree with independent numerical references?

## Numerical method

The Yee staggered-grid scheme alternates magnetic and electric curl updates. Vacuum Courant number must not exceed 1/√3 on a cubic grid. A CuPy port of an existing CPML kernel additionally evolves auxiliary absorbing-boundary fields and non-dispersive dielectric permittivity. [Method reference](https://doi.org/10.1109/TAP.1966.1138693).

## Matched CPU and GPU tests

NVIDIA RTX A4500 Laptop GPU (16 GiB), CUDA 12.9, CuPy 14.3.0, float32. CPU: Numba, four threads; CPML uses the existing vectorized NumPy reference. Warm-up/JIT excluded. Resident wall time includes solver buffer setup and validation and synchronizes completion. Transfer-inclusive ratio uses the sum of median GPU wall, upload and download components. Large grids have GPU-only timings and only a few updates; no CPU speedup is inferred. All fields are synthetic or analytic, and GPU utilization is sampled.

| Grid | Steps | CPU s | GPU s | Resident × | Transfer-inclusive × | Max abs difference |
|---|---:|---:|---:|---:|---:|---:|
| 32×32×32 | 60 | 0.017257 | 0.0050233 | 3.44 | 2.55 | 0 |
| 64×64×64 | 40 | 0.17611 | 0.0032136 | 54.80 | 19.75 | 0 |
| 96×96×96 | 30 | 0.18506 | 0.011863 | 15.60 | 5.22 | 0 |
| 128×128×128 | 20 | 0.73688 | 0.079098 | 9.32 | 5.50 | 0 |
| 192×192×192 | 10 | 1.2202 | 0.014039 | 86.92 | 7.92 | 0 |
| 256×256×256 | 6 | 3.1784 | 0.048197 | 65.95 | 1.61 | 0 |

## GPU-only scaling

| Grid | Cells | Steps | GPU wall s | Pool GiB | Sampled GPU utilization |
|---|---:|---:|---:|---:|---:|
| 384×384×384 | 56,623,104 | 12 | 0.1733 | 1.266 | 26.0% |
| 512×512×512 | 134,217,728 | 8 | 0.23872 | 3.000 | 99.0% |
| 768×768×768 | 452,984,832 | 5 | 0.58056 | 10.125 | 100.0% |
| 800×800×800 | 512,000,000 | 4 | 0.45097 | 11.444 | 100.0% |


### Dielectric CPML comparison

| Grid | Steps | CPU s | GPU s | Resident × | Transfer-inclusive × | Max abs difference |
|---|---:|---:|---:|---:|---:|---:|
| 32×32×32 | 10 | 0.013196 | 0.0016861 | 7.83 | 5.80 | 1.79e-07 |
| 64×64×64 | 8 | 0.26032 | 0.0040693 | 63.97 | 35.73 | 1.79e-07 |
| 96×96×96 | 6 | 0.60825 | 0.0088733 | 68.55 | 33.63 | 1.19e-07 |
| 128×128×128 | 4 | 1.0056 | 0.040128 | 25.06 | 13.39 | 5.96e-08 |

| Grid | Cells | Steps | GPU wall s | Pool GiB | Sampled GPU utilization |
|---|---:|---:|---:|---:|---:|
| 256×256×256 | 16,777,216 | 8 | 0.2483 | 1.454 | 28.0% |
| 384×384×384 | 56,623,104 | 6 | 0.63795 | 4.907 | 100.0% |
| 512×512×512 | 134,217,728 | 3 | 1.0735 | 11.631 | 100.0% |

![Measured performance](../figures/42-gpu-yee-cpml-speed.png)

## Independent verification

For 64³ and 160 steps, the discrete plane-wave reference differs by 5.37e-7 maximum absolute; relative energy difference 2.10e-8. Numerical phase velocity/c is 0.976697, 0.994327, 0.998591 at 16/32/64. An independent 1D reduction matches the 520-step CPML/periodic pulse traces within 3.67e-7. Late probe peaks 4.97e-6 vs 0.999284 give −106.07 dB in this particular normal-incidence pulse test.

![Independent verification and transient behavior](../figures/42-gpu-yee-cpml-validation.png)

The downloadable verification script recomputes small CPU or optional GPU fixtures using independently written array operations and checks the arithmetic of the saved speed records. The optimized timing kernels were run locally. The fixtures permit independent accuracy checks without the optimized kernels.

## Scope

Periodic vacuum and CPML dielectric cases are distinct models. CPML supports positive non-dispersive relative permittivity ≥1. The pulse test does not measure reflection for every angle, frequency or material.

## Reproduction material

[Raw measurements](../gpu-studies/maxwell.json) · [Verification script](../gpu-studies/verify.py) · [Independent results](../gpu-studies/independent_results.json) · [Environment](../gpu-studies/gpu_environment.json) · [CPML measurements](../gpu-studies/cpml.json). [Long trajectories](../gpu-studies/trajectories_results.json).

AI assisted numerical implementation and review. Hardware timings are actual workstation measurements; no physical experiment is claimed.
