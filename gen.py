#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-19"
ACTIVE_SINCE = "2026-10-20"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft CodeGen', 'Awesome-Craft-CodeGen', 'A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DesignSystem', 'Awesome-Craft-DesignSystem', 'A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]

TITLE = "Awesome Craft CUDA"
SLUG = "Awesome-Craft-CUDA"
TAGLINE = "A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material."
SVG = "craft-cuda.svg"
SVG_ALT = "Pixel-art workshop with a grid of thread-block tiles, a kernel workbench and a profiler scope on a workbench, labelled CRAFT CUDA"
LEAD = (
    "The NVIDIA CUDA Toolkit is proprietary. nvcc, CUDA-GDB, Nsight, cuBLAS, cuDNN and most "
    "official NVIDIA developer tools are distributed under NVIDIA's EULA, not an OSI licence. "
    "Open-source CUDA libraries often still need that toolkit to build or run, and those cases "
    "are flagged in the entry text. Serving engines such as vLLM and SGLang are listed in "
    "Awesome Craft AI, not here. FlashAttention and xFormers also appear in Awesome Craft ImageGen. "
    "DeepEP, DeepGEMM and FlashMLA also appear in Awesome Craft CodeGen and Awesome Craft DeepSeek. "
    "Portability projects are not automatically drop-in replacements for CUDA. This list repeats "
    "a drop-in claim only when the project's own documentation uses that wording, and then only "
    "with coverage and licence caveats. SCALE by Spectral Compute is not listed: its free licence "
    "is limited to non-commercial use, and the compiler is not published as open source. Every "
    "GitHub entry below was checked on 2026-11-19."
)
LICENCE_NOTE = (
    "Read each project licence before you use it. Mixed-licence repositories, non-OSI licences "
    "and projects that depend on proprietary vendor binaries are flagged in the entry text."
)

