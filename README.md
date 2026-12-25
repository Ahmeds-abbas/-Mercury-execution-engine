# Mercury

Mercury is a market microstructure simulator and optimal execution research platform.

## Project objectives

The long-term goal is a correct, testable event-driven market simulator that can:

1. Maintain a limit order book.
2. Match orders using price-time priority.
3. Simulate market order flow.
4. Execute parent orders with TWAP, VWAP, POV, and an impact-aware strategy.
5. Measure slippage, VWAP, fill rate, market impact, and implementation shortfall.
6. Run repeatable experiments across different liquidity and volatility regimes.

## Philosophy

Correctness first. Measurement second. Performance third. UI last.

Mercury starts Python-first. C++ is introduced only if profiling shows a worthwhile performance bottleneck.

## Setup

Requires Python 3.11 or newer.

### Windows / PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m pytest
python -m mercury
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m pytest
python -m mercury
```

## Current status

**Tier 1 — Exchange core: complete.** Mercury implements a deterministic limit order book and matching engine, with:

- Price-time priority and FIFO queues at each price level.
- Limit and market orders, including partial fills and matching across multiple price levels.
- Order cancellation, validated order models, and exchange-owned order IDs.
- Trade records containing execution prices and buyer/seller order IDs.
- Unit tests covering matching, order validation, and order book behaviour.

Tier 2 will focus on event-driven simulation, synthetic order flow, execution strategies, and research metrics. These are planned capabilities, not yet implemented.

## Benchmarks

After installing the development dependencies, run:

```bash
python benchmarks/benchmark_matching.py --orders 100000 --levels 100 --repeats 5
```

The benchmark measures single-price FIFO matching, multi-price-level matching, and end-to-end order creation, submission, and matching separately. Throughput depends on the workload and hardware.

## Further reading

- [Tier 1 implementation and benchmark results](docs/tier1-summary.md)
- [Architecture](docs/architecture.md)
- [Development roadmap](docs/roadmap.md)
- [Python-first architecture decision](docs/adr/0001-python-first.md)
