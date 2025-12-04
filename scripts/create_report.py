# scripts/create_report.py
import os
import pandas as pd
from fpdf import FPDF

# Build absolute paths reliably
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "auth_logs.csv")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(REPORTS_DIR, exist_ok=True)

# Load data (this will now work)
df = pd.read_csv(DATA_PATH)

# Generate simple PDF
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, "Identity Control Validation Lab - Findings", ln=True)

pdf.set_font("Arial", size=11)
pdf.multi_cell(
    0, 8,
    f"""
Executive Summary:
- Total events: {len(df)}
- Unique users: {df['user'].nunique()}
- Applications: {', '.join(df['application'].unique())}

Key Findings (from dataset only):
- Failed logins: {(df['outcome'] == 'FAILED').sum()}
- MFA events: {(df['action'] == 'MFA_CHALLENGE').sum()}
"""
)

OUT_PATH = os.path.join(REPORTS_DIR, "identity_control_findings.pdf")
pdf.output(OUT_PATH)

print("PDF saved to:", OUT_PATH)
