# Hardware portfolio implementation

Engineering snapshot, 22 December 2026. The parent catalog covers 29 projects. Twenty-five have executable checks. Each codebase keeps its own history. The website uses the same catalog. Public npm packages may still contain earlier behavior.

## Three projects to demonstrate

| Project | Start with | What to say about it |
|---|---|---|
| Agentic ASIC | [The elastic-buffer experiment](https://github.com/zesun33/agentic-asic/blob/a9a79c56065736897a10288c82d9f4e38bbc488f/benchmark/README.md#carry-a-repair-through-implementation) | A wrong readiness expression dropped or repeated transactions. An agent changed one expression. A separate bench caught the original on cycle 3, then accepted 2,062 cycles. The evaluator compared three implementations at 2 ns. |
| Spiking processor | [The node comparison](https://github.com/zesun33/lif-spiking-core/blob/fe20f84eda5177d723cabad9ed81435dfe72c1ed/results/node-comparison/README.md) | Four queued firing masks reduced burst completion from 314 to 195 clocks for 128 events. Mean post-firing latency increased from 8.41 to 33.63 clocks. The paced workload showed no improvement. |
| GPU performance | [Stride measurements](https://github.com/zesun33/cuda-memory-benchmark/blob/781dbd32f86b45468976f576793c2aa5544d34ba/results/2026-12-22-rtx-a5000/README.md) and [register tiling](https://github.com/zesun33/cuda-gemm-optimization/blob/bdcf76b9eed4d42f4069ab3d6f2a608398de9b00/results/2026-12-22-rtx-a5000/README.md) | A 4×4 per-thread tile achieved 8.10 TFLOP/s on 1024³ FP32 GEMM, ahead of naive at 1.70 and behind cuBLAS at 14.07. At 128³ naive won over register tiling. |

The following commands run from the [portfolio workspace](README.md) with the [child repositories checked out](SYNC.md#fresh-checkout).

## Reproduce the engineering evidence

### ASIC workflow

```sh
python3 -B scripts/check_catalog.py
python3 -B -m unittest discover -s tests
python3 -B scripts/verify_eda.py --pdk "$PDK_ROOT" --out /tmp/eda-fresh-run
cd agentic-asic
./bin/asic audit results/sky130-counter/run.json
PYTHONPATH=src python3 -m benchmark.replay
PYTHONPATH=src python3 -m benchmark.implement runs/new-buffer
```

Use a fresh output path each time. The clean verifier takes a snapshot of Git-tracked and new nonignored files in each working tree. It installs locked dependencies with npm ci, builds TypeScript and rejects empty, incomplete or failed test suites. It then installs the local npm archives separately and performs real MCP initialization, tool discovery, toolchain calls and ASIC integration tests with explicit paths. It needs Podman, the images in the [environment manifest](https://github.com/zesun33/agentic-asic/blob/a9a79c56065736897a10288c82d9f4e38bbc488f/results/eda-manifest.json), Node 22 and a PDK revision containing sky130A. The manifest records the original build. The table links to the source revisions used in the final check. After the last packaging changes, the Python suite passed 48 units and 11 live tests against each server set. A temporary installation of the wheel also passed the demo and audit. The final counts are under final_python_verification in the manifest. For simultaneous physical jobs, give each job a separate copy of the PDK to avoid conflicting SELinux labels.

| MCP server | Unit | Live | Regression covered |
|---|---:|---:|---|
| [RTL review](https://github.com/zesun33/mcp-rtl-review/tree/728f144e768525f7f8aa359050e0757c9a78f9fb) | 34 | 15 | Signedness, synchronous reset, failed lint |
| [Verilog](https://github.com/zesun33/mcp-verilog/tree/7c1d1ac4edb3db9a24cddb5586a53995fca55301) | 13 | 14 | Compile-only results, silent and contradictory benches |
| [cocotb](https://github.com/zesun33/mcp-cocotb/tree/9ea0940fddb5bd7bcb7b4b37062250df5bcc9c8c) | 8 | 9 | Fresh XML, empty failure tags, skipped and executed counts |
| [Yosys](https://github.com/zesun33/mcp-yosys/tree/2ee31251696ee497c4773ef5d02e64652f76e153) | 16 | 14 | Structured net identities, port order, power and stale outputs |
| [Formal](https://github.com/zesun33/mcp-formal/tree/4437371612fdb9ee7d2c5e4c2bddf8ac089e2509) | 5 | 10 | Bounded versus inductive success and missing properties |
| [FPGA](https://github.com/zesun33/mcp-fpga/tree/711da4cd26a9ab8ebca801bf7743ea01d831df96) | 7 | 5 | Fresh bitstream and separate programming status |
| [SPICE](https://github.com/zesun33/mcp-spice/tree/7d12cbb6f251fa446c9a15daefa60c2bf7a3ceea) | 4 | 4 | RC sine and step values within 0.5 mV |
| [OpenROAD](https://github.com/zesun33/mcp-openroad/tree/1ba99a2980a63bceeb8e002c06e17bb276e500f1) | 25 | 14 | Clocks, real constrained paths, setup and hold, routing evidence |
| [GDS](https://github.com/zesun33/mcp-gds/tree/e53446ef586589563c2acc4b456fafc12e29200f) | 8 | 14 | Top-level Netgen comparison, DRC and malformed inputs |
| **Total** | **120** | **99** | No skips |

An independent review ran current tests on the earlier implementations. It reproduced false positives for a changed clock, stale data, failed physical checks, bounded assertions and a broken hierarchical comparison. Some tests for new APIs cannot run on old code. The earlier analog implementation already passed the analytic RC controls. The checks establish regression coverage, with no claim that every new assertion found a pre-existing defect.

The [two-nanosecond SKY130 counter](https://github.com/zesun33/agentic-asic/blob/a9a79c56065736897a10288c82d9f4e38bbc488f/results/sky130-counter/run.json) passed a single nominal extracted corner with +0.958 ns setup and +0.271 ns hold, zero KLayout markers and matching top-level counts of 16 devices and 20 nets. The [32×32 file](https://github.com/zesun33/agentic-asic/blob/a9a79c56065736897a10288c82d9f4e38bbc488f/results/register-file/README.md) failed estimated timing at 10 ns. Its separate detailed route was interrupted. Do not claim layout closure for the register file.

The [blinded study](https://github.com/zesun33/agentic-asic/blob/a9a79c56065736897a10288c82d9f4e38bbc488f/benchmark/README.md) had 54 scored model responses from nine sessions and six deterministic baselines. Every model condition scored 18/18. Simulator output was identical across interfaces. A new experiment should require genuinely different tool choices, unseen defects and paired correct reports. This study cannot support ranking the interfaces.

### Spiking network

```sh
./hw-verification-suite/scripts/verify.sh
./lif-spiking-core/scripts/verify.sh
./lif-spiking-core/scripts/check_mutation.sh
./lif-spiking-core/scripts/compare_nodes.sh
```

Event flow is neuron pipeline → reserved firing-mask slots → ordered serializer → stall-stable router → destination ledger. The previous design failed 49 distinct-neuron and three repeated-neuron cases. The buffered design passed 504 + 40 cases and 29 cocotb simulations, including the original 23. A deliberate membrane error tripped the scoreboard on cycle 69. The 32-spike mesh drained in 37 clocks under its directed assumptions. The [verification notes](https://github.com/zesun33/lif-spiking-core/blob/fe20f84eda5177d723cabad9ed81435dfe72c1ed/VERIFICATION.md) define these bounds. The architecture comparison reports pre-placement timing and sampled I/O transitions. Power, post-route timing and general liveness remain open.

### GPU and CPU measurements

```sh
./kernel-forge/bin/forge measurements cuda-memory-benchmark/results/2026-12-22-rtx-a5000/bandwidth.csv
./kernel-forge/bin/forge measurements cuda-gemm-optimization/results/2026-12-22-rtx-a5000/results.json
OMP_NUM_THREADS=4 make -C parallel-computing-lab run_all_omp
```

The replay reads existing samples without a GPU. For new runs on the shared server use only permitted physical GPUs 4–7, with the physical UUID inherited by every child. The recorded measurements used device 4. Run the CUDA suites separately from other GPU workloads.

```sh
export CUDA_VISIBLE_DEVICES="$(nvidia-smi -i 4 --query-gpu=uuid --format=csv,noheader)"
export CUDA_ARCH=sm_86
python3 -B scripts/verify_portfolio.py --include-gpu --project cuda-memory-benchmark
python3 -B scripts/verify_portfolio.py --include-gpu --project cuda-gemm-optimization
```

The copy benchmark checked 32 configurations and retained 480 samples. Stride eight reduced logical bandwidth from 591.48 to 138.55 GB/s for 4,194,307 values and 256-thread blocks. Nsight Systems gives GEMM timing. Nsight Compute hardware counters were restricted. The traces do not establish cache behavior or achieved occupancy.

## Personal learning track

Run the [GCD lesson](https://github.com/zesun33/hw-ml-tutorials/blob/71e66e0488a78423997178cda9070c1669c48acd/courses/university-asic/02-run-the-bench.md) first. Predict the sequence for 48 and 18. Compare it with the model and sketch the request, busy and stalled-response behavior before writing RTL.

```sh
./hw-ml-tutorials/scripts/lab.sh gcd --models
./hw-ml-tutorials/scripts/verify.sh --course
```

| Exercise | Verified infrastructure | First implementation still belongs to the learner |
|---|---|---|
| GCD | 362 cases, including all 225 positive four-bit pairs and 4,094 subtractions | [Datapath, controller and handshakes](https://github.com/zesun33/hw-ml-tutorials/blob/71e66e0488a78423997178cda9070c1669c48acd/courses/university-asic/gcd/gcd_core.sv) |
| Signed INT4 | 399 transactions for each variant, all 256 scalar pairs, −448 and +512 | [Parallel and serial versions](https://github.com/zesun33/cim-bit-serial-pe/blob/99653ca2d4bb438a78a28da28ee5fb1e44a78eb4/ARCHITECTURE.md) |
| Signed INT8 | 144 2×2 products plus 4×4 and 8×8 model checks | [Skew and output-stationary accumulation](https://github.com/zesun33/tiny-tpu-systolic-array/blob/dc3cd8a2db2b14cd47aceb9323f2f05207569ef5/ARCHITECTURE.md) |
| Educational RV32I subset | 22 retired instructions from a 14-word program | [Core, then accelerator integration](https://github.com/zesun33/hw-ml-tutorials/blob/71e66e0488a78423997178cda9070c1669c48acd/courses/university-asic/04-rv32.md) |

The [course verification record](https://github.com/zesun33/hw-ml-tutorials/blob/71e66e0488a78423997178cda9070c1669c48acd/VERIFIED.md) distinguishes replay, deliberately broken controls and unfinished student RTL. After each manual attempt, repeat it independently with MCP and compare correctness, latency, area and timing using the same inputs. Formal proofs and physical results for these student designs remain open.

## Remaining work

1. Resolve the register-file reset removal path and read-mux delay, retaining the 10 ns goal. Recheck timing before repeating detailed routing.
2. Extend the mesh study to traffic-dependent numerical accuracy, then measure post-route timing. Compare the blocking baseline under the same traffic.
3. After the digital PE is verified, study SRAM latency and the proposed Neuro-CIM tile. Compare arithmetic variants at the same precision and bandwidth. A settling-time SPICE study would require its own modeling assumptions.
4. Keep Triton attention and TensorRT as separate later projects. Rust remains private. The four unconfigured projects are visible through `python3 scripts/verify_portfolio.py --list`.
