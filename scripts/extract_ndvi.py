"""Offline MODIS NDVI extraction via NASA AppEEARS point samples (UNTESTED: run locally first).
Needs env vars EARTHDATA_USERNAME / EARTHDATA_PASSWORD. Usage: python -m scripts.extract_ndvi
Output: data/processed/ndvi_<district>.parquet (date, ndvi). Point sample at district centre, NOT a district mean."""
import io, os, sys, time, datetime as dt, pandas as pd, requests
from config.settings import DISTRICTS
API = "https://appeears.earthdatacloud.nasa.gov/api"
NDVI, QA = "_250m_16_days_NDVI", "_250m_16_days_pixel_reliability"

def main():
    r = requests.post(f"{API}/login", auth=(os.environ["EARTHDATA_USERNAME"], os.environ["EARTHDATA_PASSWORD"]), timeout=60)
    r.raise_for_status(); h = {"Authorization": f"Bearer {r.json()['token']}"}
    pts = [dict(id=str(i), category=d, latitude=c[0], longitude=c[1]) for i, (d, c) in enumerate((d, c) for v in DISTRICTS.values() for d, c in v.items())]
    task = {"task_type": "point", "task_name": "resilientearth_ndvi", "params": {
        "dates": [{"startDate": "01-01-2001", "endDate": dt.date.today().strftime("%m-%d-%Y")}],
        "layers": [{"product": "MOD13Q1.061", "layer": NDVI}, {"product": "MOD13Q1.061", "layer": QA}], "coordinates": pts}}
    tid = requests.post(f"{API}/task", json=task, headers=h, timeout=60).json()["task_id"]; print("task", tid)
    while (st := requests.get(f"{API}/task/{tid}", headers=h, timeout=60).json().get("status")) != "done":
        if st in ("error", "failed"): sys.exit(f"AppEEARS task {st}")
        time.sleep(30)
    files = requests.get(f"{API}/bundle/{tid}", headers=h, timeout=60).json()["files"]
    f = next(x for x in files if x["file_name"].endswith("results.csv"))
    raw = requests.get(f"{API}/bundle/{tid}/{f['file_id']}", headers=h, timeout=600).content
    df = pd.read_csv(io.BytesIO(raw), parse_dates=["Date"])
    ncol = next(c for c in df.columns if c.endswith("NDVI")); qcol = next(c for c in df.columns if c.endswith("pixel_reliability"))
    df = df[df[qcol].isin([0, 1])]                       # keep good / marginal pixels only
    df["ndvi"] = df[ncol] / 10000 if df[ncol].abs().max() > 1.5 else df[ncol]
    os.makedirs("data/processed", exist_ok=True)
    for d, g in df.groupby("Category"):
        g[["Date", "ndvi"]].rename(columns={"Date": "date"}).sort_values("date").to_parquet(f"data/processed/ndvi_{d.lower().replace(' ', '_')}.parquet", index=False)
    print("Done:", df.Category.nunique(), "districts")

if __name__ == "__main__": main()
