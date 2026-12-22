# Rust models for hardware and ML systems

<!-- BEGIN GENERATED PROJECT GUIDE -->

## Rust systems design

Specify packed integer GEMM and a reference model for spiking RTL.

The design defines a CPU matrix kernel and a cycle-level reference for neuron state and address-event routing.

Both projects are proposals. The acceptance criteria cover arithmetic agreement and event ordering.

[Validation criteria](README.md#validation-criteria)

Compare the proposed arithmetic and event-stream validation strategies.

**Related projects:** [parallel-computing-lab](https://github.com/zesun33/parallel-computing-lab), [lif-spiking-core](https://github.com/zesun33/lif-spiking-core).

[Choose another project](https://github.com/zesun33/personal-projects/blob/main/GETTING_STARTED.md).
<!-- END GENERATED PROJECT GUIDE -->

## Validation criteria

| Proposed component | Implementation target | Acceptance test |
|---|---|---|
| Quantized CPU GEMM | Naive and blocked kernels with documented packing for low-precision operands | Compare the same matrices against a reference, define numerical error bounds and measure throughput by shape. |
| Spiking processor reference | A Rust model for neuron state transitions and address-event packets | Apply the same stimulus to Rust and the [RTL](https://github.com/zesun33/lif-spiking-core). Compare state, delivery order and cycle timing, including stalls and reset. |

The first design focuses on data layout and arithmetic. The second uses the existing [verification library](https://github.com/zesun33/hw-verification-suite) as a common source of transaction checks. Implementation and benchmark results are pending.