C = [
    (
        "NVIDIA open libraries and samples",
        None,
        [
            (
                "CCCL",
                "NVIDIA/cccl",
                "NVIDIA CUDA C++ Core Libraries, unifying Thrust, CUB and libcu++. Component licences differ: the licence file states that Thrust is Apache 2.0 with listed exceptions and libcu++ is Apache 2.0 with LLVM Exceptions. Read the repository licence file for the component you use. These libraries still need a CUDA toolchain to build for NVIDIA GPUs.",
            ),
            (
                "cuCollections",
                "NVIDIA/cuCollections",
                "Header-only library of GPU-accelerated concurrent data structures, in the same broad family as Thrust and CUB. It is not a drop-in replacement for STL containers.",
            ),
            (
                "CUDA Python",
                "NVIDIA/cuda-python",
                "Official Python bindings and a Pythonic CUDA runtime layer for the CUDA platform. The bindings are open source; they still call into the proprietary CUDA Toolkit and driver.",
            ),
            (
                "CUDA Samples",
                "NVIDIA/cuda-samples",
                "Official example programs that demonstrate CUDA Toolkit features. The licence file is the BSD 3-Clause licence. Building and running the samples generally requires a proprietary CUDA Toolkit install.",
            ),
            (
                "cuDNN Frontend",
                "NVIDIA/cudnn-frontend",
                "Open-source C++ and Python frontend for the cuDNN library, including a growing set of open kernels such as scaled dot-product attention and grouped GEMM fusions. The frontend is Apache 2.0; it still depends on the proprietary cuDNN library.",
            ),
            (
                "cuQuantum",
                "NVIDIA/cuQuantum",
                "Public samples, benchmarks and the open cuQuantum Python project for the NVIDIA cuQuantum SDK. The samples are BSD 3-Clause; the SDK libraries themselves are separately licensed and generally require a proprietary install.",
            ),
            (
                "CUTLASS",
                "NVIDIA/cutlass",
                "CUDA C++ template abstractions, and related Python DSLs, for high-performance GEMM and related linear algebra on NVIDIA GPUs. The licence file is the BSD 3-Clause licence.",
            ),
            (
                "MatX",
                "NVIDIA/MatX",
                "C++20 GPU numerical computing library with Python-like syntax, built on CUDA. The repository is licensed under BSD 3-Clause.",
            ),
            (
                "NCCL",
                "NVIDIA/nccl",
                "NVIDIA library for multi-GPU and multi-node collective communication. Most of the project is Apache 2.0, with some parts remaining under their original BSD licence.",
            ),
            (
                "nvbench",
                "NVIDIA/nvbench",
                "NVIDIA C++ benchmark harness for CUDA kernels. Useful for measuring kernels you already build with the CUDA toolchain; it is not a substitute for Nsight Compute.",
            ),
            (
                "nvmath-python",
                "NVIDIA/nvmath-python",
                "Python interfaces to NVIDIA math libraries. The repository is Apache 2.0; the underlying libraries still come from a proprietary CUDA or CUDA-X install. This snapshot last saw a push on 2026-07-14.",
            ),
            (
                "NVSHMEM",
                "NVIDIA/nvshmem",
                "NVIDIA implementation of the OpenSHMEM API for GPU-initiated communication across a cluster. Building and running it generally requires a proprietary CUDA Toolkit install.",
            ),
            (
                "TensorRT",
                "NVIDIA/TensorRT",
                "Open-source components of the TensorRT high-performance inference SDK. The repository is Apache 2.0; the TensorRT engine and many runtime binaries remain proprietary.",
            ),
            (
                "tiny-cuda-nn",
                "NVlabs/tiny-cuda-nn",
                "A collection of fused CUDA kernels and bindings for small, fast neural networks. The licence file is the BSD 3-Clause licence.",
            ),
            (
                "Warp",
                "NVIDIA/warp",
                "Python framework for writing GPU-accelerated simulation and kernel code, with a CUDA backend. The Python package is open source and still depends on a CUDA toolchain when targeting NVIDIA GPUs.",
            ),
        ],
    ),
    (
        "Kernel DSLs and compilers",
        None,
        [
            (
                "Apache TVM",
                "apache/tvm",
                "A compiler stack for deploying machine-learning models and kernels onto a range of hardware backends, including GPUs. TVM is a compiler framework, not a CUDA source-level substitute.",
            ),
            (
                "Halide",
                "halide/Halide",
                "A language and compiler for writing high-performance image-processing and tensor pipelines, with GPU backends including CUDA. The licence file is the MIT licence, with some bundled apps under Apache 2.0.",
            ),
            (
                "IREE",
                "iree-org/iree",
                "An MLIR-based compiler and runtime for executing machine-learning models on CPUs and GPUs, including CUDA and ROCm backends. IREE is a compiler stack, not a CUDA source-level substitute.",
            ),
            (
                "Modular Platform",
                "modular/modular",
                "Open-source components of the Modular Platform, including the Mojo language and parts of MAX. The licence file states that Mojo and its contributions are Apache 2.0 with LLVM Exceptions, while portions of the MAX source and its binary distribution use the MAX License, which is not an OSI licence.",
            ),
            (
                "ThunderKittens",
                "HazyResearch/ThunderKittens",
                "A header-only CUDA framework of tile primitives for writing deep-learning kernels on NVIDIA GPUs.",
            ),
            (
                "TileLang",
                "tile-ai/tilelang",
                "A Python-embedded DSL and compiler for writing high-performance GPU kernels with tiled programming. The licence file is the MIT licence, with a historical Microsoft collaboration notice that ended on 14 March 2025.",
            ),
            (
                "Triton",
                "triton-lang/triton",
                "A language and compiler for writing tiled GPU kernels at a higher level than raw CUDA C++. Triton is a different programming model, not a source-compatible replacement for nvcc.",
            ),
        ],
    ),
    (
        "Attention and LLM kernels",
        None,
        [
            (
                "bitsandbytes",
                "bitsandbytes-foundation/bitsandbytes",
                "CUDA-backed library of 8-bit and other quantized optimizers and matrix multiplication routines used to reduce memory use in large-model training and inference.",
            ),
            (
                "DeepEP",
                "deepseek-ai/DeepEP",
                "A high-performance communication library from DeepSeek that provides expert-parallel all-to-all GPU kernels for MoE dispatch and combine. Also listed in Awesome Craft CodeGen and Awesome Craft DeepSeek.",
            ),
            (
                "DeepGEMM",
                "deepseek-ai/DeepGEMM",
                "A high-performance tensor-core kernel library from DeepSeek that brings together GEMM and related primitives used in modern large language models. Also listed in Awesome Craft CodeGen and Awesome Craft DeepSeek.",
            ),
            (
                "FlashAttention",
                "Dao-AILab/flash-attention",
                "The official implementation of FlashAttention and FlashAttention-2, a fast memory-efficient exact attention kernel. Also listed in Awesome Craft ImageGen.",
            ),
            (
                "FlashInfer",
                "flashinfer-ai/flashinfer",
                "A library of efficient attention and kernel primitives for LLM serving, including kernels used by several inference engines.",
            ),
            (
                "FlashMLA",
                "deepseek-ai/FlashMLA",
                "DeepSeek's library of optimized attention kernels for inference, including Multi-head Latent Attention. Also listed in Awesome Craft CodeGen and Awesome Craft DeepSeek.",
            ),
            (
                "Liger-Kernel",
                "linkedin/Liger-Kernel",
                "A collection of Triton kernels for efficient LLM training, designed as drop-in replacements for common PyTorch operations in training stacks.",
            ),
            (
                "Marlin",
                "IST-DASLab/marlin",
                "A mixed-precision CUDA GEMM kernel for memory-efficient LLM inference, often used with quantized weights. This snapshot last saw a push on 2024-09-04.",
            ),
            (
                "QuACK",
                "Dao-AILab/quack",
                "A collection of CUTLASS CuTe kernels for mixed-precision and quantized GEMM and related operations. This snapshot last saw a push on 2026-10-29.",
            ),
            (
                "TensorRT-LLM",
                "NVIDIA/TensorRT-LLM",
                "NVIDIA library of optimized LLM inference kernels and a compiler stack that can target TensorRT. The repository is Apache 2.0; building and running it generally depends on proprietary CUDA and TensorRT binaries.",
            ),
            (
                "TorchAO",
                "pytorch/ao",
                "PyTorch native library for quantization, sparsity and related kernel optimizations used in training and inference. The licence file is the BSD 3-Clause licence.",
            ),
            (
                "Transformer Engine",
                "NVIDIA/TransformerEngine",
                "NVIDIA library of Transformer building blocks and FP8-oriented kernels for training and inference on NVIDIA GPUs. The library is open source and still depends on a CUDA toolchain and, for some paths, cuDNN.",
            ),
            (
                "xFormers",
                "facebookresearch/xformers",
                "Library of memory-efficient attention and transformer building blocks. The licence file is the BSD 3-Clause licence. Also listed in Awesome Craft ImageGen.",
            ),
        ],
    ),
    (
        "Python GPU computing",
        None,
        [
            (
                "ArrayFire",
                "arrayfire/arrayfire",
                "A high-performance tensor library with CUDA, OpenCL and CPU backends, plus language bindings including Python.",
            ),
            (
                "cuDF",
                "NVIDIA/cudf",
                "GPU-accelerated DataFrame library for tabular data, part of the CUDA-X or RAPIDS data-science stack. The repository was previously published as rapidsai/cudf.",
            ),
            (
                "cuGraph",
                "rapidsai/cugraph",
                "GPU-accelerated graph analytics library in the RAPIDS or CUDA-X data-science stack.",
            ),
            (
                "cuML",
                "NVIDIA/cuml",
                "GPU-accelerated machine-learning library with scikit-learn-style Python APIs. The repository was previously published as rapidsai/cuml.",
            ),
            (
                "CuPy",
                "cupy/cupy",
                "A NumPy and SciPy compatible array library that can use NVIDIA CUDA and, in supported builds, other GPU backends. This is a Python array layer, not a CUDA compiler.",
            ),
            (
                "Dask-CUDA",
                "rapidsai/dask-cuda",
                "Utilities for running Dask on NVIDIA GPUs, including GPU workers and memory management helpers used with RAPIDS libraries.",
            ),
            (
                "JAX",
                "jax-ml/jax",
                "Composable Python transformations for NumPy-style programs, including compilation and automatic differentiation, with GPU backends such as CUDA. The repository was previously published as google/jax.",
            ),
            (
                "Numba",
                "numba/numba",
                "A Python JIT compiler that includes a CUDA target for writing GPU kernels in Python. The CUDA target still depends on a CUDA toolchain when compiling for NVIDIA GPUs.",
            ),
            (
                "PyCUDA",
                "inducer/pycuda",
                "Python wrappers for NVIDIA CUDA, used to allocate GPU memory and launch kernels from Python. The licence file is the MIT licence. It still requires a CUDA Toolkit and driver.",
            ),
            (
                "RMM",
                "rapidsai/rmm",
                "RAPIDS Memory Manager, a library for allocating and managing GPU memory in C++ and Python, used by cuDF and related libraries.",
            ),
            (
                "Taichi",
                "taichi-dev/taichi",
                "An embedded DSL and compiler for writing portable, high-performance compute kernels in Python, with a CUDA backend among others. This snapshot last saw a push on 2025-07-30.",
            ),
        ],
    ),
    (
        "Profiling, debugging and tooling",
        None,
        [
            (
                "DCGM",
                "NVIDIA/DCGM",
                "NVIDIA Data Center GPU Manager, a tool and library for monitoring and managing GPUs in a cluster. The repository is Apache 2.0; some features still depend on proprietary NVIDIA drivers.",
            ),
            (
                "gpustat",
                "wookayin/gpustat",
                "A simple command-line utility for querying NVIDIA GPU status, in the spirit of nvidia-smi, implemented in Python.",
            ),
            (
                "Holistic Trace Analysis",
                "facebookresearch/HolisticTraceAnalysis",
                "A library for analyzing PyTorch traces, including GPU kernel timelines collected with Kineto or related tooling. The project is also called HTA.",
            ),
            (
                "Kineto",
                "pytorch/kineto",
                "A profiling library and GPU tracer used by the PyTorch profiler. The licence file is a BSD 3-Clause licence. The GitHub repository is archived in this snapshot.",
            ),
            (
                "nvbandwidth",
                "NVIDIA/nvbandwidth",
                "A tool for measuring memory bandwidth on NVIDIA GPUs, covering host-to-device, device-to-host and related paths.",
            ),
            (
                "nvitop",
                "XuehaiPan/nvitop",
                "An interactive NVIDIA-GPU process and utilization monitor, similar in spirit to htop, implemented in Python.",
            ),
            (
                "nvtop",
                "Syllo/nvtop",
                "An htop-like process monitor for GPUs and accelerators, with support for NVIDIA and several other vendors. The licence file is GPL-3.0.",
            ),
            (
                "NVTX",
                "NVIDIA/NVTX",
                "NVIDIA Tools Extension SDK, a C API with C++ and Python wrappers for annotating application traces that tools such as Nsight can display. The licence file is Apache 2.0 with LLVM Exceptions. The annotations are open source; Nsight itself is proprietary.",
            ),
        ],
    ),
    (
        "Portability and alternatives",
        None,
        [
            (
                "AdaptiveCpp",
                "AdaptiveCpp/AdaptiveCpp",
                "An open SYCL compiler stack, historically known as hipSYCL or Open SYCL, targeting multiple backends including CUDA and HIP. Any CUDA-like compatibility layer should be treated as experimental unless the version you use documents otherwise.",
            ),
            (
                "chipStar",
                "CHIP-SPV/chipStar",
                "Compiles and runs HIP and CUDA applications on platforms that support SPIR-V, using OpenCL or Level Zero. The licence file is the MIT licence. The project documents unsupported or partial features; do not assume complete CUDA compatibility.",
            ),
            (
                "CLBlast",
                "CNugteren/CLBlast",
                "A tuned OpenCL BLAS library, often used as a portable alternative when porting code that called cuBLAS.",
            ),
            (
                "HIP",
                "ROCm/HIP",
                "AMD's Heterogeneous-compute Interface for Portability, a C++ runtime API for writing GPU code that can target AMD GPUs and, in some builds, NVIDIA CUDA. HIP code is not automatically a drop-in of existing CUDA C++.",
            ),
            (
                "HIPIFY",
                "ROCm/HIPIFY",
                "AMD tools for translating CUDA source to HIP so code can be retargeted to ROCm. The licence file is Apache 2.0 with LLVM Exceptions. AMD porting documentation describes a porting process with manual changes and testing, not a drop-in CUDA replacement.",
            ),
            (
                "HipKittens",
                "HazyResearch/HipKittens",
                "The AMD and HIP counterpart to ThunderKittens, for writing similar tile-style kernels on AMD GPUs. This is not a drop-in compile of ThunderKittens CUDA sources.",
            ),
            (
                "Kokkos",
                "kokkos/kokkos",
                "A C++ performance-portability programming model with CUDA, HIP, SYCL and other backends. The licence file is Apache 2.0 with LLVM Exceptions. Code written in Kokkos is not automatically a drop-in of existing CUDA C++.",
            ),
            (
                "OpenCL Intercept Layer",
                "intel/opencl-intercept-layer",
                "A debugging and analysis layer that intercepts OpenCL API calls, useful when diagnosing portable GPU code.",
            ),
            (
                "OpenCL SDK",
                "KhronosGroup/OpenCL-SDK",
                "The Khronos OpenCL SDK, bundling headers, C++ bindings and utility libraries for writing OpenCL applications.",
            ),
            (
                "pocl",
                "pocl/pocl",
                "Portable Computing Language, an open-source implementation of the OpenCL standard. The licence file is the MIT licence.",
            ),
            (
                "PyOpenCL",
                "inducer/pyopencl",
                "Python wrappers for OpenCL, used to run kernels on GPUs and other OpenCL devices. The licence file is the MIT licence.",
            ),
            (
                "SYCLomatic",
                "oneapi-src/SYCLomatic",
                "A tool that assists in migrating CUDA source to SYCL. The README states that final editing and verification remain a manual process. The licence file is Apache 2.0 with LLVM Exceptions.",
            ),
            (
                "TheRock",
                "ROCm/TheRock",
                "A lightweight open-source build system for HIP and ROCm, described as the HIP Environment and ROCm Kit. The historical ROCm/ROCm repository now redirects to the archived ROCm/legacy-rocm-build tree.",
            ),
            (
                "ZLUDA",
                "vosen/ZLUDA",
                "A project whose README describes it as a drop-in replacement for running unmodified CUDA applications on non-NVIDIA GPUs. That wording is the project's claim. The repository is dual-licensed Apache 2.0 and MIT. ZLUDA is unofficial and is not a licence to the CUDA Toolkit.",
            ),
        ],
    ),
    (
        "Containers and cluster",
        None,
        [
            (
                "DCGM Exporter",
                "NVIDIA/dcgm-exporter",
                "A Prometheus exporter that publishes NVIDIA GPU metrics collected through DCGM, commonly used in Kubernetes clusters.",
            ),
            (
                "enroot",
                "NVIDIA/enroot",
                "A tool for converting and running container images as unprivileged sandboxes, often used with GPU jobs on HPC clusters.",
            ),
            (
                "GPU Operator",
                "NVIDIA/gpu-operator",
                "A Kubernetes operator that installs and manages the NVIDIA GPU driver, the Container Toolkit, the device plugin and related cluster components.",
            ),
            (
                "Kubernetes device plugin",
                "NVIDIA/k8s-device-plugin",
                "The NVIDIA device plugin for Kubernetes, which advertises GPUs to the kubelet so pods can request them.",
            ),
            (
                "NVIDIA Container Toolkit",
                "NVIDIA/nvidia-container-toolkit",
                "The toolkit that configures containers to use NVIDIA GPUs, including the container runtime hook used by Docker and other runtimes. It replaces the older nvidia-docker project.",
            ),
            (
                "nvidia-docker",
                "NVIDIA/nvidia-docker",
                "The earlier wrapper for running GPU containers with Docker. The GitHub repository is archived in this snapshot, and the README points users to the NVIDIA Container Toolkit. This snapshot last saw a push on 2023-12-06.",
            ),
            (
                "pyxis",
                "NVIDIA/pyxis",
                "A Container plugin for the Slurm workload manager, used to run containerized GPU jobs. This snapshot last saw a push on 2026-05-12.",
            ),
        ],
    ),
    (
        "Learning and courses",
        None,
        [
            (
                "GPU MODE lectures",
                "gpu-mode/lectures",
                "Lecture notes and material from the GPU MODE community, covering CUDA kernel writing and related performance topics. This snapshot last saw a push on 2026-09-09.",
            ),
            (
                "GPU MODE reference kernels",
                "gpu-mode/reference-kernels",
                "Official problem sets and reference kernels for the GPU MODE leaderboard. The licence file is the June 9 Researcher Reciprocity License, a custom licence adapted from Open RAIL-S, and is not an OSI licence.",
            ),
            (
                "GPU Puzzles",
                "srush/GPU-Puzzles",
                "A puzzle-style tutorial that teaches GPU kernel ideas through small exercises. This is a teaching repository, not a production kernel library. This snapshot last saw a push on 2024-09-01.",
            ),
            (
                "LeetGPU challenges",
                "AlphaGPU/leetgpu-challenges",
                "The public challenge set for LeetGPU, with problem descriptions, reference implementations and starter templates for CUDA and other GPU frameworks. The licence file is CC BY-NC-ND 4.0, which is not an OSI licence and does not allow commercial use or derivative works.",
            ),
            (
                "OLCF CUDA Training Series",
                "olcf/cuda-training-series",
                "Training materials that accompany the CUDA Training Series presented at ORNL and NERSC. GitHub reports no licence file. This snapshot last saw a push on 2021-10-13.",
            ),
            (
                "SGEMM CUDA",
                "siboehm/SGEMM_CUDA",
                "A step-by-step CUDA tutorial that implements and optimizes matrix multiplication from a naive kernel toward cuBLAS-level performance. This snapshot last saw a push on 2025-09-02.",
            ),
        ],
    ),
]

