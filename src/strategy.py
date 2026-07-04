from __future__ import annotations

from dataclasses import dataclass
import pandas as pd


@dataclass
class MomentumTrendStrategy:
    fast_window: int = 10
    slow_window: int = 30
    momentum_window: int = 10

    def generate_signals(self, data: pd.DataFrame) -> pd.DataFrame:
        df = data.copy()
        if "close" not in df.columns:
            raise ValueError("data must contain a 'close' column")

        df = df.reset_index(drop=True)
        df["fast_ma"] = df["close"].rolling(window=self.fast_window, min_periods=self.fast_window).mean()
        df["slow_ma"] = df["close"].rolling(window=self.slow_window, min_periods=self.slow_window).mean()
        df["momentum"] = df["close"].pct_change(periods=self.momentum_window)

        df["signal"] = 0
        df.loc[(df["fast_ma"] > df["slow_ma"]) & (df["momentum"] > 0), "signal"] = 1
        df.loc[(df["fast_ma"] < df["slow_ma"]) | (df["momentum"] < 0), "signal"] = -1

        df["position"] = df["signal"].replace(0, method="ffill").fillna(0)
        df.loc[df["signal"] == 1, "position"] = 1
        df.loc[df["signal"] == -1, "position"] = 0
        return df
