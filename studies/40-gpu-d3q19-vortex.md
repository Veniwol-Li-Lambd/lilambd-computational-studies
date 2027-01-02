# GPU D3Q19: 80 million-cell three-dimensional flow

## Research question

How much three-dimensional numerical work fits on a 16 GiB mobile workstation GPU, and how closely does the implementation agree with independent numerical references?

## Numerical method

Fused pull-stream and BGK collision for 19 lattice populations in a periodic domain. The solver evolves density and velocity in single precision at low Mach number. Relaxation time controls the kinematic viscosity via ν=(τ−½)/3 in lattice units. [Method reference](https://zvcfd.readthedocs.io/en/latest/spec/numerics.html).

## Matched CPU and GPU tests

NVIDIA RTX A4500 Laptop GPU (16 GiB), CUDA 12.9, CuPy 14.3.0, float32. CPU: Numba, four threads; CPML uses the existing vectorized NumPy reference. Warm-up/JIT excluded. Resident wall time includes solver buffer setup and validation and synchronizes completion. Transfer-inclusive ratio uses the sum of median GPU wall, upload and download components. Large grids have GPU-only timings and only a few updates; no CPU speedup is inferred. All fields are synthetic or analytic, and GPU utilization is sampled.

| Grid | Steps | CPU s | GPU s | Resident × | Transfer-inclusive × | Max abs difference |
|---|---:|---:|---:|---:|---:|---:|
| 32×32×32 | 30 | 0.06275 | 0.0012198 | 51.44 | 19.53 | 1.79e-07 |
| 64×64×64 | 20 | 0.35376 | 0.0046839 | 75.53 | 12.66 | 1.79e-07 |
| 96×96×96 | 12 | 1.0891 | 0.010306 | 105.67 | 24.29 | 2.38e-07 |
| 128×128×128 | 8 | 2.0366 | 0.061203 | 33.28 | 10.76 | 2.09e-07 |
| 192×192×192 | 4 | 3.2075 | 0.050207 | 63.89 | 3.93 | 2.38e-07 |

## GPU-only scaling

| Grid | Cells | Steps | GPU wall s | Pool GiB | Sampled GPU utilization |
|---|---:|---:|---:|---:|---:|
| 256×256×256 | 16,777,216 | 12 | 0.34983 | 2.375 | 100.0% |
| 384×384×384 | 56,623,104 | 8 | 0.41756 | 8.016 | 100.0% |
| 432×432×432 | 80,621,568 | 6 | 0.57071 | 11.413 | 100.0% |


![Measured performance](../figures/40-gpu-d3q19-vortex-speed.png)

## Independent verification

Shear-wave refinement (16/32/64): continuous relative error 1.025%, 0.2562%, 0.06438%; independent discrete reduction agrees within 4.62e-8 absolute. At 128³, a Taylor–Green vortex evolved for 400 steps; kinetic energy fell from 7.81250e-5 to 7.60605e-6 and mean mass drift was 7.2e-6 relative.

![Independent verification and transient behavior](../figures/40-gpu-d3q19-vortex-validation.png)

The downloadable verification script recomputes small CPU or optional GPU fixtures using independently written array operations and checks the arithmetic of the saved speed records. The optimized timing kernels were run locally. The fixtures permit independent accuracy checks without the optimized kernels.

## Scope

The model assumes a periodic low-Mach flow. Wall geometry, inlet pressure, turbulence closure and long-run maximum-grid stability remain separate validation targets.

## Reproduction material

[Raw measurements](../gpu-studies/fluid.json) · [Verification script](../gpu-studies/verify.py) · [Independent results](../gpu-studies/independent_results.json) · [Environment](../gpu-studies/gpu_environment.json). [Long trajectories](../gpu-studies/trajectories_results.json).

AI assisted numerical implementation and review. Hardware timings are actual workstation measurements; no physical experiment is claimed.
