# Mercury Roadmap

## Tier 1 — Exchange core

- [ ] Order domain model
- [ ] Bid/ask representation
- [ ] Price-time priority
- [ ] Limit-order insertion
- [ ] Market-order matching
- [ ] Partial fills
- [ ] Order cancellation
- [ ] Trade/fill records
- [ ] Unit tests for matching invariants
- [ ] Basic throughput benchmark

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
