import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Real-Time Fraud Detection", page_icon="💳", layout="wide")

st.title("💳 Real-Time Fraud Detection System")
st.caption("Frontend demo for transaction scoring and fraud monitoring")

st.sidebar.header("Transaction Input")
transaction_amount = st.sidebar.number_input("Transaction Amount", min_value=0.0, value=2500.0)
transaction_type = st.sidebar.selectbox("Transaction Type", ["Online Purchase", "ATM Withdrawal", "POS Payment", "Bank Transfer"])
location = st.sidebar.text_input("Location", value="Mumbai")
device_type = st.sidebar.selectbox("Device Type", ["Mobile", "Desktop", "POS Machine"])
hour = st.sidebar.slider("Transaction Hour", 0, 23, 14)

st.subheader("Incoming Transaction")
txn_df = pd.DataFrame({
    "Field": ["Timestamp", "Amount", "Type", "Location", "Device", "Hour"],
    "Value": [datetime.now().strftime("%Y-%m-%d %H:%M:%S"), transaction_amount, transaction_type, location, device_type, hour]
})
st.dataframe(txn_df, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    if st.button("Score Transaction", use_container_width=True):
        st.session_state["fraud_score"] = 0.91
        st.session_state["fraud_label"] = "Suspicious"
        st.session_state["action"] = "Flag for manual review"
        st.session_state["monitoring"] = pd.DataFrame({
            "Metric": ["Model Status", "Data Drift", "API Latency", "Last Retrain"],
            "Value": ["Healthy", "No Drift", "120 ms", "2026-03-20"]
        })

with col2:
    if st.button("Clear", use_container_width=True):
        st.session_state.clear()

st.subheader("Fraud Scoring Result")
fraud_score = st.session_state.get("fraud_score", None)
fraud_label = st.session_state.get("fraud_label", "No result yet")
action = st.session_state.get("action", "No action yet")

if fraud_score is not None:
    st.metric("Fraud Probability", f"{fraud_score*100:.1f}%")
    if fraud_score > 0.8:
        st.error(f"Result: {fraud_label}")
    else:
        st.success(f"Result: {fraud_label}")
    st.markdown(f"**Recommended Action:** {action}")
else:
    st.info("Submit a transaction to view fraud analysis.")

st.subheader("Monitoring Dashboard")
monitoring = st.session_state.get("monitoring", pd.DataFrame())
if not monitoring.empty:
    st.dataframe(monitoring, use_container_width=True)
else:
    st.write("Monitoring metrics will appear here.")