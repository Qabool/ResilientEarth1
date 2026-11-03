"""Offline job: python -m scripts.build_rainfall_layer  (also run weekly by GitHub Actions)."""
import os, sys, time, pandas as pd
from config.settings import DISTRICTS
from data_connectors import nasa_power
from analytics import layer
from evidence import now_utc
OUT = "data/processed/district_rainfall.parquet"

def main():
    rows, ok = [], 0
    for prov, ds in DISTRICTS.items():
        for d, c in ds.items():
            try: r = layer.summarize(nasa_power.fetch_rainfall(*c)); ok += 0 if pd.isna(r["total_7d_mm"]) else 1
            except Exception as e: print("FAILED", d, type(e).__name__); r = layer.EMPTY.copy()
            rows.append(dict(province=prov, district=d, **r)); time.sleep(0.5)
    out = pd.DataFrame(rows); out["retrieved"] = now_utc()
    if ok < 0.8 * len(out):   # never replace valid data with an incomplete retrieval
        sys.exit(f"Only {ok}/{len(out)} districts retrieved; keeping previous file.")
    os.makedirs("data/processed", exist_ok=True); out.to_parquet(OUT, index=False); print(f"Wrote {OUT} ({ok}/{len(out)} ok)")

if __name__ == "__main__": main()
