# Mercury Tier 1 — Exchange Core

Tier 1 implements a deterministic electronic exchange core.

## Features

- Validated limit and market orders
- Exchange-owned monotonically increasing order IDs
- Bid and ask books
- Price levels backed by FIFO queues
- Price-time priority
- Market and crossing limit-order matching
- Full and partial fills
- Multi-level book walking
- Resting limit-order remainders
- Market-order liquidity exhaustion
- Trade records with execution prices and buyer/seller order IDs
- Order cancellation

## Current Data Structure

Each side of the book is represented as:

```text
price -> deque[Order]
```

Python dictionaries store price levels, and `deque` preserves FIFO time priority.

Best prices currently use:

- `max(bids)` for the best bid
- `min(asks)` for the best ask

This prioritizes correctness and simplicity. Benchmarking shows that multi-price-level
lookup is a future optimization target.

## Benchmark-Specific Throughput

Results for the 100,000-match benchmark workload:

- Single-price FIFO: ~427,002 matches/sec median
- 100 price levels: ~224,840 matches/sec median
- End-to-end creation, submission, and matching: ~144,998 matches/sec median

These are benchmark-specific Python throughput results for these exact workloads. They
must not be interpreted as generic or production exchange capacity.

## Future Optimization

The current `min()` / `max()` price lookup scans available price-level keys.

Potential future work:

- Cached best prices
- Ordered price structure
- Active-order ID index
- Profiling-guided C++ optimization

These optimizations are intentionally deferred until later because the current
implementation is sufficient for the simulation and research layer.
