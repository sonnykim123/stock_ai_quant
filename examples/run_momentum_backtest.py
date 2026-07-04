from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data import load_price_data
from src.strategy import MomentumTrendStrategy
from src.backtest import BacktestEngine


def main() -> None:
    data = load_price_data()
    strategy = MomentumTrendStrategy(fast_window=5, slow_window=15, momentum_window=5)
    result = BacktestEngine().run(data, strategy)
    print("Final equity:", round(result.summary["final_equity"], 4))
    print("Total return:", round(result.summary["total_return"], 4))
    print("Max drawdown:", round(result.summary["max_drawdown"], 4))


if __name__ == "__main__":
    main()
