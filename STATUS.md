# Portfolio status

Generated from `projects.json` by `python3 scripts/generate_catalog.py`.

Maturity reflects the repository roadmap. It is not a fresh test result, silicon fabrication claim, or physical signoff verdict.

| Family | Shipped | Active | Planned | Learning |
|---|---:|---:|---:|---:|
| Hardware agent tooling | 18 | 0 | 0 | 0 |
| ML systems | 0 | 3 | 2 | 0 |
| Silicon designs | 1 | 2 | 1 | 0 |
| Practical tutorials | 0 | 1 | 0 | 0 |
| Rust systems | 0 | 0 | 0 | 1 |

| Project | Status | Verification entry point | Next milestone |
|---|---|---|---|
| [hw-agent-tooling](https://github.com/zesun33/hw-agent-tooling) | shipped | `./scripts/verify.sh --quick` | Maintain regression coverage and distribution consistency |
| [eda-docker-images](https://github.com/zesun33/eda-docker-images) | shipped | `./scripts/verify.sh --release` | Maintain regression coverage and distribution consistency |
| [eda-devcontainer](https://github.com/zesun33/eda-devcontainer) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-verilog](https://github.com/zesun33/mcp-verilog) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [hw-agent-skills](https://github.com/zesun33/hw-agent-skills) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [hw-verification-suite](https://github.com/zesun33/hw-verification-suite) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-cocotb](https://github.com/zesun33/mcp-cocotb) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-yosys](https://github.com/zesun33/mcp-yosys) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-rtl-review](https://github.com/zesun33/mcp-rtl-review) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-openroad](https://github.com/zesun33/mcp-openroad) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-gds](https://github.com/zesun33/mcp-gds) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-formal](https://github.com/zesun33/mcp-formal) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-fpga](https://github.com/zesun33/mcp-fpga) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [mcp-spice](https://github.com/zesun33/mcp-spice) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [hw-agent-scaffold](https://github.com/zesun33/hw-agent-scaffold) | shipped | `./scripts/verify.sh` | Maintain regression coverage and distribution consistency |
| [gh-actions-for-hw](https://github.com/zesun33/gh-actions-for-hw) | shipped | `python3 -B openroad-pnr/test_run.py Flow.test_timing Flow.test_invalid_inputs Flow.test_stale_or_failed_outputs` | Maintain regression coverage and distribution consistency |
| [kernel-forge](https://github.com/zesun33/kernel-forge) | shipped | `./scripts/verify.sh` | Expand measured kernel cases and GPU reference coverage |
| [agentic-asic](https://github.com/zesun33/agentic-asic) | shipped | `./scripts/verify.sh` | Resolve large-design routing and test broader repair tasks |
| [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization) | active | `./scripts/verify.sh` | Investigate the small-matrix slowdown and collect occupancy counters |
| [cuda-memory-benchmark](https://github.com/zesun33/cuda-memory-benchmark) | active | `./scripts/verify.sh` | Extend from logical bandwidth to measured memory transactions |
| [parallel-computing-lab](https://github.com/zesun33/parallel-computing-lab) | active | `make run_all_omp` | Measure scaling with fixed affinity across thread counts |
| [resnet-tensorrt-bench](https://github.com/zesun33/resnet-tensorrt-bench) | planned | not configured | Implement model export and a measured TensorRT baseline |
| [triton-flash-attention-lite](https://github.com/zesun33/triton-flash-attention-lite) | planned | not configured | Implement and check the first attention kernel |
| [lif-spiking-core](https://github.com/zesun33/lif-spiking-core) | shipped | `./scripts/verify.sh` | Compare physical timing and event latency under additional workloads |
| [cim-bit-serial-pe](https://github.com/zesun33/cim-bit-serial-pe) | active | `./scripts/verify.sh --bench` | Write and check both RTL datapaths against the reference |
| [neuro-cim-tile](https://github.com/zesun33/neuro-cim-tile) | planned | not configured | Implement and verify the digital periphery before adding calibrated device models |
| [tiny-tpu-systolic-array](https://github.com/zesun33/tiny-tpu-systolic-array) | active | `./scripts/verify.sh --bench` | Implement the manual 2×2 datapath and verify pipeline skew |
| [hw-ml-tutorials](https://github.com/zesun33/hw-ml-tutorials) | active | `./scripts/verify.sh` → `./scripts/verify.sh --course` → `npm ci` → `npm run mcp` | Implement the manual GCD core and inspect its first waveform |
| [rust-systems-track](rust-systems-track/README.md) | learning | learning | Finish Book chapters 1–2 and rustlings intro/variables (private) |
