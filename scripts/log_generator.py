# scripts/log_generator.py
import pandas as pd
import random
from datetime import datetime, timedelta
import os

os.makedirs(os.path.join(os.path.dirname(__file__), "..", "data"), exist_ok=True)

users = [f"user{i}" for i in range(1, 501)]
apps = ["Okta", "AzureAD", "AWS", "GCP", "Salesforce"]
outcomes = ["SUCCESS", "FAILED"]
actions = ["LOGIN", "MFA_CHALLENGE", "TOKEN_REFRESH", "LOGOUT"]

events = []

start_time = datetime(2024, 1, 1, 0, 0, 0)

for i in range(15000):  # generate 15k events
    event_time = start_time + timedelta(seconds=30 * i)  # every 30s
    event = {
        "timestamp": event_time.strftime("%Y-%m-%d %H:%M:%S"),
        "user": random.choice(users),
        "application": random.choice(apps),
        "action": random.choices(actions, weights=[0.6, 0.15, 0.2, 0.05])[0],
        "ip": f"192.168.{random.randint(0,255)}.{random.randint(0,255)}",
        "outcome": random.choices(outcomes, weights=[0.92, 0.08])[0],
        "user_agent": random.choice(["Mozilla/5.0", "curl/7.68.0", "Mobile/15E148"]),
        "session_id": f"sid-{random.randint(100000,999999)}"
    }
    events.append(event)

df = pd.DataFrame(events)
out_path = os.path.join(os.path.dirname(__file__), "..", "data", "auth_logs.csv")
df.to_csv(out_path, index=False)
print(f"Log file created: {out_path} (rows: {len(df)})")
