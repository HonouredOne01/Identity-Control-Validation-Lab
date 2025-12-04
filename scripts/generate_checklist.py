# scripts/generate_checklist.py
import pandas as pd
import os

os.makedirs(os.path.join(os.path.dirname(__file__), "..", "reports"), exist_ok=True)

checklist = [
    {"Control": "AC-7", "Requirement": "Lockout after 5 failed logins", "Evidence": "auth logs / screenshots", "Status": "Fail", "Comments": "Simulated logs show users with >5 fails"},
    {"Control": "IA-2", "Requirement": "MFA enforced for interactive logins", "Evidence": "MFA challenge logs", "Status": "Fail", "Comments": "MFA event rate below threshold"},
    {"Control": "AC-2", "Requirement": "Account provisioning and de-provisioning audit", "Evidence": "user lifecycle records", "Status": "Unknown", "Comments": "No provisioning logs available"},
]

df = pd.DataFrame(checklist)
out_path = os.path.join(os.path.dirname(__file__), "..", "reports", "validation_checklist.xlsx")
df.to_excel(out_path, index=False)
print("Checklist created:", out_path)
