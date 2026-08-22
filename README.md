# Mercury

Mercury is a market microstructure simulator and optimal execution research platform.

## Initial objective

Build a correct, testable event-driven market simulator that can:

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

### Windows / PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
python -m mercury
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
python -m mercury
```

## Current status

Foundation scaffold only. The matching engine has intentionally not been implemented yet; the project uses a learning-first workflow.
