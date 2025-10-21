# Agentic Revenue Ops Copilot 

A small **multi-agent** system that detects revenue anomalies and generates an executive **report** grounded in your own **knowledge base (RAG-lite)**.

- **Agents**: `AnomalyDetector` → `ReportGenerator`
- **Data**: mock ad events (daily revenue/CTR/RPM by channel)
- **RAG**: lightweight TF‑IDF retriever over `/data/kb/*.md`
- **LLM**: optional OpenAI for fluent reports (falls back to deterministic template)
- **API**: FastAPI endpoints to detect + report


---

## Quickstart

```bash
# 1) Setup
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # (optional) add your OpenAI key

# 2) Create sample data (90 days, auto-injects anomalies)
python generate_data.py

# 3) Run API
uvicorn app:app --reload --port 9100
```

### Test it
```bash
# Detect anomalies
curl -X POST http://localhost:9100/detect

# Generate report (uses latest anomalies + RAG)
curl -X POST http://localhost:9100/report

# One-shot pipeline
curl -X POST http://localhost:9100/run_all
```

You’ll get a JSON response with anomaly rows and a Markdown/HTML-like report plus **sources** (KB files).

---

## What’s inside

```
agentic-revops-copilot/
├─ app.py                  # FastAPI with /detect, /report, /run_all
├─ generate_data.py        # creates data/sample_events.csv with anomalies
├─ requirements.txt
├─ .env.example            # put OPENAI_API_KEY here (optional)
├─ agents/
│  ├─ anomaly_agent.py     # z-score + rolling detection per metric/channel
│  ├─ retriever.py         # TF-IDF RAG over data/kb/*.md
│  └─ report_agent.py      # composes a report (OpenAI if set, else template)
├─ data/
│  ├─ sample_events.csv    # generated daily data
│  └─ kb/                  # small knowledge base for RAG
│     ├─ pricing.md
│     ├─ playbook.md
│     └─ sla.md
└─ eval/
   └─ eval_anomalies.py    # tiny evaluation harness (precision/recall on injected anomalies)
```

