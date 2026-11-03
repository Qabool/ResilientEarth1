"""Controlled import for PMD/FFD bulletins (no stable API). CSV columns: date,district,status,source_name,source_url"""
import os, pandas as pd
PATH = "data/reference/official_bulletins.csv"
COLS = ["date", "district", "status", "source_name", "source_url"]
STATUSES = ["Normal", "Low", "Medium", "High", "Very High", "Exceptionally High"]

def read_all():
    return pd.read_csv(PATH, parse_dates=["date"]) if os.path.exists(PATH) else pd.DataFrame(columns=COLS)

def latest_status(district):
    df = read_all()
    df = df[df.district.str.lower().isin([district.lower(), "all"])].sort_values("date")
    return None if df.empty else df.iloc[-1].to_dict()

def append_record(date, district, status, source_name, source_url):
    """Returns an error string, or None on success. Unsourced entries are rejected."""
    if status not in STATUSES: return "Invalid status."
    if not source_name.strip() or not source_url.strip().startswith(("http://", "https://")):
        return "Source name and a valid http(s) source URL are required."
    row = pd.DataFrame([[str(date), district, status, source_name.strip(), source_url.strip()]], columns=COLS)
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    row.to_csv(PATH, mode="a", header=not os.path.exists(PATH), index=False)
