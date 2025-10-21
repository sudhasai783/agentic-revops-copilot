import pandas as pd, numpy as np
from datetime import datetime, timedelta
import random, os

OUT = "data/sample_events.csv"
np.random.seed(42); random.seed(42)

channels = ["web","mobile","video"]
start = datetime.today() - timedelta(days=89)
rows = []

def inject_anomaly(base, scale):
    if random.random() < 0.08:
        return base + np.random.randn()*scale*6
    return base + np.random.randn()*scale

for d in range(90):
    day = (start + timedelta(days=d)).date().isoformat()
    for ch in channels:
        base_rev = {"web": 5000, "mobile": 3500, "video": 9000}[ch]
        base_ctr = {"web": 0.015, "mobile": 0.012, "video": 0.022}[ch]
        base_rpm = {"web": 2.8, "mobile": 2.2, "video": 7.0}[ch]

        revenue = max(500, inject_anomaly(base_rev, scale=400))
        ctr     = max(0.001, inject_anomaly(base_ctr, scale=0.003))
        rpm     = max(0.2,   inject_anomaly(base_rpm, scale=0.6))

        rows.append([day, ch, round(revenue,2), round(ctr,4), round(rpm,2)])

df = pd.DataFrame(rows, columns=["date","channel","revenue","ctr","rpm"])
os.makedirs("data", exist_ok=True)
df.to_csv(OUT, index=False)
print(f"Wrote {OUT} with {len(df)} rows")
