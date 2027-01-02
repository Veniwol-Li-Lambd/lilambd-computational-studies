# GPU heat conduction across heterogeneous media: one billion cells

## Research question

How much three-dimensional numerical work fits on a 16 GiB mobile workstation GPU, and how closely does the implementation agree with independent numerical references?

## Numerical method

Conservative finite-volume explicit diffusion uses harmonic conductivity at material faces: k_face=2 k_i k_j/(k_i+k_j). Adjacent cells exchange equal and opposite heat increments, with a step-size stability restriction. The uniform special case is a seven-point stencil. [Method reference](https://sep.stanford.edu/sep/prof/iei2/40_02.pdf).

## Matched CPU and GPU tests

NVIDIA RTX A4500 Laptop GPU (16 GiB), CUDA 12.9, CuPy 14.3.0, float32. CPU: Numba, four threads; CPML uses the existing vectorized NumPy reference. Warm-up/JIT excluded. Resident wall time includes solver buffer setup and validation and synchronizes completion. Transfer-inclusive ratio uses the sum of median GPU wall, upload and download components. Large grids have GPU-only timings and only a few updates; no CPU speedup is inferred. All fields are synthetic or analytic, and GPU utilization is sampled.

| Grid | Steps | CPU s | GPU s | Resident × | Transfer-inclusive × | Max abs difference |
|---|---:|---:|---:|---:|---:|---:|
| 32×32×32 | 80 | 0.032548 | 0.003632 | 8.96 | 7.16 | 8.85e-09 |
| 64×64×64 | 50 | 0.21606 | 0.0094482 | 22.87 | 15.42 | 5.96e-08 |
| 96×96×96 | 30 | 0.96832 | 0.032572 | 29.73 | 21.00 | 5.96e-08 |
| 128×128×128 | 24 | 1.1962 | 0.046029 | 25.99 | 19.21 | 5.96e-08 |
| 192×192×192 | 12 | 1.958 | 0.074355 | 26.33 | 16.37 | 5.96e-08 |
| 256×256×256 | 8 | 2.2517 | 0.068552 | 32.85 | 14.10 | 5.96e-08 |

## GPU-only scaling

| Grid | Cells | Steps | GPU wall s | Pool GiB | Sampled GPU utilization |
|---|---:|---:|---:|---:|---:|
| 384×384×384 | 56,623,104 | 12 | 0.19771 | 0.633 | 20.0% |
| 512×512×512 | 134,217,728 | 8 | 0.078882 | 1.000 | 56.0% |
| 768×768×768 | 452,984,832 | 5 | 0.40623 | 5.063 | 73.0% |
| 1008×1008×1008 | 1,024,192,512 | 3 | 0.84885 | 11.446 | 99.0% |


![Measured performance](../figures/41-gpu-heterogeneous-heat-speed.png)

## Independent verification

Uniform Fourier decay agrees with the discrete amplification factor to 9.3e-9 in amplitude. Continuous absolute errors at 16/32/64 cells are 0.01065, 0.0026008, 0.0006465. A separate 128³ heterogeneous transient ran 512 steps; total heat changed from 3401.915739 to 3401.915791 (1.51e-8 relative). Peak temperature fell 0.99653 → 0.31053.

![Independent verification and transient behavior](../figures/41-gpu-heterogeneous-heat-validation.png)

The downloadable verification script recomputes small CPU or optional GPU fixtures using independently written array operations and checks the arithmetic of the saved speed records. The optimized timing kernels were run locally. The fixtures permit independent accuracy checks without the optimized kernels.

## Scope

Periodic faces, positive isotropic conductivity and equal volumetric heat capacity are assumed. Fixed-temperature boundaries, sources and phase change require additional validation.

## Reproduction material

[Raw measurements](../gpu-studies/heat.json) · [Verification script](../gpu-studies/verify.py) · [Independent results](../gpu-studies/independent_results.json) · [Environment](../gpu-studies/gpu_environment.json). [Long trajectories](../gpu-studies/trajectories_results.json).

AI assisted numerical implementation and review. Hardware timings are actual workstation measurements; no physical experiment is claimed.
