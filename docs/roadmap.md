# Mercury Roadmap

## Tier 1 — Exchange core

- [x] Validated Order model
- [x] BUY / SELL sides
- [x] LIMIT / MARKET orders
- [x] Exchange-owned monotonic order IDs
- [x] Limit Order Book
- [x] Bid / ask price levels
- [x] FIFO queues
- [x] Best bid / best ask
- [x] Price-time priority
- [x] Crossing logic
- [x] Full fills
- [x] Partial fills
- [x] Multi-price-level matching
- [x] Market orders
- [x] Crossing limit orders
- [x] Resting limit-order remainders
- [x] Unfilled market-order handling
- [x] Trade records
- [x] Execution prices
- [x] Buyer / seller order IDs
- [x] Order cancellation
- [x] Edge-case tests
- [x] FIFO matching tests
- [x] Liquidity exhaustion tests
- [x] Throughput benchmarks

**Tier 1 status: COMPLETE**

## Tier 2 — Execution research platform

- [ ] Event-driven simulation clock
- [ ] Synthetic order-flow agents
- [ ] Configurable liquidity/volatility regimes
- [ ] TWAP
- [ ] VWAP
- [ ] POV
- [ ] Implementation shortfall metrics
- [ ] Slippage and fill-rate metrics
- [ ] Monte Carlo experiment runner
- [ ] Strategy comparison report/plots

## Tier 3 — Research depth

- [ ] Market-impact model
- [ ] Impact-aware execution
- [ ] Calibration from public market data
- [ ] Parameter sweeps
- [ ] Statistical confidence intervals
- [ ] Profiling and performance analysis

## Tier 4 — Optional engineering extensions

- [ ] C++ rewrite of measured bottleneck(s)
- [ ] Python/C++ bindings
- [ ] Interactive dashboard
- [ ] Adaptive/ML execution policy
- [ ] More realistic agent models

Tier 4 is optional. Mercury is already a strong project if Tiers 1–2 are correct, tested, and experimentally rigorous.
