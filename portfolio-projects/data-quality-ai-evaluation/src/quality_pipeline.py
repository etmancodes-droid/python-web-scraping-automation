import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "transactions_raw.csv")
issues = []

def flag(mask, column, rule):
    for idx in df.index[mask.fillna(False)]:
        issues.append({"row_number": int(idx + 2), "transaction_id": str(df.loc[idx, "transaction_id"]), "column": column, "rule": rule})

flag(df["transaction_id"].duplicated(keep=False), "transaction_id", "Duplicate transaction ID")
flag(df["amount"].isna(), "amount", "Missing amount")
flag(df["amount"] < 0, "amount", "Negative amount")
flag(~df["status"].isin(["completed", "pending", "cancelled"]), "status", "Invalid status")
flag(~df["customer_email"].fillna("").str.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$"), "customer_email", "Invalid or missing email")
dates = pd.to_datetime(df["transaction_date"], errors="coerce")
flag(dates.isna(), "transaction_date", "Invalid date")

issues_df = pd.DataFrame(issues)
clean = df.copy()
clean["transaction_date"] = dates
clean = clean.drop_duplicates(subset=["transaction_id"], keep="first")
clean = clean[clean["amount"].notna() & (clean["amount"] >= 0) & clean["status"].isin(["completed", "pending", "cancelled"]) & clean["transaction_date"].notna() & clean["customer_email"].fillna("").str.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")]

out = ROOT / "reports"
out.mkdir(exist_ok=True)
issues_df.to_csv(out / "data_quality_issues.csv", index=False)
clean.to_csv(out / "transactions_clean.csv", index=False, date_format="%Y-%m-%d")
summary = {"input_rows": int(len(df)), "clean_rows": int(len(clean)), "issue_count": int(len(issues_df)), "completed_revenue": round(float(clean.loc[clean["status"] == "completed", "amount"].sum()), 2)}
(out / "quality_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
with pd.ExcelWriter(out / "data_quality_report.xlsx", engine="openpyxl") as writer:
    clean.to_excel(writer, sheet_name="Clean Data", index=False)
    issues_df.to_excel(writer, sheet_name="Quality Issues", index=False)
    pd.DataFrame([{"metric": k, "value": v} for k, v in summary.items()]).to_excel(writer, sheet_name="Summary", index=False)
print(json.dumps(summary, indent=2))
