# Project guide

Each entry describes a project, its engineering results or proposed design, and how to inspect it. See [GETTING_STARTED.md](GETTING_STARTED.md) for setup.

Generated from `projects.json`; project README introductions use the same metadata.

## Index

- [hw-agent-tooling](#hw-agent-tooling)
- [eda-docker-images](#eda-docker-images)
- [eda-devcontainer](#eda-devcontainer)
- [mcp-verilog](#mcp-verilog)
- [hw-agent-skills](#hw-agent-skills)
- [hw-verification-suite](#hw-verification-suite)
- [mcp-cocotb](#mcp-cocotb)
- [mcp-yosys](#mcp-yosys)
- [mcp-rtl-review](#mcp-rtl-review)
- [mcp-openroad](#mcp-openroad)
- [mcp-gds](#mcp-gds)
- [mcp-formal](#mcp-formal)
- [mcp-fpga](#mcp-fpga)
- [mcp-spice](#mcp-spice)
- [hw-agent-scaffold](#hw-agent-scaffold)
- [gh-actions-for-hw](#gh-actions-for-hw)
- [kernel-forge](#kernel-forge)
- [agentic-asic](#agentic-asic)
- [cuda-gemm-optimization](#cuda-gemm-optimization)
- [cuda-memory-benchmark](#cuda-memory-benchmark)
- [parallel-computing-lab](#parallel-computing-lab)
- [resnet-tensorrt-bench](#resnet-tensorrt-bench)
- [triton-flash-attention-lite](#triton-flash-attention-lite)
- [lif-spiking-core](#lif-spiking-core)
- [cim-bit-serial-pe](#cim-bit-serial-pe)
- [neuro-cim-tile](#neuro-cim-tile)
- [tiny-tpu-systolic-array](#tiny-tpu-systolic-array)
- [hw-ml-tutorials](#hw-ml-tutorials)
- [rust-systems-track](#rust-systems-track)

## hw-agent-tooling

Find and choose the hardware-agent tools in this portfolio.

**Who it is for:** Engineers choosing hardware-agent tools and readers evaluating the portfolio.

**First task:** Follow the small FIFO walkthrough to see RTL review, simulation, and synthesis together.

**What to expect:** A map of the tool family, a recorded example, and links to individual tools.

**Current scope:** The hub links to checked examples, the agent benchmark and architecture comparisons. Each tool retains its own repository.

**Start here:** [FIFO walkthrough](https://github.com/zesun33/hw-agent-tooling/blob/main/examples/end-to-end-demo/README.md).

**Related projects:** [hw-agent-scaffold](https://github.com/zesun33/hw-agent-scaffold), [agentic-asic](https://github.com/zesun33/agentic-asic), [kernel-forge](https://github.com/zesun33/kernel-forge).

## eda-docker-images

Run open-source hardware tools in shared Docker or Podman images.

**Who it is for:** Hardware developers who need consistent EDA tools locally or in CI.

**First task:** Pull the Verilog image and run the counter fixture using the Quickstart.

**What to expect:** A containerized simulator and tool-version output; image downloads and builds may be substantial.

**Current scope:** Four EDA image definitions and smoke fixtures. Tool availability depends on the selected image and tag.

**Start here:** [Image Quickstart](https://github.com/zesun33/eda-docker-images/blob/main/README.md#quickstart).

**Related projects:** [eda-devcontainer](https://github.com/zesun33/eda-devcontainer), [gh-actions-for-hw](https://github.com/zesun33/gh-actions-for-hw), [mcp-verilog](https://github.com/zesun33/mcp-verilog).

## eda-devcontainer

Develop hardware projects in editor containers backed by EDA images.

**Who it is for:** VS Code or Cursor users developing RTL, circuits, FPGA, or ASIC designs.

**First task:** Open the Verilog profile in a development container and run its fixture checks.

**What to expect:** An editor environment backed by the EDA images, with extensions and workspace tasks.

**Current scope:** Development environments for four domains. A Docker or Podman runtime and the corresponding base image are required.

**Start here:** [Devcontainer Quickstart](https://github.com/zesun33/eda-devcontainer/blob/main/README.md#quickstart).

**Related projects:** [eda-docker-images](https://github.com/zesun33/eda-docker-images), [hw-agent-scaffold](https://github.com/zesun33/hw-agent-scaffold).

## mcp-verilog

Lint, compile, and simulate Verilog/SystemVerilog through an MCP server.

**Who it is for:** Hardware engineers using an MCP-capable client or coding agent.

**First task:** Configure the server in your MCP client, then call `verilog_toolchain_info` before running a design.

**What to expect:** Compiler/simulator availability, followed by diagnostics and testbench outcomes.

**Current scope:** Published MCP server. The npx command starts a stdio server that waits for a client; EDA execution also needs its documented host/container tools.

**Start here:** [Runtime requirements and configuration](https://github.com/zesun33/mcp-verilog/blob/main/README.md#execution-runtime).

**Related projects:** [mcp-rtl-review](https://github.com/zesun33/mcp-rtl-review), [mcp-cocotb](https://github.com/zesun33/mcp-cocotb), [eda-docker-images](https://github.com/zesun33/eda-docker-images).

## hw-agent-skills

Apply hardware-review and verification rubrics through coding-agent instruction files.

**Who it is for:** Engineers guiding a coding agent through RTL review, verification, or kernel analysis.

**First task:** Read the RTL reviewer rubric, then apply it to a clocked Verilog block.

**What to expect:** A concrete review checklist; copy or export the source files for your client.

**Current scope:** Eight instruction/rubric packs. These guide review behavior; executing EDA commands requires separate tools.

**Start here:** [RTL review rubric](https://github.com/zesun33/hw-agent-skills/blob/main/skills/rtl-reviewer/SKILL.md).

**Related projects:** [mcp-rtl-review](https://github.com/zesun33/mcp-rtl-review), [mcp-verilog](https://github.com/zesun33/mcp-verilog), [kernel-forge](https://github.com/zesun33/kernel-forge).

## hw-verification-suite

Reuse Python testbench components for LIF neuron tiles and AER routing.

**Who it is for:** Verification engineers building LIF neuron or AER router testbenches.

**First task:** Inspect the LIF scoreboard and compare its expected membrane state with your design.

**What to expect:** Reusable Python drivers, monitors, scoreboards, and stimulus/coverage utilities.

**Current scope:** The PyUVM scoreboard checks spikes, refractory state and membrane values. Packet ledgers cover missing, duplicated and stalled events.

**Start here:** [LIF scoreboard](https://github.com/zesun33/hw-verification-suite/blob/main/hw_verification/vip/lif/lif_scoreboard.py).

**Related projects:** [lif-spiking-core](https://github.com/zesun33/lif-spiking-core), [mcp-cocotb](https://github.com/zesun33/mcp-cocotb).

## mcp-cocotb

Run Python hardware testbenches and inspect their results through an MCP server.

**Who it is for:** Hardware engineers using an MCP-capable client or coding agent.

**First task:** Configure the server in your MCP client, then call `cocotb_toolchain_info` before running a design.

**What to expect:** Simulator/tool availability, then discovered tests and parsed pass/fail results.

**Current scope:** Published MCP server. The npx command starts a stdio server that waits for a client; EDA execution also needs its documented host/container tools.

**Start here:** [Runtime requirements and configuration](https://github.com/zesun33/mcp-cocotb/blob/main/README.md#execution-runtime).

**Related projects:** [mcp-verilog](https://github.com/zesun33/mcp-verilog), [hw-verification-suite](https://github.com/zesun33/hw-verification-suite).

## mcp-yosys

Inspect synthesis, hierarchy, and unintended latches before physical design through an MCP server.

**Who it is for:** Hardware engineers using an MCP-capable client or coding agent.

**First task:** Configure the server in your MCP client, then call `yosys_toolchain_info` before running a design.

**What to expect:** Tool availability, then synthesis statistics, hierarchy, and latch diagnostics.

**Current scope:** Synthesis, latch and loop checks, plus library-checked SPICE export with structured net identities.

**Start here:** [Runtime requirements and configuration](https://github.com/zesun33/mcp-yosys/blob/main/README.md#execution-runtime).

**Related projects:** [mcp-verilog](https://github.com/zesun33/mcp-verilog), [mcp-openroad](https://github.com/zesun33/mcp-openroad).

## mcp-rtl-review

Review RTL assignment, width, and reset rules before simulation through an MCP server.

**Who it is for:** Hardware engineers using an MCP-capable client or coding agent.

**First task:** Configure the server in your MCP client, then call `rtl_toolchain_info` before running a design.

**What to expect:** AST-backend availability, then rule findings with source locations and a review score.

**Current scope:** Published static-analysis server using a Verilator AST backend. A review score covers the implemented rules and does not replace simulation or formal properties. The npx command waits for an MCP client.

**Start here:** [Runtime requirements and configuration](https://github.com/zesun33/mcp-rtl-review/blob/main/README.md#execution-runtime).

**Related projects:** [hw-agent-skills](https://github.com/zesun33/hw-agent-skills), [mcp-verilog](https://github.com/zesun33/mcp-verilog), [mcp-formal](https://github.com/zesun33/mcp-formal).

## mcp-openroad

Run physical-design stages and inspect timing for a netlist through an MCP server.

**Who it is for:** Hardware engineers using an MCP-capable client or coding agent.

**First task:** Configure the server in your MCP client, then call `openroad_toolchain_info` before running a design.

**What to expect:** Tool availability, then placement/routing artifacts and stage-specific timing metrics.

**Current scope:** Requires a usable clock, constrained paths and measured setup and hold. Detailed SKY130 runs preserve a powered implementation reference and SPEF.

**Start here:** [Runtime requirements and configuration](https://github.com/zesun33/mcp-openroad/blob/main/README.md#execution-runtime).

**Related projects:** [mcp-yosys](https://github.com/zesun33/mcp-yosys), [mcp-gds](https://github.com/zesun33/mcp-gds), [agentic-asic](https://github.com/zesun33/agentic-asic).

## mcp-gds

Inspect layouts, stream out GDS, and run geometry or netlist checks through an MCP server.

**Who it is for:** Hardware engineers using an MCP-capable client or coding agent.

**First task:** Configure the server in your MCP client, then call `gds_toolchain_info` before running a design.

**What to expect:** Tool availability, then layout summaries and check results for the chosen inputs/decks.

**Current scope:** Nangate45 supports abstract geometry smoke tests. SKY130 uses merged cell geometry, Magic extraction and verified top-level Netgen comparisons.

**Start here:** [Runtime requirements and configuration](https://github.com/zesun33/mcp-gds/blob/main/README.md#execution-runtime).

**Related projects:** [mcp-openroad](https://github.com/zesun33/mcp-openroad), [agentic-asic](https://github.com/zesun33/agentic-asic).

## mcp-formal

Check assertions and run bounded or inductive RTL proofs through an MCP server.

**Who it is for:** Hardware engineers using an MCP-capable client or coding agent.

**First task:** Configure the server in your MCP client, then call `formal_toolchain_info` before running a design.

**What to expect:** Engine availability, then explicit proof, counterexample, unknown, error, or timeout results.

**Current scope:** Reports bounded success separately from proof mode. A passing bound covers only the stated properties and depth.

**Start here:** [Runtime requirements and configuration](https://github.com/zesun33/mcp-formal/blob/main/README.md#execution-runtime).

**Related projects:** [mcp-rtl-review](https://github.com/zesun33/mcp-rtl-review), [mcp-verilog](https://github.com/zesun33/mcp-verilog).

## mcp-fpga

Synthesize and route FPGA designs and prepare bitstreams through an MCP server.

**Who it is for:** Hardware engineers using an MCP-capable client or coding agent.

**First task:** Configure the server in your MCP client, then call `fpga_toolchain_info` before running a design.

**What to expect:** Tool availability, then synthesis/place-and-route metrics and bitstream artifacts.

**Current scope:** Published MCP server for iCE40/ECP5 flows. Programming defaults to a dry run and requires an attached board for an actual hardware check. The npx command waits for an MCP client.

**Start here:** [Runtime requirements and configuration](https://github.com/zesun33/mcp-fpga/blob/main/README.md#execution-runtime).

**Related projects:** [mcp-yosys](https://github.com/zesun33/mcp-yosys), [mcp-verilog](https://github.com/zesun33/mcp-verilog).

## mcp-spice

Run ngspice circuit netlists and retrieve measurement results through an MCP server.

**Who it is for:** Hardware engineers using an MCP-capable client or coding agent.

**First task:** Configure the server in your MCP client, then call `spice_toolchain_info` before running a design.

**What to expect:** Simulator availability, then parsed circuit measurements and execution status.

**Current scope:** Published MCP server. The npx command starts a stdio server that waits for a client; EDA execution also needs its documented host/container tools.

**Start here:** [Runtime requirements and configuration](https://github.com/zesun33/mcp-spice/blob/main/README.md#execution-runtime).

**Related projects:** [eda-docker-images](https://github.com/zesun33/eda-docker-images), [hw-agent-scaffold](https://github.com/zesun33/hw-agent-scaffold).

## hw-agent-scaffold

Create a starter RTL project and configuration for nine hardware MCP servers.

**Who it is for:** New users who want a small RTL project and the hardware MCP configuration in one step.

**First task:** Run `npx @zesun33/create-hw-agent my-asic`, inspect the generated files, then follow its README.

**What to expect:** Starter counter RTL, a testbench, a Makefile, and a client configuration for all nine MCP servers.

**Current scope:** Small and complete profiles pin three or nine published MCP packages. Local unreleased changes must be built separately.

**Start here:** [Generated project instructions](https://github.com/zesun33/hw-agent-scaffold/blob/main/template/README.md).

**Related projects:** [hw-agent-tooling](https://github.com/zesun33/hw-agent-tooling), [eda-docker-images](https://github.com/zesun33/eda-docker-images), [mcp-verilog](https://github.com/zesun33/mcp-verilog).

## gh-actions-for-hw

Run hardware checks through reusable GitHub Actions.

**Who it is for:** Repository maintainers adding hardware checks to GitHub CI.

**First task:** Copy the Verilog simulation action usage into a workflow for your RTL and testbench.

**What to expect:** A CI job that executes the selected EDA check and reports failure to GitHub.

**Current scope:** Six composite actions backed by container images. Simulation, synthesis, and physical-design checks have different inputs and prerequisites.

**Start here:** [Workflow usage](https://github.com/zesun33/gh-actions-for-hw/blob/main/README.md#usage).

**Related projects:** [eda-docker-images](https://github.com/zesun33/eda-docker-images), [mcp-verilog](https://github.com/zesun33/mcp-verilog).

## kernel-forge

Generate CUDA kernel templates and inspect correctness, timing, and modeled Roofline limits.

CUDA-visible device information; generated templates can then be checked and timed on your GPU.

The CLI runs CUDA kernels and recomputes rates from stored GEMM and copy samples. Roofline limits remain modeled estimates.

[CLI Quickstart](https://github.com/zesun33/kernel-forge/blob/main/README.md#quick-start)

Install from the checkout and run `forge doctor --json` before generating a kernel.

**Related projects:** [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization), [cuda-memory-benchmark](https://github.com/zesun33/cuda-memory-benchmark).

## agentic-asic

Trace RTL repairs from failing tests to synthesis, timing and layout checks.

The workflow records the original clock constraint, stage decisions and file hashes. An independent testbench caught an elastic-buffer bug on cycle 3 and accepted the repair over 2,062 cycles.

The SKY130 counter met 2 ns at one extracted corner and passed top-level LVS. The 32×32 register file missed timing at 10 ns.

[Elastic-buffer repair and implementation](https://github.com/zesun33/agentic-asic/blob/main/benchmark/README.md#carry-a-repair-through-implementation)

Run `./bin/asic audit results/sky130-counter/run.json` to check the preserved files and verdict.

**Related projects:** [hw-agent-scaffold](https://github.com/zesun33/hw-agent-scaffold), [mcp-openroad](https://github.com/zesun33/mcp-openroad), [mcp-gds](https://github.com/zesun33/mcp-gds).

## cuda-gemm-optimization

Benchmark five FP32 matrix multiplication implementations on an RTX A5000.

CUDA events and a kernel trace measure the impact of shared-memory and register tiling. The comparison includes small, square and rectangular inputs.

At 1024³, register tiling reached 8.10 TFLOP/s, versus 1.70 for the naive kernel and 14.07 for cuBLAS. At 128³, the naive kernel was faster than register tiling.

[Register tiling results](https://github.com/zesun33/cuda-gemm-optimization/blob/main/results/2026-12-22-rtx-a5000/README.md)

Compare the register-tiled kernel with the naive kernel and strict FP32 cuBLAS at the same matrix size.

**Related projects:** [kernel-forge](https://github.com/zesun33/kernel-forge), [cuda-memory-benchmark](https://github.com/zesun33/cuda-memory-benchmark).

## cuda-memory-benchmark

Measure how source stride affects GPU copy bandwidth with contiguous writes.

The benchmark checks the output and a guard region before recording 480 timings across 32 configurations.

On an RTX A5000, increasing stride from 1 to 8 reduced median logical bandwidth from 591.48 to 138.55 GB/s for 4,194,307 values and 256-thread blocks.

[Bandwidth measurements and raw data](https://github.com/zesun33/cuda-memory-benchmark/blob/main/results/2026-12-22-rtx-a5000/README.md)

Compare the 256-thread runs at a fixed length of 4,194,307 values.

**Related projects:** [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization), [kernel-forge](https://github.com/zesun33/kernel-forge).

## parallel-computing-lab

Check loop dependencies, barriers and parallel reductions against serial results.

Three C++ programs isolate thread creation, dependent parallel loops and the order in which partial sums become visible.

The reduction matched the serial sum with one, two and four threads. Scaling and MPI measurements remain open.

[Reduction and barrier checks](https://github.com/zesun33/parallel-computing-lab/blob/main/openmp/03_reduction.cpp)

Run `make run_all_omp` to check team creation, loop ordering and reduction results.

**Related projects:** [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization), [rust-systems-track](https://github.com/zesun33/personal-projects/tree/main/rust-systems-track).

## resnet-tensorrt-bench

Define a ResNet inference comparison across FP32, FP16 and INT8.

A benchmark specification defines the precision variants, validation targets and timing measurements.

The proposed comparison starts from a common model and preprocessing pipeline. Engine builds and performance measurements are pending.

[Precision and measurement plan](https://github.com/zesun33/resnet-tensorrt-bench/blob/main/README.md#benchmark-design)

Review the export, calibration and baseline requirements.

**Related projects:** [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization), [triton-flash-attention-lite](https://github.com/zesun33/triton-flash-attention-lite).

## triton-flash-attention-lite

Specify a tiled attention kernel with online softmax and a reference comparison.

The design separates the online update from the kernel schedule so each can be compared with a reference.

The specification covers correctness and timing criteria. Kernel implementation and measurements are pending.

[Attention benchmark design](https://github.com/zesun33/triton-flash-attention-lite/blob/main/README.md#benchmark-design)

Review the reference calculation, tiling scheme and numerical checks.

**Related projects:** [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization), [resnet-tensorrt-bench](https://github.com/zesun33/resnet-tensorrt-bench).

## lif-spiking-core

Buffer simultaneous spikes and preserve event order under backpressure in a 2×2 mesh.

A packet ledger checks event delivery through stalls and reset. Regression tests cover 544 event-timing cases and 29 cocotb simulations.

Four slots reduced burst completion from 314 to 195 clocks for 128 events. Mean latency after firing rose from 8.41 to 33.63 clocks.

[Throughput and latency results](https://github.com/zesun33/lif-spiking-core/blob/main/results/node-comparison/README.md)

Run `./scripts/compare_nodes.sh` to compare one and four firing-mask slots under identical traffic.

**Related projects:** [hw-verification-suite](https://github.com/zesun33/hw-verification-suite), [mcp-cocotb](https://github.com/zesun33/mcp-cocotb), [rust-systems-track](https://github.com/zesun33/personal-projects/tree/main/rust-systems-track).

## cim-bit-serial-pe

Compare parallel multiplication with four-cycle bit-plane accumulation for eight signed INT4 lanes.

The output range spans −448 to +512. A signed 10-bit accumulator ends at +511, so the design requires 11 bits.

Each reference model covers 399 transactions, including all 256 scalar pairs. The shared bench checks the interface. Both RTL datapaths remain open.

[Arithmetic and cycle contract](https://github.com/zesun33/cim-bit-serial-pe/blob/main/ARCHITECTURE.md)

Run `./scripts/verify.sh` to compare independent arithmetic models and check injected errors.

**Related projects:** [tiny-tpu-systolic-array](https://github.com/zesun33/tiny-tpu-systolic-array), [neuro-cim-tile](https://github.com/zesun33/neuro-cim-tile).

## neuro-cim-tile

Specify a proposed compute-in-memory tile and its digital/device-model boundaries.

**Who it is for:** Researchers planning the boundaries between digital accumulation and CIM device models.

**First task:** Trace the proposed row-driver, crossbar, accumulator, and activation interfaces.

**What to expect:** A hierarchy/interface proposal for a future tile model and digital implementation.

**Current scope:** Architecture draft only. RTL, behavioral device models, calibration data, and verification are future work.

**Start here:** [Tile hierarchy proposal](https://github.com/zesun33/neuro-cim-tile/blob/main/ARCHITECTURE.md).

**Related projects:** [cim-bit-serial-pe](https://github.com/zesun33/cim-bit-serial-pe), [lif-spiking-core](https://github.com/zesun33/lif-spiking-core).

## tiny-tpu-systolic-array

Model signed matrix multiplication with nearest-neighbor forwarding and output-stationary accumulation.

The timing model checks skew and drain behavior against direct multiplication and detects four injected faults.

The software models agree on 144 products at 2×2 and 23 each at 4×4 and 8×8. The SystemVerilog monitor runs on replayed vectors. RTL implementation remains open.

[Wavefront timing and interface](https://github.com/zesun33/tiny-tpu-systolic-array/blob/main/ARCHITECTURE.md)

Run `python3 -B tests/model.py --trace` to inspect operand movement and partial sums by clock.

**Related projects:** [cim-bit-serial-pe](https://github.com/zesun33/cim-bit-serial-pe), [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization).

## hw-ml-tutorials

Test hardware interfaces with executable reference models, SystemVerilog monitors and injected faults.

Five monitor configurations cover GCD, parallel and serial INT4 dot products, signed matrix multiplication and RV32I subset instruction retirement.

The monitors detected all 35 injected faults on replayed transactions. The event-counter RTL also passed a separate positive test and failed on the injected bug.

[Verification results and fault coverage](https://github.com/zesun33/hw-ml-tutorials/blob/main/VERIFIED.md)

Run `./scripts/verify.sh --course` with the INT4 and systolic repositories alongside this checkout.

**Related projects:** [hw-agent-scaffold](https://github.com/zesun33/hw-agent-scaffold), [mcp-rtl-review](https://github.com/zesun33/mcp-rtl-review), [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization), [kernel-forge](https://github.com/zesun33/kernel-forge), [lif-spiking-core](https://github.com/zesun33/lif-spiking-core).

## rust-systems-track

Specify packed integer GEMM and a reference model for spiking RTL.

The design defines a CPU matrix kernel and a cycle-level reference for neuron state and address-event routing.

Both projects are proposals. The acceptance criteria cover arithmetic agreement and event ordering.

[Validation criteria](https://github.com/zesun33/personal-projects/blob/main/rust-systems-track/README.md#validation-criteria)

Compare the proposed arithmetic and event-stream validation strategies.

**Related projects:** [parallel-computing-lab](https://github.com/zesun33/parallel-computing-lab), [lif-spiking-core](https://github.com/zesun33/lif-spiking-core).