INTRO = {
    "NVIDIA open libraries and samples": "Open-source libraries, bindings and official samples published by NVIDIA. The CUDA Toolkit itself is proprietary and is not an entry. Many of these projects still need that toolkit, or another proprietary NVIDIA library, to build or run.\\n",
    "Kernel DSLs and compilers": "Languages and compilers for writing GPU kernels at a higher level than raw CUDA C++, plus related ML compiler stacks with CUDA or other GPU backends.\\n",
    "Attention and LLM kernels": "High-performance attention, GEMM, quantization and communication kernels used in large-language-model training and inference. FlashAttention and xFormers are also listed in Awesome Craft ImageGen. DeepEP, DeepGEMM and FlashMLA are also listed in Awesome Craft CodeGen and Awesome Craft DeepSeek. Serving engines such as vLLM belong in Awesome Craft AI.\\n",
    "Python GPU computing": "Python array, data-science and JIT libraries that compile to or call into CUDA and related GPU backends. JAX, CuPy and the RAPIDS libraries still depend on a vendor GPU stack at runtime.\\n",
    "Profiling, debugging and tooling": "Open-source monitors, tracers, annotation SDKs and bandwidth tools. Nsight Systems, Nsight Compute, CUDA-GDB and compute-sanitizer are proprietary NVIDIA tools and are not listed as entries.\\n",
    "Portability and alternatives": "Projects that retarget CUDA, or that offer a different GPU programming model such as HIP, SYCL, OpenCL or Kokkos. These are not automatically drop-in replacements for the CUDA Toolkit. SCALE is omitted because it is not published as open source.\\n",
    "Containers and cluster": "Tooling for running NVIDIA GPUs in containers, Kubernetes and HPC job schedulers.\\n",
    "Learning and courses": "Lecture series, puzzle tutorials, public problem sets and step-by-step kernel workshops. Some teaching repositories use a non-OSI licence or have no licence file; those cases are flagged in the entry text.\\n",
}


RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
