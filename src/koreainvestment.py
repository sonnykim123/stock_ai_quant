from __future__ import annotations

from typing import Optional

import pandas as pd


class KoreaInvestmentClient:
    def __init__(self, app_key: Optional[str] = None, app_secret: Optional[str] = None):
        self.app_key = app_key
        self.app_secret = app_secret

    def get_ohlcv(self, symbol: str, start_date: Optional[str] = None, end_date: Optional[str] = None) -> pd.DataFrame:
        raise RuntimeError(
            "Korea Investment API integration is not configured yet. "
            "Use a local CSV file or a placeholder dataset for now."
        )
