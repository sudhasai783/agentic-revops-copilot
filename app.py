import os, time, pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
from agents.anomaly_agent import detect_anomalies
from agents.retriever import SimpleKB
from agents.report_agent import generate_report

app = FastAPI(title="Agentic Revenue Ops Copilot")
DATA_PATH = "data/sample_events.csv"
kb = SimpleKB("data/kb")

class RunAllReq(BaseModel):
    query: str | None = "revenue anomaly and yield optimization"

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/detect")
def detect():
    t0 = time.time()
    if not os.path.exists(DATA_PATH):
        return {"error": f"{DATA_PATH} not found. Run `python generate_data.py` first."}
    df = pd.read_csv(DATA_PATH)
    anomalies = detect_anomalies(df)
    return {"count": len(anomalies), "anomalies": anomalies, "ms": int((time.time()-t0)*1000)}

@app.post("/report")
def report(req: RunAllReq | None = None):
    query = (req.query if req else "revenue anomaly and yield optimization") or "revenue"
    sources = kb.search(query, k=3)
    if not os.path.exists(DATA_PATH):
        return {"error": f"{DATA_PATH} not found. Run `python generate_data.py` first."}
    df = pd.read_csv(DATA_PATH)
    anomalies = detect_anomalies(df)
    rep = generate_report(anomalies, sources, query_hint=query)
    return {"report": rep, "sources": [p for p,_,_ in sources]}

@app.post("/run_all")
def run_all(req: RunAllReq | None = None):
    d = detect()
    if "error" in d:
        return d
    r = report(req)
    return {"detect": d, "report": r}
