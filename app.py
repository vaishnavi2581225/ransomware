import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest

st.set_page_config(page_title="Ransomware Detector", layout="wide")

st.title("🛡️ Ransomware Early Behavior Detector")
st.write("Upload your system logs to detect suspicious activity spikes.")

# 1. File Upload
uploaded_file = st.file_uploader("Choose a CSV log file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    
    # 2. Preprocessing (Day 2 Logic)
    # Ensure time_diff exists or calculate it if your logs have timestamps
    if 'time_diff' not in df.columns and 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df['time_diff'] = df['timestamp'].diff().dt.total_seconds().fillna(0)
    
    # 3. AI Model (Isolation Forest)
    model = IsolationForest(contamination=0.1, random_state=42)
    df['anomaly'] = model.fit_predict(df[['time_diff']])
    
    # 4. Dashboard Metrics
    anomalies = df[df['anomaly'] == -1]
    col1, col2 = st.columns(2)
    col1.metric("Total Logs Analyzed", len(df))
    col2.metric("Suspicious Activities Detected", len(anomalies), delta_color="inverse")

    # 5. Visualization
    st.subheader("Activity Frequency Analysis")
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df.index, df['time_diff'], label="Normal Activity", color="#1f77b4")
    ax.scatter(anomalies.index, anomalies['time_diff'], color='red', label="Potential Ransomware")
    ax.set_ylabel("Time Difference (Activity Intensity)")
    ax.set_xlabel("Event Index")
    ax.legend()
    st.pyplot(fig)

    # 6. Detailed Alert Table
    if len(anomalies) > 0:
        st.warning("⚠️ High-risk behavior detected in the logs below:")
        st.dataframe(anomalies)
    else:
        st.success("✅ No suspicious behavior detected.")