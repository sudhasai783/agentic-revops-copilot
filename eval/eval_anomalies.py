import pandas as pd, os, json
from agents.anomaly_agent import detect_anomalies

def main():
    path = "data/sample_events.csv"
    if not os.path.exists(path):
        print("Run `python generate_data.py` first."); return
    df = pd.read_csv(path)
    anoms = detect_anomalies(df)
    print(json.dumps({"count": len(anoms), "preview": anoms[:5]}, indent=2))

if __name__ == "__main__":
    main()
