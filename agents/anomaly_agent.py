import pandas as pd, numpy as np
from typing import List, Dict

def _rolling_z(x: pd.Series, window: int = 7):
    roll_mean = x.rolling(window, min_periods=window//2).mean()
    roll_std  = x.rolling(window, min_periods=window//2).std().replace(0, np.nan)
    z = (x - roll_mean) / roll_std
    return z

def detect_anomalies(df: pd.DataFrame, metrics: List[str] = ["revenue","ctr","rpm"], z_thresh: float = 3.0):
    out: List[Dict] = []
    for ch, g in df.groupby("channel"):
        g = g.sort_values("date").reset_index(drop=True)
        for m in metrics:
            z = _rolling_z(g[m])
            for i, val in enumerate(g[m]):
                zi = z.iat[i]
                if pd.notna(zi) and abs(zi) >= z_thresh:
                    out.append({
                        "date": g.loc[i,"date"],
                        "channel": ch,
                        "metric": m,
                        "value": float(val),
                        "zscore": float(zi)
                    })
    return out
