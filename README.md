# Hardware design, verification and GPU performance

I build tools that connect hardware design decisions to reproducible tests. My work spans RTL automation, neuromorphic processors and CUDA kernels.

## Selected results

| Project | Engineering result | Evidence |
|---|---|---|
| [Agentic ASIC](https://github.com/zesun33/agentic-asic) | An independent scoreboard caught a stalled-buffer bug on cycle 3. The repair passed 2,062 cycles and met the 2 ns target in three global-route estimates. | [Repair and physical comparison](https://github.com/zesun33/agentic-asic/blob/main/benchmark/README.md#carry-a-repair-through-implementation) |
| [Spiking processor](https://github.com/zesun33/lif-spiking-core) | A four-slot queue delivered 128 events in 195 clocks, down from 314. Mean latency rose from 8.41 to 33.63 clocks. | [Traffic and queue-depth study](https://github.com/zesun33/lif-spiking-core/blob/main/results/node-comparison/README.md) |
| [CUDA GEMM](https://github.com/zesun33/cuda-gemm-optimization) | Register tiling reached 8.10 TFLOP/s at 1024³ on an RTX A5000. The naive kernel reached 1.70 and cuBLAS reached 14.07. | [Five-kernel comparison](https://github.com/zesun33/cuda-gemm-optimization/blob/main/results/2026-12-22-rtx-a5000/README.md) |
| [Hardware verification](https://github.com/zesun33/hw-ml-tutorials) | Five SystemVerilog monitor configurations detected 35 injected faults across arithmetic, matrix and instruction-retirement interfaces. | [Executed checks](https://github.com/zesun33/hw-ml-tutorials/blob/main/VERIFIED.md) |

[Implementation results](IMPLEMENTATION.md) include the test conditions, counterexamples and reproduction commands. The [project guide](PROJECT_GUIDE.md) covers the rest of the portfolio.

## Reproduce the work

Use **Python 3.12 and Node.js 22** for a new setup. See [runtime requirements](GETTING_STARTED.md#choose-a-development-environment), the [Windows guide](https://github.com/zesun33/hw-ml-tutorials/blob/main/WINDOWS.md) and the [hardware workflows](https://github.com/zesun33/hw-ml-tutorials#reproduce-the-experiments). Build from source to reproduce these results. npm packages follow a separate release cycle.

- Website: [zesun33.github.io](https://zesun33.github.io)
- Landing page for the agent-tooling family: [zesun33/hw-agent-tooling](https://github.com/zesun33/hw-agent-tooling)

You can use any individual repository directly. Clone this catalog when you want the full project map and local workspace:

```bash
git clone https://github.com/zesun33/personal-projects.git
cd personal-projects
```

Open `personal-projects.code-workspace` in Cursor / VS Code for a multi-root workspace over the local checkouts below.

## Organization and consistency

[`projects.json`](projects.json) owns repository metadata. Generate workspace profiles, project tables, status, and checkout ignores from it:

```bash
python3 scripts/generate_catalog.py
python3 scripts/generate_project_guides.py
python3 scripts/export_website.py --website ../personal-website
python3 scripts/check_catalog.py
python3 scripts/check_catalog.py --network
```

Use `--catalog-only` for a fresh parent clone or CI without child checkouts. README orientation sections and `PROJECT_GUIDE.md` share the `guide` metadata in `projects.json`; `generate_project_guides.py` updates only marked sections and preserves the rest of each README. Use its `--check` option to inspect drift. See [`STATUS.md`](STATUS.md) for maturity/next milestones, [`DEPENDENCIES.md`](DEPENDENCIES.md) for project relationships, and [`SYNC.md`](SYNC.md) for the cross-machine workflow.

See [`UPGRADES.md`](UPGRADES.md) for portable GPU selection, measured GEMM comparisons, hardware evidence definitions, and npm release automation.

See [`NPM_RELEASES.md`](NPM_RELEASES.md) for batch trusted-publisher setup and separate release workflows for the ten published npm packages.

Each project keeps a separate GitHub repository and Git history. After pulling the parent on another machine, clone/pull the child repositories separately:

```bash
git pull --ff-only
python3 scripts/sync_projects.py --clone-missing --pull --dry-run
python3 scripts/sync_projects.py --clone-missing --pull
```

The sync helper leaves dirty or divergent repositories untouched. Local notes, caches, container images and installed packages are not transferred by the catalog pull.

| Workspace | Focus |
|---|---|
| [`personal-projects.code-workspace`](personal-projects.code-workspace) | All catalog projects |
| [`hardware-agent.code-workspace`](hardware-agent.code-workspace) | MCP servers, skills, EDA runtimes, scaffold, CI, and orchestrator |
| [`silicon-designs.code-workspace`](silicon-designs.code-workspace) | Neuromorphic/CIM/systolic designs and supporting tools |
| [`ml-systems.code-workspace`](ml-systems.code-workspace) | CUDA, memory systems, OpenMP, TensorRT, Triton, and kernel-forge |
| [`rust-track.code-workspace`](rust-track.code-workspace) | Design notes for integer GEMM and spiking RTL co-verification |

The runner reads verification commands from the catalog and reports uncovered projects separately:

```bash
./scripts/verify_portfolio_full.sh --list
./scripts/verify_portfolio_full.sh --project hw-agent-scaffold
python3 scripts/check_npm.py
```

Full EDA/GPU tests have runtime prerequisites. The RTL-review backend fix and published npm release are recorded in [`SYNC.md`](SYNC.md#rtl-review-runtime-compatibility-released-as-022-on-2026-10-01).

<!-- BEGIN GENERATED PROJECT CATALOG -->

## Hardware agent tooling

| Project | Engineering focus | Artifact | Distribution |
|---|---|---|---|
| [hw-agent-tooling](https://github.com/zesun33/hw-agent-tooling) | Find and choose the hardware-agent tools in this portfolio | Tool directory | GitHub source |
| [eda-docker-images](https://github.com/zesun33/eda-docker-images) | Run open-source hardware tools in shared Docker or Podman images | EDA environment | GitHub source |
| [eda-devcontainer](https://github.com/zesun33/eda-devcontainer) | Develop hardware projects in editor containers backed by EDA images | EDA environment | GitHub source |
| [mcp-verilog](https://github.com/zesun33/mcp-verilog) | Lint, compile, and simulate Verilog/SystemVerilog through an MCP server | MCP server | [npm](https://www.npmjs.com/package/@zesun33/mcp-verilog) |
| [hw-agent-skills](https://github.com/zesun33/hw-agent-skills) | Apply hardware-review and verification rubrics through coding-agent instruction files | Review guidelines | Source files (no npm package) |
| [hw-verification-suite](https://github.com/zesun33/hw-verification-suite) | Reuse Python testbench components for LIF neuron tiles and AER routing | Verification library | GitHub source |
| [mcp-cocotb](https://github.com/zesun33/mcp-cocotb) | Run Python hardware testbenches and inspect their results through an MCP server | MCP server | [npm](https://www.npmjs.com/package/@zesun33/mcp-cocotb) |
| [mcp-yosys](https://github.com/zesun33/mcp-yosys) | Inspect synthesis, hierarchy, and unintended latches before physical design through an MCP server | MCP server | [npm](https://www.npmjs.com/package/@zesun33/mcp-yosys) |
| [mcp-rtl-review](https://github.com/zesun33/mcp-rtl-review) | Review RTL assignment, width, and reset rules before simulation through an MCP server | MCP server | [npm](https://www.npmjs.com/package/@zesun33/mcp-rtl-review) |
| [mcp-openroad](https://github.com/zesun33/mcp-openroad) | Run physical-design stages and inspect timing for a netlist through an MCP server | MCP server | [npm](https://www.npmjs.com/package/@zesun33/mcp-openroad) |
| [mcp-gds](https://github.com/zesun33/mcp-gds) | Inspect layouts, stream out GDS, and run geometry or netlist checks through an MCP server | MCP server | [npm](https://www.npmjs.com/package/@zesun33/mcp-gds) |
| [mcp-formal](https://github.com/zesun33/mcp-formal) | Check assertions and run bounded or inductive RTL proofs through an MCP server | MCP server | [npm](https://www.npmjs.com/package/@zesun33/mcp-formal) |
| [mcp-fpga](https://github.com/zesun33/mcp-fpga) | Synthesize and route FPGA designs and prepare bitstreams through an MCP server | MCP server | [npm](https://www.npmjs.com/package/@zesun33/mcp-fpga) |
| [mcp-spice](https://github.com/zesun33/mcp-spice) | Run ngspice circuit netlists and retrieve measurement results through an MCP server | MCP server | [npm](https://www.npmjs.com/package/@zesun33/mcp-spice) |
| [hw-agent-scaffold](https://github.com/zesun33/hw-agent-scaffold) | Create a starter RTL project and configuration for nine hardware MCP servers | Project generator | [npm](https://www.npmjs.com/package/@zesun33/create-hw-agent) |
| [gh-actions-for-hw](https://github.com/zesun33/gh-actions-for-hw) | Run hardware checks through reusable GitHub Actions | CI automation | GitHub source |
| [kernel-forge](https://github.com/zesun33/kernel-forge) | Generate CUDA kernel templates and inspect correctness, timing, and modeled Roofline limits | Profiling CLI | GitHub source |
| [agentic-asic](https://github.com/zesun33/agentic-asic) | Trace RTL repairs from failing tests to synthesis, timing and layout checks | ASIC workflow | GitHub source |

## ML systems

| Project | Engineering focus | Artifact | Distribution |
|---|---|---|---|
| [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization) | Benchmark five FP32 matrix multiplication implementations on an RTX A5000 | Measured benchmark | GitHub source |
| [cuda-memory-benchmark](https://github.com/zesun33/cuda-memory-benchmark) | Measure how source stride affects GPU copy bandwidth with contiguous writes | Measured benchmark | GitHub source |
| [parallel-computing-lab](https://github.com/zesun33/parallel-computing-lab) | Check loop dependencies, barriers and parallel reductions against serial results | Tested implementation | GitHub source |
| [resnet-tensorrt-bench](https://github.com/zesun33/resnet-tensorrt-bench) | Define a ResNet inference comparison across FP32, FP16 and INT8 | Design proposal | GitHub source |
| [triton-flash-attention-lite](https://github.com/zesun33/triton-flash-attention-lite) | Specify a tiled attention kernel with online softmax and a reference comparison | Design proposal | GitHub source |

## Silicon designs

| Project | Engineering focus | Artifact | Distribution |
|---|---|---|---|
| [lif-spiking-core](https://github.com/zesun33/lif-spiking-core) | Buffer simultaneous spikes and preserve event order under backpressure in a 2×2 mesh | RTL simulation | GitHub source |
| [cim-bit-serial-pe](https://github.com/zesun33/cim-bit-serial-pe) | Compare parallel multiplication with four-cycle bit-plane accumulation for eight signed INT4 lanes | Executable reference model | GitHub source |
| [neuro-cim-tile](https://github.com/zesun33/neuro-cim-tile) | Specify a proposed compute-in-memory tile and its digital/device-model boundaries | Architecture proposal | GitHub source |
| [tiny-tpu-systolic-array](https://github.com/zesun33/tiny-tpu-systolic-array) | Model signed matrix multiplication with nearest-neighbor forwarding and output-stationary accumulation | Executable reference model | GitHub source |

## Verification experiments

| Project | Engineering focus | Artifact | Distribution |
|---|---|---|---|
| [hw-ml-tutorials](https://github.com/zesun33/hw-ml-tutorials) | Test hardware interfaces with executable reference models, SystemVerilog monitors and injected faults | Verification harness | GitHub source |

## Rust systems

| Project | Engineering focus | Artifact | Distribution |
|---|---|---|---|
| [rust-systems-track](rust-systems-track/README.md) | Specify packed integer GEMM and a reference model for spiking RTL | Design proposal | Design notes |

<!-- END GENERATED PROJECT CATALOG -->

## Layout

Locally, sibling repos live under this directory (each with its own `.git`). The parent ignores those directories so they are not nested gitlinks. See [hw-agent-tooling](https://github.com/zesun33/hw-agent-tooling) for the agent-tooling roadmap and [zesun33.github.io](https://zesun33.github.io) for the personal site.
