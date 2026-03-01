import pandas as pd
from sklearn.ensemble import IsolationForest

# Load dataset
df = pd.read_csv("file_activity_log.csv")

# Convert timestamp to datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Sort by time
df = df.sort_values("timestamp")

# Create feature: time difference between events
df["time_diff"] = df["timestamp"].diff().dt.total_seconds()

# Fill first NaN with 0
df["time_diff"].fillna(0, inplace=True)

# Train Isolation Forest
model = IsolationForest(contamination=0.1, random_state=42)
df["anomaly"] = model.fit_predict(df[["time_diff"]])

# -1 means anomaly
anomalies = df[df["anomaly"] == -1]

print("Number of anomalies detected:", len(anomalies))
print(anomalies.head())


import matplotlib.pyplot as plt

# Plot time difference
plt.figure()
plt.plot(df.index, df["time_diff"])

# Highlight anomalies
anomalies = df[df["anomaly"] == -1]
plt.scatter(anomalies.index, anomalies["time_diff"])

plt.xlabel("Index")
plt.ylabel("Time Difference")
plt.title("Anomaly Detection on Login Time Differences")
plt.show() 