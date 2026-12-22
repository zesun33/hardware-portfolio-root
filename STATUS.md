# Portfolio status

Generated from `projects.json` by `python3 scripts/generate_catalog.py`.

The table distinguishes available tools and results from projects in development and proposals. See [recorded results](IMPLEMENTATION.md) for the measurements and test conditions.

| Family | Shipped | Active | Planned |
|---|---:|---:|---:|
| Hardware agent tooling | 18 | 0 | 0 |
| ML systems | 0 | 3 | 2 |
| Silicon designs | 1 | 2 | 1 |
| Verification experiments | 0 | 1 | 0 |
| Rust systems | 0 | 0 | 1 |

| Project | Artifact | Verification entry point | Next milestone |
|---|---|---|---|
| [hw-agent-tooling](https://github.com/zesun33/hw-agent-tooling) | Tool directory | `./scripts/verify.sh --quick` | Maintain regression coverage and distribution consistency |
| [eda-docker-images](https://github.com/zesun33/eda-docker-images) | EDA environment | `./scripts/verify.sh --release` | Maintain regression coverage and distribution consistency |
| [eda-devcontainer](https://github.com/zesun33/eda-devcontainer) | EDA environment | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-verilog](https://github.com/zesun33/mcp-verilog) | MCP server | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [hw-agent-skills](https://github.com/zesun33/hw-agent-skills) | Review guidelines | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [hw-verification-suite](https://github.com/zesun33/hw-verification-suite) | Verification library | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-cocotb](https://github.com/zesun33/mcp-cocotb) | MCP server | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-yosys](https://github.com/zesun33/mcp-yosys) | MCP server | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-rtl-review](https://github.com/zesun33/mcp-rtl-review) | MCP server | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-openroad](https://github.com/zesun33/mcp-openroad) | MCP server | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-gds](https://github.com/zesun33/mcp-gds) | MCP server | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-formal](https://github.com/zesun33/mcp-formal) | MCP server | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-fpga](https://github.com/zesun33/mcp-fpga) | MCP server | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-spice](https://github.com/zesun33/mcp-spice) | MCP server | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [hw-agent-scaffold](https://github.com/zesun33/hw-agent-scaffold) | Project generator | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [gh-actions-for-hw](https://github.com/zesun33/gh-actions-for-hw) | CI automation | `python3 -B openroad-pnr/test_run.py Flow.test_timing Flow.test_invalid_inputs Flow.test_stale_or_failed_outputs` | Maintain regression coverage and distribution consistency |
| [kernel-forge](https://github.com/zesun33/kernel-forge) | Profiling CLI | `./scripts/verify.sh` | Expand measured kernel cases and GPU reference coverage |
| [agentic-asic](https://github.com/zesun33/agentic-asic) | ASIC workflow | `./scripts/verify.sh` | Resolve large-design routing and test broader repair tasks |
| [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization) | Measured benchmark | `./scripts/verify.sh` | Investigate the small-matrix slowdown and collect occupancy counters |
| [cuda-memory-benchmark](https://github.com/zesun33/cuda-memory-benchmark) | Measured benchmark | `./scripts/verify.sh` | Extend from logical bandwidth to measured memory transactions |
| [parallel-computing-lab](https://github.com/zesun33/parallel-computing-lab) | Tested implementation | `make run_all_omp` | Measure scaling with fixed affinity across thread counts |
| [resnet-tensorrt-bench](https://github.com/zesun33/resnet-tensorrt-bench) | Design proposal | not configured | Implement model export and a measured TensorRT baseline |
| [triton-flash-attention-lite](https://github.com/zesun33/triton-flash-attention-lite) | Design proposal | not configured | Implement and check the first attention kernel |
| [lif-spiking-core](https://github.com/zesun33/lif-spiking-core) | RTL simulation | `./scripts/verify.sh` | Compare physical timing and event latency under additional workloads |
| [cim-bit-serial-pe](https://github.com/zesun33/cim-bit-serial-pe) | Executable reference model | `./scripts/verify.sh --bench` | Write and check both RTL datapaths against the reference |
| [neuro-cim-tile](https://github.com/zesun33/neuro-cim-tile) | Architecture proposal | not configured | Implement and verify the digital periphery before adding calibrated device models |
| [tiny-tpu-systolic-array](https://github.com/zesun33/tiny-tpu-systolic-array) | Executable reference model | `./scripts/verify.sh --bench` | Implement the manual 2×2 datapath and verify pipeline skew |
| [hw-ml-tutorials](https://github.com/zesun33/hw-ml-tutorials) | Verification harness | `./scripts/verify.sh` → `./scripts/verify.sh --course` → `npm ci` → `npm run mcp` | Check functional RTL against the existing transaction monitors |
| [rust-systems-track](rust-systems-track/README.md) | Design proposal | not configured | Specify packed operand layout and a bit-exact integer reference |
