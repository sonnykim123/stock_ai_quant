# Stock AI Quant

This project starts with a momentum and trend-following strategy for the KOSPI market.
The current goal is to build and validate a strategy pipeline first, and only later connect it to live trading.

## Current scope
- Build a simple signal generator based on moving averages and momentum.
- Run a lightweight backtest over OHLCV-style price data.
- Keep the Korea Investment API integration as a later step so that live trading is not attempted before validation.

## What the current backtest metrics mean
The example backtest reports the following metrics from the current placeholder price series:
- Final equity: the ending portfolio value as a multiple of the initial capital. In the current sample run, the value is 1.4595, which means the portfolio ended at about 145.95% of the initial capital.
- Total return: the cumulative profit or loss over the whole test period. In the current sample run, this is 0.4595, or about +45.95%.
- Max drawdown: the largest peak-to-trough decline during the test period. In the current sample run, this is 0.0, which means no drawdown was observed in the placeholder dataset.

These figures are useful for checking that the strategy engine is working correctly, but they should not be treated as real-world performance yet because the current data is a simple sample series rather than real KOSPI market data.

## Quick start (bash)
From the project root, run:

```bash
cd /path/to/stock_ai_quant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python examples/run_momentum_backtest.py
```

If you already created the virtual environment, you can skip the `python3 -m venv .venv` step and just run:

```bash
cd /path/to/stock_ai_quant
source .venv/bin/activate
python -m unittest discover -s tests -v
python examples/run_momentum_backtest.py
```

## Project structure
- src/strategy.py: signal generation logic for the momentum and trend-following model.
- src/backtest.py: simple backtest engine that produces equity and drawdown metrics.
- src/data.py: data loader for placeholder or CSV-based price data.
- src/koreainvestment.py: placeholder module for future Korea Investment API integration.
- examples/run_momentum_backtest.py: runnable example for the current strategy.
- tests/test_momentum_strategy.py: basic regression tests for signal generation.

## Next steps
1. Replace the placeholder price data with real KOSPI price history.
2. Add a data ingestion adapter for the Korea Investment API.
3. Compare multiple strategy variants and tune the parameters.
4. Add richer performance metrics such as Sharpe ratio, CAGR, and win rate.
