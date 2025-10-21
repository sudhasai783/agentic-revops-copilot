import requests
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

API = "http://localhost:9100"

st.set_page_config(page_title="Revenue Ops Copilot Dashboard", layout="wide")
st.title("📈 Revenue Ops Copilot — Dashboard")

cols = st.columns(3)
with cols[0]:
    if st.button("Generate Data (run once in terminal) 💾", help="Run `python generate_data.py` in your project terminal"):
        st.info("Generate data from a terminal: `python generate_data.py`")

with cols[1]:
    det = None
    if st.button("Detect Anomalies 🔎"):
        try:
            r = requests.post(f"{API}/detect", timeout=20)
            det = r.json()
            st.success(f"Detected {det.get('count',0)} anomalies (took {det.get('ms',0)} ms).")
        except Exception as e:
            st.error(f"Detect failed: {e}")

with cols[2]:
    rep = None
    if st.button("Build Report 📝"):
        try:
            r = requests.post(f"{API}/report", timeout=30)
            rep = r.json()
            st.success("Report generated.")
        except Exception as e:
            st.error(f"Report failed: {e}")

# Show anomalies table if present
if det and isinstance(det, dict) and "anomalies" in det:
    st.subheader("Anomalies")
    adf = pd.DataFrame(det["anomalies"])
    if not adf.empty:
        st.dataframe(adf, use_container_width=True)
        # Simple plots: anomalies per channel/metric counts
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Count by Channel**")
            st.bar_chart(adf["channel"].value_counts())
        with c2:
            st.markdown("**Count by Metric**")
            st.bar_chart(adf["metric"].value_counts())
    else:
        st.info("No anomalies detected yet. Try lowering the z-threshold or regenerating data.")

# Show report if present
if rep and isinstance(rep, dict) and "report" in rep:
    st.subheader("Executive Report")
    st.markdown(rep["report"])
    st.caption("Sources: " + ", ".join(rep.get("sources", [])))
