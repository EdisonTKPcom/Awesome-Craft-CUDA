<div align="center">

# Awesome Craft CUDA [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.

<img src="assets/craft-cuda.svg" alt="Pixel-art workshop with a grid of thread-block tiles, a kernel workbench and a profiler scope on a workbench, labelled CRAFT CUDA" width="100%">

![Tools](https://img.shields.io/badge/tools-81-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-495.7k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-CUDA?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-CUDA?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA/commits/main)

</div>

The NVIDIA CUDA Toolkit is proprietary. nvcc, CUDA-GDB, Nsight, cuBLAS, cuDNN and most official NVIDIA developer tools are distributed under NVIDIA's EULA, not an OSI licence. Open-source CUDA libraries often still need that toolkit to build or run, and those cases are flagged in the entry text. Serving engines such as vLLM and SGLang are listed in Awesome Craft AI, not here. FlashAttention and xFormers also appear in Awesome Craft ImageGen. DeepEP, DeepGEMM and FlashMLA also appear in Awesome Craft CodeGen and Awesome Craft DeepSeek. Portability projects are not automatically drop-in replacements for CUDA. This list repeats a drop-in claim only when the project's own documentation uses that wording, and then only with coverage and licence caveats. SCALE by Spectral Compute is not listed: its free licence is limited to non-commercial use, and the compiler is not published as open source. Every GitHub entry below was checked on 2026-11-19.

## Contents

- [Dashboard](#dashboard)
- [NVIDIA open libraries and samples](#nvidia-open-libraries-and-samples)
- [Kernel DSLs and compilers](#kernel-dsls-and-compilers)
- [Attention and LLM kernels](#attention-and-llm-kernels)
- [Python GPU computing](#python-gpu-computing)
- [Profiling, debugging and tooling](#profiling-debugging-and-tooling)
- [Portability and alternatives](#portability-and-alternatives)
- [Containers and cluster](#containers-and-cluster)
- [Learning and courses](#learning-and-courses)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">81</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">495.7k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">68.1k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">65/81</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">12</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-19. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-19. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-19. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">495.7k</span>) and combined forks (<span class="ev-est">68.1k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (81 of 81 entries for stars, 81 of 81 for forks).
- Pushed in the last 30 days (<span class="ev-est">65/81</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-20. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>JAX</b></td><td>Python GPU computing</td><td align="right"><span class="ev-fact">36.7k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Modular Platform</b></td><td>Kernel DSLs and compilers</td><td align="right"><span class="ev-fact">30.2k</span></td><td><code>████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Taichi</b></td><td>Python GPU computing</td><td align="right"><span class="ev-fact">28.5k</span></td><td><code>████████████████</code></td></tr>
<tr><td align="center">4</td><td><b>FlashAttention</b></td><td>Attention and LLM kernels</td><td align="right"><span class="ev-fact">25.3k</span></td><td><code>██████████████</code></td></tr>
<tr><td align="center">5</td><td><b>Triton</b></td><td>Kernel DSLs and compilers</td><td align="right"><span class="ev-fact">20.6k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">6</td><td><b>nvidia-docker</b></td><td>Containers and cluster</td><td align="right"><span class="ev-fact">17.6k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">7</td><td><b>ZLUDA</b></td><td>Portability and alternatives</td><td align="right"><span class="ev-fact">15.2k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">8</td><td><b>TensorRT-LLM</b></td><td>Attention and LLM kernels</td><td align="right"><span class="ev-fact">15.1k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">9</td><td><b>Apache TVM</b></td><td>Kernel DSLs and compilers</td><td align="right"><span class="ev-fact">13.9k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">10</td><td><b>TensorRT</b></td><td>NVIDIA open libraries and samples</td><td align="right"><span class="ev-fact">13.5k</span></td><td><code>███████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "NVIDIA open libraries and samples" : 62917
    "Kernel DSLs and compilers" : 88147
    "Attention and LLM kernels" : 115174
    "Python GPU computing" : 114162
    "Profiling, debugging and tooling" : 26572
    "Portability and alternatives" : 32353
    "Containers and cluster" : 32727
    "Learning and courses" : 23683
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-41-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-21-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-10-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-4-64748b?style=flat-square) ![BSD-2-Clause](https://img.shields.io/badge/BSD--2--Clause-3-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-1-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it. Mixed-licence repositories, non-OSI licences and projects that depend on proprietary vendor binaries are flagged in the entry text.

## NVIDIA open libraries and samples

Open-source libraries, bindings and official samples published by NVIDIA. The CUDA Toolkit itself is proprietary and is not an entry. Many of these projects still need that toolkit, or another proprietary NVIDIA library, to build or run.\n
- [CCCL](https://github.com/NVIDIA/cccl) - NVIDIA CUDA C++ Core Libraries, unifying Thrust, CUB and libcu++. Component licences differ: the licence file states that Thrust is Apache 2.0 with listed exceptions and libcu++ is Apache 2.0 with LLVM Exceptions. Read the repository licence file for the component you use. These libraries still need a CUDA toolchain to build for NVIDIA GPUs. ![Stars](https://img.shields.io/github/stars/NVIDIA/cccl?style=flat-square&label=%E2%AD%90)
- [cuCollections](https://github.com/NVIDIA/cuCollections) - Header-only library of GPU-accelerated concurrent data structures, in the same broad family as Thrust and CUB. It is not a drop-in replacement for STL containers. ![Stars](https://img.shields.io/github/stars/NVIDIA/cuCollections?style=flat-square&label=%E2%AD%90)
- [CUDA Python](https://github.com/NVIDIA/cuda-python) - Official Python bindings and a Pythonic CUDA runtime layer for the CUDA platform. The bindings are open source; they still call into the proprietary CUDA Toolkit and driver. ![Stars](https://img.shields.io/github/stars/NVIDIA/cuda-python?style=flat-square&label=%E2%AD%90)
- [CUDA Samples](https://github.com/NVIDIA/cuda-samples) - Official example programs that demonstrate CUDA Toolkit features. The licence file is the BSD 3-Clause licence. Building and running the samples generally requires a proprietary CUDA Toolkit install. ![Stars](https://img.shields.io/github/stars/NVIDIA/cuda-samples?style=flat-square&label=%E2%AD%90)
- [cuDNN Frontend](https://github.com/NVIDIA/cudnn-frontend) - Open-source C++ and Python frontend for the cuDNN library, including a growing set of open kernels such as scaled dot-product attention and grouped GEMM fusions. The frontend is Apache 2.0; it still depends on the proprietary cuDNN library. ![Stars](https://img.shields.io/github/stars/NVIDIA/cudnn-frontend?style=flat-square&label=%E2%AD%90)
- [cuQuantum](https://github.com/NVIDIA/cuQuantum) - Public samples, benchmarks and the open cuQuantum Python project for the NVIDIA cuQuantum SDK. The samples are BSD 3-Clause; the SDK libraries themselves are separately licensed and generally require a proprietary install. ![Stars](https://img.shields.io/github/stars/NVIDIA/cuQuantum?style=flat-square&label=%E2%AD%90)
- [CUTLASS](https://github.com/NVIDIA/cutlass) - CUDA C++ template abstractions, and related Python DSLs, for high-performance GEMM and related linear algebra on NVIDIA GPUs. The licence file is the BSD 3-Clause licence. ![Stars](https://img.shields.io/github/stars/NVIDIA/cutlass?style=flat-square&label=%E2%AD%90)
- [MatX](https://github.com/NVIDIA/MatX) - C++20 GPU numerical computing library with Python-like syntax, built on CUDA. The repository is licensed under BSD 3-Clause. ![Stars](https://img.shields.io/github/stars/NVIDIA/MatX?style=flat-square&label=%E2%AD%90)
- [NCCL](https://github.com/NVIDIA/nccl) - NVIDIA library for multi-GPU and multi-node collective communication. Most of the project is Apache 2.0, with some parts remaining under their original BSD licence. ![Stars](https://img.shields.io/github/stars/NVIDIA/nccl?style=flat-square&label=%E2%AD%90)
- [nvbench](https://github.com/NVIDIA/nvbench) - NVIDIA C++ benchmark harness for CUDA kernels. Useful for measuring kernels you already build with the CUDA toolchain; it is not a substitute for Nsight Compute. ![Stars](https://img.shields.io/github/stars/NVIDIA/nvbench?style=flat-square&label=%E2%AD%90)
- [nvmath-python](https://github.com/NVIDIA/nvmath-python) - Python interfaces to NVIDIA math libraries. The repository is Apache 2.0; the underlying libraries still come from a proprietary CUDA or CUDA-X install. This snapshot last saw a push on 2026-07-14. ![Stars](https://img.shields.io/github/stars/NVIDIA/nvmath-python?style=flat-square&label=%E2%AD%90)
- [NVSHMEM](https://github.com/NVIDIA/nvshmem) - NVIDIA implementation of the OpenSHMEM API for GPU-initiated communication across a cluster. Building and running it generally requires a proprietary CUDA Toolkit install. ![Stars](https://img.shields.io/github/stars/NVIDIA/nvshmem?style=flat-square&label=%E2%AD%90)
- [TensorRT](https://github.com/NVIDIA/TensorRT) - Open-source components of the TensorRT high-performance inference SDK. The repository is Apache 2.0; the TensorRT engine and many runtime binaries remain proprietary. ![Stars](https://img.shields.io/github/stars/NVIDIA/TensorRT?style=flat-square&label=%E2%AD%90)
- [tiny-cuda-nn](https://github.com/NVlabs/tiny-cuda-nn) - A collection of fused CUDA kernels and bindings for small, fast neural networks. The licence file is the BSD 3-Clause licence. ![Stars](https://img.shields.io/github/stars/NVlabs/tiny-cuda-nn?style=flat-square&label=%E2%AD%90)
- [Warp](https://github.com/NVIDIA/warp) - Python framework for writing GPU-accelerated simulation and kernel code, with a CUDA backend. The Python package is open source and still depends on a CUDA toolchain when targeting NVIDIA GPUs. ![Stars](https://img.shields.io/github/stars/NVIDIA/warp?style=flat-square&label=%E2%AD%90)

## Kernel DSLs and compilers

Languages and compilers for writing GPU kernels at a higher level than raw CUDA C++, plus related ML compiler stacks with CUDA or other GPU backends.\n
- [Apache TVM](https://github.com/apache/tvm) - A compiler stack for deploying machine-learning models and kernels onto a range of hardware backends, including GPUs. TVM is a compiler framework, not a CUDA source-level substitute. ![Stars](https://img.shields.io/github/stars/apache/tvm?style=flat-square&label=%E2%AD%90)
- [Halide](https://github.com/halide/Halide) - A language and compiler for writing high-performance image-processing and tensor pipelines, with GPU backends including CUDA. The licence file is the MIT licence, with some bundled apps under Apache 2.0. ![Stars](https://img.shields.io/github/stars/halide/Halide?style=flat-square&label=%E2%AD%90)
- [IREE](https://github.com/iree-org/iree) - An MLIR-based compiler and runtime for executing machine-learning models on CPUs and GPUs, including CUDA and ROCm backends. IREE is a compiler stack, not a CUDA source-level substitute. ![Stars](https://img.shields.io/github/stars/iree-org/iree?style=flat-square&label=%E2%AD%90)
- [Modular Platform](https://github.com/modular/modular) - Open-source components of the Modular Platform, including the Mojo language and parts of MAX. The licence file states that Mojo and its contributions are Apache 2.0 with LLVM Exceptions, while portions of the MAX source and its binary distribution use the MAX License, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/modular/modular?style=flat-square&label=%E2%AD%90)
- [ThunderKittens](https://github.com/HazyResearch/ThunderKittens) - A header-only CUDA framework of tile primitives for writing deep-learning kernels on NVIDIA GPUs. ![Stars](https://img.shields.io/github/stars/HazyResearch/ThunderKittens?style=flat-square&label=%E2%AD%90)
- [TileLang](https://github.com/tile-ai/tilelang) - A Python-embedded DSL and compiler for writing high-performance GPU kernels with tiled programming. The licence file is the MIT licence, with a historical Microsoft collaboration notice that ended on 14 March 2025. ![Stars](https://img.shields.io/github/stars/tile-ai/tilelang?style=flat-square&label=%E2%AD%90)
- [Triton](https://github.com/triton-lang/triton) - A language and compiler for writing tiled GPU kernels at a higher level than raw CUDA C++. Triton is a different programming model, not a source-compatible replacement for nvcc. ![Stars](https://img.shields.io/github/stars/triton-lang/triton?style=flat-square&label=%E2%AD%90)

## Attention and LLM kernels

High-performance attention, GEMM, quantization and communication kernels used in large-language-model training and inference. FlashAttention and xFormers are also listed in Awesome Craft ImageGen. DeepEP, DeepGEMM and FlashMLA are also listed in Awesome Craft CodeGen and Awesome Craft DeepSeek. Serving engines such as vLLM belong in Awesome Craft AI.\n
- [bitsandbytes](https://github.com/bitsandbytes-foundation/bitsandbytes) - CUDA-backed library of 8-bit and other quantized optimizers and matrix multiplication routines used to reduce memory use in large-model training and inference. ![Stars](https://img.shields.io/github/stars/bitsandbytes-foundation/bitsandbytes?style=flat-square&label=%E2%AD%90)
- [DeepEP](https://github.com/deepseek-ai/DeepEP) - A high-performance communication library from DeepSeek that provides expert-parallel all-to-all GPU kernels for MoE dispatch and combine. Also listed in Awesome Craft CodeGen and Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/deepseek-ai/DeepEP?style=flat-square&label=%E2%AD%90)
- [DeepGEMM](https://github.com/deepseek-ai/DeepGEMM) - A high-performance tensor-core kernel library from DeepSeek that brings together GEMM and related primitives used in modern large language models. Also listed in Awesome Craft CodeGen and Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/deepseek-ai/DeepGEMM?style=flat-square&label=%E2%AD%90)
- [FlashAttention](https://github.com/Dao-AILab/flash-attention) - The official implementation of FlashAttention and FlashAttention-2, a fast memory-efficient exact attention kernel. Also listed in Awesome Craft ImageGen. ![Stars](https://img.shields.io/github/stars/Dao-AILab/flash-attention?style=flat-square&label=%E2%AD%90)
- [FlashInfer](https://github.com/flashinfer-ai/flashinfer) - A library of efficient attention and kernel primitives for LLM serving, including kernels used by several inference engines. ![Stars](https://img.shields.io/github/stars/flashinfer-ai/flashinfer?style=flat-square&label=%E2%AD%90)
- [FlashMLA](https://github.com/deepseek-ai/FlashMLA) - DeepSeek's library of optimized attention kernels for inference, including Multi-head Latent Attention. Also listed in Awesome Craft CodeGen and Awesome Craft DeepSeek. ![Stars](https://img.shields.io/github/stars/deepseek-ai/FlashMLA?style=flat-square&label=%E2%AD%90)
- [Liger-Kernel](https://github.com/linkedin/Liger-Kernel) - A collection of Triton kernels for efficient LLM training, designed as drop-in replacements for common PyTorch operations in training stacks. ![Stars](https://img.shields.io/github/stars/linkedin/Liger-Kernel?style=flat-square&label=%E2%AD%90)
- [Marlin](https://github.com/IST-DASLab/marlin) - A mixed-precision CUDA GEMM kernel for memory-efficient LLM inference, often used with quantized weights. This snapshot last saw a push on 2024-09-04. Stale: last push 2024-09-04, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/IST-DASLab/marlin?style=flat-square&label=%E2%AD%90)
- [QuACK](https://github.com/Dao-AILab/quack) - A collection of CUTLASS CuTe kernels for mixed-precision and quantized GEMM and related operations. This snapshot last saw a push on 2026-10-29. ![Stars](https://img.shields.io/github/stars/Dao-AILab/quack?style=flat-square&label=%E2%AD%90)
- [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) - NVIDIA library of optimized LLM inference kernels and a compiler stack that can target TensorRT. The repository is Apache 2.0; building and running it generally depends on proprietary CUDA and TensorRT binaries. ![Stars](https://img.shields.io/github/stars/NVIDIA/TensorRT-LLM?style=flat-square&label=%E2%AD%90)
- [TorchAO](https://github.com/pytorch/ao) - PyTorch native library for quantization, sparsity and related kernel optimizations used in training and inference. The licence file is the BSD 3-Clause licence. ![Stars](https://img.shields.io/github/stars/pytorch/ao?style=flat-square&label=%E2%AD%90)
- [Transformer Engine](https://github.com/NVIDIA/TransformerEngine) - NVIDIA library of Transformer building blocks and FP8-oriented kernels for training and inference on NVIDIA GPUs. The library is open source and still depends on a CUDA toolchain and, for some paths, cuDNN. ![Stars](https://img.shields.io/github/stars/NVIDIA/TransformerEngine?style=flat-square&label=%E2%AD%90)
- [xFormers](https://github.com/facebookresearch/xformers) - Library of memory-efficient attention and transformer building blocks. The licence file is the BSD 3-Clause licence. Also listed in Awesome Craft ImageGen. ![Stars](https://img.shields.io/github/stars/facebookresearch/xformers?style=flat-square&label=%E2%AD%90)

## Python GPU computing

Python array, data-science and JIT libraries that compile to or call into CUDA and related GPU backends. JAX, CuPy and the RAPIDS libraries still depend on a vendor GPU stack at runtime.\n
- [ArrayFire](https://github.com/arrayfire/arrayfire) - A high-performance tensor library with CUDA, OpenCL and CPU backends, plus language bindings including Python. ![Stars](https://img.shields.io/github/stars/arrayfire/arrayfire?style=flat-square&label=%E2%AD%90)
- [cuDF](https://github.com/NVIDIA/cudf) - GPU-accelerated DataFrame library for tabular data, part of the CUDA-X or RAPIDS data-science stack. The repository was previously published as rapidsai/cudf. ![Stars](https://img.shields.io/github/stars/NVIDIA/cudf?style=flat-square&label=%E2%AD%90)
- [cuGraph](https://github.com/rapidsai/cugraph) - GPU-accelerated graph analytics library in the RAPIDS or CUDA-X data-science stack. ![Stars](https://img.shields.io/github/stars/rapidsai/cugraph?style=flat-square&label=%E2%AD%90)
- [cuML](https://github.com/NVIDIA/cuml) - GPU-accelerated machine-learning library with scikit-learn-style Python APIs. The repository was previously published as rapidsai/cuml. ![Stars](https://img.shields.io/github/stars/NVIDIA/cuml?style=flat-square&label=%E2%AD%90)
- [CuPy](https://github.com/cupy/cupy) - A NumPy and SciPy compatible array library that can use NVIDIA CUDA and, in supported builds, other GPU backends. This is a Python array layer, not a CUDA compiler. ![Stars](https://img.shields.io/github/stars/cupy/cupy?style=flat-square&label=%E2%AD%90)
- [Dask-CUDA](https://github.com/rapidsai/dask-cuda) - Utilities for running Dask on NVIDIA GPUs, including GPU workers and memory management helpers used with RAPIDS libraries. ![Stars](https://img.shields.io/github/stars/rapidsai/dask-cuda?style=flat-square&label=%E2%AD%90)
- [JAX](https://github.com/jax-ml/jax) - Composable Python transformations for NumPy-style programs, including compilation and automatic differentiation, with GPU backends such as CUDA. The repository was previously published as google/jax. ![Stars](https://img.shields.io/github/stars/jax-ml/jax?style=flat-square&label=%E2%AD%90)
- [Numba](https://github.com/numba/numba) - A Python JIT compiler that includes a CUDA target for writing GPU kernels in Python. The CUDA target still depends on a CUDA toolchain when compiling for NVIDIA GPUs. ![Stars](https://img.shields.io/github/stars/numba/numba?style=flat-square&label=%E2%AD%90)
- [PyCUDA](https://github.com/inducer/pycuda) - Python wrappers for NVIDIA CUDA, used to allocate GPU memory and launch kernels from Python. The licence file is the MIT licence. It still requires a CUDA Toolkit and driver. ![Stars](https://img.shields.io/github/stars/inducer/pycuda?style=flat-square&label=%E2%AD%90)
- [RMM](https://github.com/rapidsai/rmm) - RAPIDS Memory Manager, a library for allocating and managing GPU memory in C++ and Python, used by cuDF and related libraries. ![Stars](https://img.shields.io/github/stars/rapidsai/rmm?style=flat-square&label=%E2%AD%90)
- [Taichi](https://github.com/taichi-dev/taichi) - An embedded DSL and compiler for writing portable, high-performance compute kernels in Python, with a CUDA backend among others. This snapshot last saw a push on 2025-07-30. ![Stars](https://img.shields.io/github/stars/taichi-dev/taichi?style=flat-square&label=%E2%AD%90)

## Profiling, debugging and tooling

Open-source monitors, tracers, annotation SDKs and bandwidth tools. Nsight Systems, Nsight Compute, CUDA-GDB and compute-sanitizer are proprietary NVIDIA tools and are not listed as entries.\n
- [DCGM](https://github.com/NVIDIA/DCGM) - NVIDIA Data Center GPU Manager, a tool and library for monitoring and managing GPUs in a cluster. The repository is Apache 2.0; some features still depend on proprietary NVIDIA drivers. ![Stars](https://img.shields.io/github/stars/NVIDIA/DCGM?style=flat-square&label=%E2%AD%90)
- [gpustat](https://github.com/wookayin/gpustat) - A simple command-line utility for querying NVIDIA GPU status, in the spirit of nvidia-smi, implemented in Python. ![Stars](https://img.shields.io/github/stars/wookayin/gpustat?style=flat-square&label=%E2%AD%90)
- [Holistic Trace Analysis](https://github.com/facebookresearch/HolisticTraceAnalysis) - A library for analyzing PyTorch traces, including GPU kernel timelines collected with Kineto or related tooling. The project is also called HTA. ![Stars](https://img.shields.io/github/stars/facebookresearch/HolisticTraceAnalysis?style=flat-square&label=%E2%AD%90)
- [Kineto](https://github.com/pytorch/kineto) - A profiling library and GPU tracer used by the PyTorch profiler. The licence file is a BSD 3-Clause licence. The GitHub repository is archived in this snapshot. ![Stars](https://img.shields.io/github/stars/pytorch/kineto?style=flat-square&label=%E2%AD%90)
- [nvbandwidth](https://github.com/NVIDIA/nvbandwidth) - A tool for measuring memory bandwidth on NVIDIA GPUs, covering host-to-device, device-to-host and related paths. ![Stars](https://img.shields.io/github/stars/NVIDIA/nvbandwidth?style=flat-square&label=%E2%AD%90)
- [nvitop](https://github.com/XuehaiPan/nvitop) - An interactive NVIDIA-GPU process and utilization monitor, similar in spirit to htop, implemented in Python. ![Stars](https://img.shields.io/github/stars/XuehaiPan/nvitop?style=flat-square&label=%E2%AD%90)
- [nvtop](https://github.com/Syllo/nvtop) - An htop-like process monitor for GPUs and accelerators, with support for NVIDIA and several other vendors. The licence file is GPL-3.0. ![Stars](https://img.shields.io/github/stars/Syllo/nvtop?style=flat-square&label=%E2%AD%90)
- [NVTX](https://github.com/NVIDIA/NVTX) - NVIDIA Tools Extension SDK, a C API with C++ and Python wrappers for annotating application traces that tools such as Nsight can display. The licence file is Apache 2.0 with LLVM Exceptions. The annotations are open source; Nsight itself is proprietary. ![Stars](https://img.shields.io/github/stars/NVIDIA/NVTX?style=flat-square&label=%E2%AD%90)

## Portability and alternatives

Projects that retarget CUDA, or that offer a different GPU programming model such as HIP, SYCL, OpenCL or Kokkos. These are not automatically drop-in replacements for the CUDA Toolkit. SCALE is omitted because it is not published as open source.\n
- [AdaptiveCpp](https://github.com/AdaptiveCpp/AdaptiveCpp) - An open SYCL compiler stack, historically known as hipSYCL or Open SYCL, targeting multiple backends including CUDA and HIP. Any CUDA-like compatibility layer should be treated as experimental unless the version you use documents otherwise. ![Stars](https://img.shields.io/github/stars/AdaptiveCpp/AdaptiveCpp?style=flat-square&label=%E2%AD%90)
- [chipStar](https://github.com/CHIP-SPV/chipStar) - Compiles and runs HIP and CUDA applications on platforms that support SPIR-V, using OpenCL or Level Zero. The licence file is the MIT licence. The project documents unsupported or partial features; do not assume complete CUDA compatibility. ![Stars](https://img.shields.io/github/stars/CHIP-SPV/chipStar?style=flat-square&label=%E2%AD%90)
- [CLBlast](https://github.com/CNugteren/CLBlast) - A tuned OpenCL BLAS library, often used as a portable alternative when porting code that called cuBLAS. ![Stars](https://img.shields.io/github/stars/CNugteren/CLBlast?style=flat-square&label=%E2%AD%90)
- [HIP](https://github.com/ROCm/HIP) - AMD's Heterogeneous-compute Interface for Portability, a C++ runtime API for writing GPU code that can target AMD GPUs and, in some builds, NVIDIA CUDA. HIP code is not automatically a drop-in of existing CUDA C++. ![Stars](https://img.shields.io/github/stars/ROCm/HIP?style=flat-square&label=%E2%AD%90)
- [HIPIFY](https://github.com/ROCm/HIPIFY) - AMD tools for translating CUDA source to HIP so code can be retargeted to ROCm. The licence file is Apache 2.0 with LLVM Exceptions. AMD porting documentation describes a porting process with manual changes and testing, not a drop-in CUDA replacement. ![Stars](https://img.shields.io/github/stars/ROCm/HIPIFY?style=flat-square&label=%E2%AD%90)
- [HipKittens](https://github.com/HazyResearch/HipKittens) - The AMD and HIP counterpart to ThunderKittens, for writing similar tile-style kernels on AMD GPUs. This is not a drop-in compile of ThunderKittens CUDA sources. ![Stars](https://img.shields.io/github/stars/HazyResearch/HipKittens?style=flat-square&label=%E2%AD%90)
- [Kokkos](https://github.com/kokkos/kokkos) - A C++ performance-portability programming model with CUDA, HIP, SYCL and other backends. The licence file is Apache 2.0 with LLVM Exceptions. Code written in Kokkos is not automatically a drop-in of existing CUDA C++. ![Stars](https://img.shields.io/github/stars/kokkos/kokkos?style=flat-square&label=%E2%AD%90)
- [OpenCL Intercept Layer](https://github.com/intel/opencl-intercept-layer) - A debugging and analysis layer that intercepts OpenCL API calls, useful when diagnosing portable GPU code. ![Stars](https://img.shields.io/github/stars/intel/opencl-intercept-layer?style=flat-square&label=%E2%AD%90)
- [OpenCL SDK](https://github.com/KhronosGroup/OpenCL-SDK) - The Khronos OpenCL SDK, bundling headers, C++ bindings and utility libraries for writing OpenCL applications. ![Stars](https://img.shields.io/github/stars/KhronosGroup/OpenCL-SDK?style=flat-square&label=%E2%AD%90)
- [pocl](https://github.com/pocl/pocl) - Portable Computing Language, an open-source implementation of the OpenCL standard. The licence file is the MIT licence. ![Stars](https://img.shields.io/github/stars/pocl/pocl?style=flat-square&label=%E2%AD%90)
- [PyOpenCL](https://github.com/inducer/pyopencl) - Python wrappers for OpenCL, used to run kernels on GPUs and other OpenCL devices. The licence file is the MIT licence. ![Stars](https://img.shields.io/github/stars/inducer/pyopencl?style=flat-square&label=%E2%AD%90)
- [SYCLomatic](https://github.com/oneapi-src/SYCLomatic) - A tool that assists in migrating CUDA source to SYCL. The README states that final editing and verification remain a manual process. The licence file is Apache 2.0 with LLVM Exceptions. ![Stars](https://img.shields.io/github/stars/oneapi-src/SYCLomatic?style=flat-square&label=%E2%AD%90)
- [TheRock](https://github.com/ROCm/TheRock) - A lightweight open-source build system for HIP and ROCm, described as the HIP Environment and ROCm Kit. The historical ROCm/ROCm repository now redirects to the archived ROCm/legacy-rocm-build tree. ![Stars](https://img.shields.io/github/stars/ROCm/TheRock?style=flat-square&label=%E2%AD%90)
- [ZLUDA](https://github.com/vosen/ZLUDA) - A project whose README describes it as a drop-in replacement for running unmodified CUDA applications on non-NVIDIA GPUs. That wording is the project's claim. The repository is dual-licensed Apache 2.0 and MIT. ZLUDA is unofficial and is not a licence to the CUDA Toolkit. ![Stars](https://img.shields.io/github/stars/vosen/ZLUDA?style=flat-square&label=%E2%AD%90)

## Containers and cluster

Tooling for running NVIDIA GPUs in containers, Kubernetes and HPC job schedulers.\n
- [DCGM Exporter](https://github.com/NVIDIA/dcgm-exporter) - A Prometheus exporter that publishes NVIDIA GPU metrics collected through DCGM, commonly used in Kubernetes clusters. ![Stars](https://img.shields.io/github/stars/NVIDIA/dcgm-exporter?style=flat-square&label=%E2%AD%90)
- [enroot](https://github.com/NVIDIA/enroot) - A tool for converting and running container images as unprivileged sandboxes, often used with GPU jobs on HPC clusters. ![Stars](https://img.shields.io/github/stars/NVIDIA/enroot?style=flat-square&label=%E2%AD%90)
- [GPU Operator](https://github.com/NVIDIA/gpu-operator) - A Kubernetes operator that installs and manages the NVIDIA GPU driver, the Container Toolkit, the device plugin and related cluster components. ![Stars](https://img.shields.io/github/stars/NVIDIA/gpu-operator?style=flat-square&label=%E2%AD%90)
- [Kubernetes device plugin](https://github.com/NVIDIA/k8s-device-plugin) - The NVIDIA device plugin for Kubernetes, which advertises GPUs to the kubelet so pods can request them. ![Stars](https://img.shields.io/github/stars/NVIDIA/k8s-device-plugin?style=flat-square&label=%E2%AD%90)
- [NVIDIA Container Toolkit](https://github.com/NVIDIA/nvidia-container-toolkit) - The toolkit that configures containers to use NVIDIA GPUs, including the container runtime hook used by Docker and other runtimes. It replaces the older nvidia-docker project. ![Stars](https://img.shields.io/github/stars/NVIDIA/nvidia-container-toolkit?style=flat-square&label=%E2%AD%90)
- [nvidia-docker](https://github.com/NVIDIA/nvidia-docker) - The earlier wrapper for running GPU containers with Docker. The GitHub repository is archived in this snapshot, and the README points users to the NVIDIA Container Toolkit. This snapshot last saw a push on 2023-12-06. ![Stars](https://img.shields.io/github/stars/NVIDIA/nvidia-docker?style=flat-square&label=%E2%AD%90)
- [pyxis](https://github.com/NVIDIA/pyxis) - A Container plugin for the Slurm workload manager, used to run containerized GPU jobs. This snapshot last saw a push on 2026-05-12. ![Stars](https://img.shields.io/github/stars/NVIDIA/pyxis?style=flat-square&label=%E2%AD%90)

## Learning and courses

Lecture series, puzzle tutorials, public problem sets and step-by-step kernel workshops. Some teaching repositories use a non-OSI licence or have no licence file; those cases are flagged in the entry text.\n
- [GPU MODE lectures](https://github.com/gpu-mode/lectures) - Lecture notes and material from the GPU MODE community, covering CUDA kernel writing and related performance topics. This snapshot last saw a push on 2026-09-09. ![Stars](https://img.shields.io/github/stars/gpu-mode/lectures?style=flat-square&label=%E2%AD%90)
- [GPU MODE reference kernels](https://github.com/gpu-mode/reference-kernels) - Official problem sets and reference kernels for the GPU MODE leaderboard. The licence file is the June 9 Researcher Reciprocity License, a custom licence adapted from Open RAIL-S, and is not an OSI licence. ![Stars](https://img.shields.io/github/stars/gpu-mode/reference-kernels?style=flat-square&label=%E2%AD%90)
- [GPU Puzzles](https://github.com/srush/GPU-Puzzles) - A puzzle-style tutorial that teaches GPU kernel ideas through small exercises. This is a teaching repository, not a production kernel library. This snapshot last saw a push on 2024-09-01. Stale: last push 2024-09-01, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/srush/GPU-Puzzles?style=flat-square&label=%E2%AD%90)
- [LeetGPU challenges](https://github.com/AlphaGPU/leetgpu-challenges) - The public challenge set for LeetGPU, with problem descriptions, reference implementations and starter templates for CUDA and other GPU frameworks. The licence file is CC BY-NC-ND 4.0, which is not an OSI licence and does not allow commercial use or derivative works. ![Stars](https://img.shields.io/github/stars/AlphaGPU/leetgpu-challenges?style=flat-square&label=%E2%AD%90)
- [OLCF CUDA Training Series](https://github.com/olcf/cuda-training-series) - Training materials that accompany the CUDA Training Series presented at ORNL and NERSC. GitHub reports no licence file. This snapshot last saw a push on 2021-10-13. Stale: last push 2024-08-19, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/olcf/cuda-training-series?style=flat-square&label=%E2%AD%90)
- [SGEMM CUDA](https://github.com/siboehm/SGEMM_CUDA) - A step-by-step CUDA tutorial that implements and optimizes matrix multiplication from a naive kernel toward cuBLAS-level performance. This snapshot last saw a push on 2025-09-02. Stale: last push 2025-09-02, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/siboehm/SGEMM_CUDA?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-CUDA&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-CUDA&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
