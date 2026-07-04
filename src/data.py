from __future__ import annotations

from pathlib import Path
from typing import Optional

import pandas as pd


def load_price_data(path: Optional[str] = None) -> pd.DataFrame:
    if path and Path(path).exists():
        df = pd.read_csv(path, parse_dates=[0])
        if df.columns[0].lower() in {"date", "datetime", "time"}:
            df = df.rename(columns={df.columns[0]: "date"})
        else:
            df = df.copy()
            df.insert(0, "date", pd.date_range(start="2020-01-01", periods=len(df), freq="D"))

        if "close" not in df.columns:
            close_col = next((c for c in df.columns if c.lower() in {"close", "종가", "price"}), None)
            if close_col is None:
                raise ValueError("Input data must contain a close column")
            df = df.rename(columns={close_col: "close"})

        df = df[["date", "close"]].copy()
        df = df.sort_values("date").reset_index(drop=True)
        return df

    dates = pd.date_range(start="2020-01-01", periods=120, freq="D")
    close = [100 + i * 0.35 + (i // 10) * 1.2 for i in range(120)]
    return pd.DataFrame({"date": dates, "close": close})
