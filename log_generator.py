import pandas as pd
import random
from datetime import datetime, timedelta

# Settings
normal_events = 300
ransomware_events = 150
start_time = datetime.now()

users = ["user1"]
file_types = ["docx", "pdf", "jpg", "xlsx", "txt"]

data = []

# ---- NORMAL BEHAVIOR ----
current_time = start_time

for _ in range(normal_events):
    file_name = f"file_{random.randint(1,100)}"
    extension = random.choice(file_types)

    data.append([
        current_time,
        "user1",
        "modify",
        file_name,
        extension
    ])

    # 10-60 sec gap between normal actions
    current_time += timedelta(seconds=random.randint(10, 60))


# ---- RANSOMWARE BEHAVIOR ----
for _ in range(ransomware_events):
    file_name = f"file_{random.randint(1,100)}"
    
    data.append([
        current_time,
        "user1",
        "rename",
        file_name,
        "locked"   # simulated encrypted extension
    ])

    # 0-2 sec gap (rapid burst)
    current_time += timedelta(seconds=random.randint(0, 2))


# Convert to DataFrame
df = pd.DataFrame(data, columns=[
    "timestamp", "user", "action", "file_name", "file_extension"
])

df.to_csv("file_activity_log.csv", index=False)

print("Log file generated successfully!")