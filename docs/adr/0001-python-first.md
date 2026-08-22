# ADR 0001 — Python-first implementation

## Status
Accepted

## Context
Mercury combines exchange mechanics, simulation, quantitative analysis and experimentation. Early development requires rapid iteration and correctness more than raw latency.

## Decision
Implement the initial system in Python. Introduce C++ only after profiling identifies a performance-critical component whose rewrite has measurable value.

## Consequences
### Positive
- Faster iteration.
- Easier numerical analysis.
- Easier testing and experimentation.
- Direct access to NumPy/pandas/scientific tooling.

### Negative
- Lower raw matching throughput than optimized C++.
- Some low-level systems concepts are postponed.

## Revisit condition
Revisit after Tier 2 benchmarks and profiling.
