# Reproduce a project result

Inspect the [measured results and verification reports](IMPLEMENTATION.md) or run the [hardware verification experiments](https://github.com/zesun33/hw-ml-tutorials). The [Windows setup guide](https://github.com/zesun33/hw-ml-tutorials/blob/main/WINDOWS.md) covers WSL. The [reference library](https://github.com/zesun33/hw-ml-tutorials/blob/main/resources/README.md) collects background material and tool documentation.

## Choose a development environment

Start with **Python 3.12 and Node.js 22** for the full hardware workflow. The version files in this checkout select those development versions for tools that read `.python-version` and `.nvmrc`. You can keep your system Python and other projects unchanged.

| Task | Supported runtime | Other requirements |
|---|---|---|
| Catalog, reference models and offline ASIC audits | Python 3.9+ | Git for checkout and synchronization |
| Kernel Forge measurement replay | Python 3.9+ | A GPU and CUDA are needed only for new hardware measurements |
| Hardware verification package | Python 3.11+ | The coverage dependency requires 3.11. The container provides Python 3.12. |
| MCP servers and client | Node.js 20+ with npm | For live runs, use the EDA images or the documented local tools |
| Agentic ASIC live workflow | Python 3.9+ and Node.js 20+ | Podman and built sibling MCP servers. SKY130 runs also need a PDK. |

Check only the tools needed for your first task. For example, you can run the GCD model with Python alone. With uv and nvm installed, these commands select the recommended versions from the portfolio directory.

```sh
uv run --no-project --python 3.12 python scripts/check_catalog.py --catalog-only
nvm install
node --version
npm --version
```

To build a server, run `npm ci --engine-strict` and `npm run build` in its checkout. The [npm release workflow](NPM_RELEASES.md) has separate version requirements for maintainers.

## Choose a route

| Goal | First repository | What you need | What to try next |
|---|---|---|---|
| Run a small hardware simulation with the agent tools | [hw-agent-scaffold](https://github.com/zesun33/hw-agent-scaffold) | Node/npm and Podman for the generated simulation Makefile | Review the RTL with [mcp-rtl-review](https://github.com/zesun33/mcp-rtl-review) and synthesize with [mcp-yosys](https://github.com/zesun33/mcp-yosys) |
| Use one EDA capability from an agent/client | [Individual MCP servers](PROJECT_GUIDE.md#mcp-verilog) | An MCP client, Node/npm, and that server's runtime prerequisites | Add only the servers needed for your design |
| Compare five FP32 GEMM kernels | [cuda-gemm-optimization](https://github.com/zesun33/cuda-gemm-optimization) | Python and Matplotlib for replay. CUDA and cuBLAS for new timings. | [Recreate the comparison](https://github.com/zesun33/hw-ml-tutorials/blob/main/lessons/05-gemm.md#6-explore-the-recorded-run-without-a-gpu) and identify where register tiling helps |
| Measure copy bandwidth and verify CPU reductions | [cuda-memory-benchmark](https://github.com/zesun33/cuda-memory-benchmark), [parallel-computing-lab](https://github.com/zesun33/parallel-computing-lab) | Python for replay, CUDA for fresh measurements and GCC with OpenMP for the CPU checks | [Compare four read strides](https://github.com/zesun33/hw-ml-tutorials/blob/main/lessons/08-next-experiments.md#3-replay-the-bandwidth-comparison) and [verify the reductions](https://github.com/zesun33/hw-ml-tutorials/blob/main/lessons/08-next-experiments.md#2-check-openmp-synchronization) |
| Study a hardware implementation | [lif-spiking-core](https://github.com/zesun33/lif-spiking-core) | RTL-reading basics; simulator and Python dependencies for tests | Explore [hw-verification-suite](https://github.com/zesun33/hw-verification-suite) and the reference models |
| Compare hardware reference models | [INT4 and systolic models](PROJECT_GUIDE.md#cim-bit-serial-pe) | Python 3.9+ for the arithmetic and timing models | Inspect how the monitors reject injected faults |
| Plan future attention or inference work | [Triton attention](https://github.com/zesun33/triton-flash-attention-lite), [TensorRT inference](https://github.com/zesun33/resnet-tensorrt-bench) | No runtime needed to read the current plans | Implement and check a baseline before making performance claims |

The complete [project guide](PROJECT_GUIDE.md) includes every repository's audience, first task, expected result, and current scope.

## First hardware result: simulate a counter

Node/npm runs the scaffold. The generated Makefile uses **Podman** and downloads the Verilog image; the remaining EDA images are needed only for the corresponding later flows.

```bash
npx -y @zesun33/create-hw-agent doctor
npx -y @zesun33/create-hw-agent my-asic
cd my-asic
make sim
```

The generated project contains `rtl/counter.v`, `tb/counter_tb.v`, `.cursor/mcp.json`, and a Makefile. `make sim` compiles the two Verilog files and executes the self-checking testbench. Read its output and exit status before moving on to synthesis. Consult the [scaffold README](https://github.com/zesun33/hw-agent-scaffold) for container/image setup if Podman is unavailable.

Open the generated MCP configuration in a compatible client to use the nine servers. The simulation Makefile itself runs the tools directly; an agent is optional for this first check.

## Understand the pieces of the hardware stack

| Piece | Role | Repository |
|---|---|---|
| Runtime | Provides the EDA executables inside containers | [eda-docker-images](https://github.com/zesun33/eda-docker-images) |
| Editor environment | Opens your code with the runtime and editor tooling | [eda-devcontainer](https://github.com/zesun33/eda-devcontainer) |
| Agent guidance | Supplies engineering review/test rubrics | [hw-agent-skills](https://github.com/zesun33/hw-agent-skills) |
| MCP servers | Expose individual EDA operations to a client | [Nine servers in the project guide](PROJECT_GUIDE.md#mcp-verilog) |
| Starter project | Creates files and a server configuration | [hw-agent-scaffold](https://github.com/zesun33/hw-agent-scaffold) |
| Orchestration | Coordinates several EDA stages and collects results | [agentic-asic](https://github.com/zesun33/agentic-asic) |
| CI | Runs selected checks on GitHub | [gh-actions-for-hw](https://github.com/zesun33/gh-actions-for-hw) |

An **MCP server** waits for a client to send tool requests over its input/output stream. Running `npx -y @zesun33/mcp-verilog` in a terminal starts that server; it does not present an interactive design CLI. Use the client configuration in that server's README, then request its toolchain probe before running a design.

Keep file paths, top-module names, testbench names, and clock constraints explicit. FPGA programming also needs a physical board; ASIC extraction and technology-specific checks need the appropriate PDK files.

## Read results with their scope

| Repository type | What it gives you today | How to judge it |
|---|---|---|
| Usable tool | Code, installation instructions, fixtures, and checks | Try the small documented case and inspect its result |
| Measured experiment | Code plus recorded samples and methodology | Check correctness, hardware, shape, and measurement conditions |
| Executable reference model | A software implementation of arithmetic or timing | Check edge cases, then inspect how the monitor responds to injected errors |
| RTL simulation | A hardware design and a repeatable simulation workload | Inspect transaction accounting, reset behavior and workload assumptions |
| Design proposal | A specification and validation criteria | Identify the baseline, intended implementation and measurements still needed |

The [implementation record](IMPLEMENTATION.md) distinguishes GPU measurements, simulated event delivery, model checks and physical estimates. For a reproducible issue, include the project revision, input, command and observed result.

## A few terms used throughout

| Term | Meaning in this portfolio |
|---|---|
| RTL | Register-transfer-level code describing digital hardware |
| EDA | Electronic design automation: tools for simulation, synthesis, implementation, and checks |
| MCP | Model Context Protocol: a client/server interface for tool requests |
| GEMM | General matrix multiplication, used as a core performance workload |
| Roofline | A model comparing computation with data movement to reason about performance limits |
| LIF / AER | Leaky integrate-and-fire neurons / address-event representation of spikes |
| CIM | Compute-in-memory: architectures that keep arithmetic close to stored weights |
| PDK | Process design kit containing technology-specific models and implementation/checking files |
| STA / DRC / LVS | Static timing analysis / design-rule checking / layout-versus-schematic comparison |

See [DEPENDENCIES.md](DEPENDENCIES.md) for relationships and [SYNC.md](SYNC.md) for a local multi-repository checkout. Pulling the catalog alone does not pull the child code.
