# Mercury Architecture

## Core data flow

Parent order
→ Execution strategy
→ Child orders
→ Market simulator
→ Matching engine
→ Limit order book
→ Trades/fills
→ Analytics

## Design principles

- Deterministic core where possible.
- Explicit events rather than hidden side effects.
- Price-time priority in the initial matching engine.
- Separate strategy logic from exchange mechanics.
- Reproducible experiments using fixed random seeds.
- No UI or database dependency in the core engine.

## Major modules

### `book`
Order representation, book state, matching and fills.

### `sim`
Simulation clock, events, market state and orchestration.

### `agents`
Synthetic market participants that generate order flow.

### `execution`
Algorithms that split a parent order into child orders.

### `analytics`
Execution cost and market-quality measurements.

### `experiments`
Scenario definitions and Monte Carlo experiment execution.
