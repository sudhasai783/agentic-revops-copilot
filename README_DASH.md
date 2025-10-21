# Streamlit Dashboard Add-on

This adds a simple dashboard to visualize anomalies and view the executive report,
using your existing **Agentic Revenue Ops Copilot** FastAPI service.

## Install (inside your project venv)
```bash
# From your project root:
pip install streamlit requests matplotlib
```

## Run the API (in one terminal)
```bash
uvicorn app:app --reload --port 9100
```

## Run the dashboard (new terminal)
```bash
streamlit run streamlit_app.py
```

Open the link Streamlit prints (usually http://localhost:8501).

### Notes
- The dashboard calls your API endpoints at `http://localhost:9100`.
- Ensure you generated data at least once:
  ```bash
  python generate_data.py
  ```
- To tweak anomaly frequency/strength, edit `generate_data.py` as before.
