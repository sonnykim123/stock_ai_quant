from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

import pandas as pd


@dataclass
class BacktestResult:
    equity_curve: pd.Series
    summary: Dict[str, float]


class BacktestEngine:
    def run(self, data: pd.DataFrame, strategy) -> BacktestResult:
        signals = strategy.generate_signals(data)
        signals = signals.copy()
        signals["daily_return"] = signals["close"].pct_change()
        signals["position_prev"] = signals["position"].shift(1).fillna(0)
        signals["strategy_return"] = signals["daily_return"] * signals["position_prev"]
        signals["equity_curve"] = (1 + signals["strategy_return"]).cumprod()

        final_equity = float(signals["equity_curve"].iloc[-1])
        max_drawdown = float(1 - (signals["equity_curve"] / signals["equity_curve"].cummax()).min())
        summary = {
            "final_equity": final_equity,
            "max_drawdown": max_drawdown,
            "total_return": float(final_equity - 1.0),
        }
        return BacktestResult(equity_curve=signals["equity_curve"], summary=summary)
