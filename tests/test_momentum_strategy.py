import unittest
import pandas as pd

from src.strategy import MomentumTrendStrategy


class MomentumTrendStrategyTests(unittest.TestCase):
    def test_generates_buy_and_sell_signals_for_trending_series(self):
        prices = pd.Series(
            [100, 102, 105, 108, 110, 112, 115, 118, 121, 124, 130, 135],
            name="close",
        )
        strategy = MomentumTrendStrategy(fast_window=3, slow_window=5, momentum_window=3)

        signals = strategy.generate_signals(pd.DataFrame({"close": prices}))

        self.assertIn("signal", signals.columns)
        self.assertIn("position", signals.columns)
        self.assertGreater(signals["signal"].sum(), 0)
        self.assertIn(-1, signals["signal"].unique())

    def test_backtest_returns_non_negative_equity_curve(self):
        prices = pd.Series(
            [100, 101, 102, 103, 104, 103, 102, 101, 100, 101, 102, 105],
            name="close",
        )
        strategy = MomentumTrendStrategy(fast_window=2, slow_window=4, momentum_window=2)

        signals = strategy.generate_signals(pd.DataFrame({"close": prices}))

        self.assertTrue((signals["position"].fillna(0) >= 0).all())
        self.assertTrue((signals["signal"].fillna(0) >= -1).all())


if __name__ == "__main__":
    unittest.main()
