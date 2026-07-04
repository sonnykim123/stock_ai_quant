# Stock AI Quant

This project starts with a momentum and trend-following strategy for the KOSPI market.

## Current scope
- Build a simple signal generator based on moving averages and momentum.
- Run a lightweight backtest over OHLCV-style price data.
- Keep the Korea Investment API integration as a later step so that live trading is not attempted before validation.

## Quick start
```bash
python -m unittest discover -q
python examples/run_momentum_backtest.py
```

## Next steps
1. Replace the placeholder price data with real KOSPI price history.
2. Add a data ingestion adapter for the Korea Investment API.
3. Compare multiple variants of the strategy and tune the parameters.
